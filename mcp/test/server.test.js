// Run: node --test mcp/test/server.test.js
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { createServer, TOOLS, VERSION } from '../src/server.js';

const ROOT = new URL('../../', import.meta.url);
const read = (path) => readFileSync(new URL(path, ROOT), 'utf8');
const SITE = 'https://summit.reversim.com';
const jsonl = read('_wiki/talks.jsonl');
const ids = jsonl.trim().split('\n').map((l) => JSON.parse(l).id);
const handle = createServer(jsonl, { site: SITE, fetchText: async (url) => read(`_${url.slice(SITE.length + 1)}`) });

const post = (body) => handle(new Request('https://x.test/mcp', { method: 'POST', body: typeof body === 'string' ? body : JSON.stringify(body) }));
const rpc = async (method, params) => (await post({ jsonrpc: '2.0', id: 1, method, params })).json();
const call = async (name, args) => (await rpc('tools/call', { name, arguments: args })).result;

/** Checks a value against the schema subset that the tools use. Extra fields are errors. */
function check(schema, value, path = '$') {
  const type = Array.isArray(value) ? 'array' : Number.isInteger(value) ? 'integer' : typeof value;
  assert.equal(type, schema.type, path);
  if (type === 'array') value.forEach((v, i) => check(schema.items, v, `${path}[${i}]`));
  if (type === 'object') {
    for (const k of schema.required) assert.ok(k in value, `${path}.${k} is missing`);
    for (const [k, v] of Object.entries(value)) {
      assert.ok(schema.properties[k], `${path}.${k} is not in the schema`);
      check(schema.properties[k], v, `${path}.${k}`);
    }
  }
}
async function data(name, args) {
  const r = await call(name, args);
  assert.ok(!r.isError, r.content[0].text);
  assert.deepEqual(JSON.parse(r.content[0].text), r.structuredContent);
  check(TOOLS.find((t) => t.name === name).outputSchema, r.structuredContent);
  return r.structuredContent;
}

test('initialize negotiates the protocol version', async () => {
  assert.equal((await rpc('initialize', { protocolVersion: '2025-06-18' })).result.protocolVersion, '2025-06-18');
  assert.equal((await rpc('initialize', { protocolVersion: '1999-01-01' })).result.protocolVersion, '2025-11-25');
});

test('every talk and transcript matches its output schema', async () => {
  for (const id of ids) {
    await data('get_talk', { id });
    await data('get_transcript', { id, to_seconds: 86400 });
  }
});

test('every topic has an overview', async () => {
  const { topics } = await data('list_topics', {});
  assert.ok(topics.length > 10);
  for (const { topic } of topics) assert.match((await data('get_topic', { topic })).markdown, /^# /);
});

test('search_talks filters and pages', async () => {
  assert.equal((await data('search_talks', {})).total, ids.length);
  const all = await data('search_talks', { query: 'kafka', limit: 50 });
  assert.ok(all.total > 10);
  const page = await data('search_talks', { query: 'kafka', limit: 5, offset: 5 });
  assert.deepEqual(page.talks, all.talks.slice(5, 10));
  assert.match(all.talks[0].title, /kafka/i);
  for (const t of (await data('search_talks', { year: 2025, topic: 'devops' })).talks) {
    assert.equal(t.year, 2025);
    assert.ok(t.topics.includes('devops'));
  }
  assert.equal((await data('search_talks', { query: 'zzzzqqq' })).total, 0);
});

test('get_transcript reads a range and searches', async () => {
  const id = '2026/53-M_26pMqU7vY';
  const range = await data('get_transcript', { id, from_seconds: 600, to_seconds: 900 });
  assert.ok(range.paragraphs.length && range.paragraphs.every((p) => p.seconds >= 600 && p.seconds <= 900));
  const found = await data('get_transcript', { id, query: 'קפקא' });
  assert.ok(found.paragraphs.length && found.paragraphs.every((p) => p.text.includes('קפקא')));
});

test('bad arguments give a tool error that the model can read', async () => {
  for (const [name, args] of [
    ['get_talk', {}], ['get_talk', { id: '../../etc' }], ['get_talk', { id: 5 }], ['search_talks', { limit: 999 }],
    ['search_talks', { topic: 'nope' }], ['search_talks', { q: 'x' }], ['search_talks', []], ['get_topic', { topic: '../x' }],
    ['get_transcript', { id: ids[0], from_seconds: 10, to_seconds: 5 }],
  ]) {
    const r = await call(name, args);
    assert.equal(r.isError, true, `${name} ${JSON.stringify(args)}`);
    assert.doesNotMatch(r.content[0].text, /did not answer/);
  }
});

test('protocol errors', async () => {
  assert.equal((await rpc('tools/call', { name: 'nope' })).error.code, -32602);
  assert.equal((await rpc('nope')).error.code, -32601);
  assert.equal((await post('{')).status, 400);
  assert.equal((await post([])).status, 400);
  assert.equal((await post('x'.repeat(70000))).status, 413);
  assert.equal((await post({ jsonrpc: '2.0', method: 'notifications/initialized' })).status, 202);
  assert.equal((await handle(new Request('https://x.test/mcp'))).status, 405);
  assert.equal((await handle(new Request('https://x.test/nope'))).status, 404);
});

test('server.json, the card, and the tools agree', async () => {
  const entry = JSON.parse(read('mcp/server.json'));
  const card = await (await handle(new Request('https://summit-mcp.reversim.com/.well-known/mcp/server-card.json'))).json();
  assert.equal(entry.version, VERSION);
  assert.equal(entry.name, card.name);
  assert.deepEqual(entry.remotes, card.remotes);
  assert.deepEqual(entry.icons, card.icons);
  assert.ok(entry.description.length <= 100);
  for (const t of TOOLS) assert.ok(t.annotations.readOnlyHint && t.outputSchema && t.description.length >= 80);
});
