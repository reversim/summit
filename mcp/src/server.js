// MCP server (Streamable HTTP, stateless, JSON responses) over the Reversim Summit talk archive.
// Read-only and without a login: all data is public on summit.reversim.com.
// createServer() has no Cloudflare parts, so the tests run it in Node.

export const VERSION = '1.0.0';
const PROTOCOLS = ['2025-11-25', '2025-06-18', '2025-03-26']; // Newest first.
const MAX_BODY = 64 * 1024;

/** A problem that the caller can correct. The message goes back to the model. */
class ToolError extends Error {}

const norm = (s) => String(s).toLowerCase().replace(/[\u0591-\u05C7]/g, '');
const words = (s) => norm(s ?? '').slice(0, 200).split(/\s+/).filter(Boolean);
const hasAll = (text, ws) => ws.every((w) => text.includes(w));

function integer(args, key, fallback, min, max) {
  const v = args[key];
  if (v === undefined || v === null) return fallback;
  if (!Number.isInteger(v) || v < min || v > max) throw new ToolError(`"${key}" must be an integer from ${min} to ${max}.`);
  return v;
}

function text(args, key, required = false) {
  const v = args[key];
  if (v === undefined || v === null || v === '') {
    if (required) throw new ToolError(`"${key}" is required.`);
    return '';
  }
  if (typeof v !== 'string') throw new ToolError(`"${key}" must be a string.`);
  return v.trim();
}

/** Paragraphs of a transcript file: [{seconds, text}]. The format is in AGENTS.md, "Talk transcripts". */
export function parseTranscript(md) {
  const body = md.slice(md.indexOf('\n---\n') + 5);
  const out = [];
  for (const block of body.split(/\n\s*\n/)) {
    const m = /^\[(?:(\d+):)?(\d+):(\d+)\]\s*([\s\S]*)$/.exec(block.trim());
    if (m) out.push({ seconds: Number(m[1] ?? 0) * 3600 + Number(m[2]) * 60 + Number(m[3]), text: m[4].replace(/\s+/g, ' ') });
  }
  return out;
}

// ── Tool definitions ─────────────────────────────────────────────────────────

const str = (description) => ({ type: 'string', description });
const int = (description, extra = {}) => ({ type: 'integer', description, ...extra });
const list = (items) => ({ type: 'array', items });
const object = (properties, required = Object.keys(properties)) => ({ type: 'object', properties, required });

const TALK = {
  id: str('Talk id. Use it in get_talk and get_transcript.'),
  year: int('Year of the summit.'),
  title: str('Talk title, in Hebrew or English.'),
  speaker: str('Speaker name. Empty when it is not known.'),
  language: str('Spoken language: he, en, mixed, or none.'),
  topics: list(str('Topic slug.')),
  summary: str('English summary, written by an AI.'),
  video: str('YouTube URL.'),
  page: str('Talk page on summit.reversim.com.'),
};
const ID = str('Talk id from search_talks, for example "2013/01-p12xEOD4d5w".');
const READ_ONLY = { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false };

export const TOOLS = [
  {
    name: 'search_talks',
    title: 'Search talks',
    description:
      'Find talks from Reversim Summit, the Israeli software conference (2013 onward), by subject, speaker, topic, technology, or year. Use this first for any question about the talks. It searches titles, English summaries, and key points, so query in English. Returns the total and a list of talks with ids, summaries, and video links.',
    inputSchema: object(
      {
        query: str('Words to find. All words must match, for example "kafka" or "technical debt".'),
        speaker: str('Full or partial speaker name.'),
        topic: str('Topic slug from list_topics, for example "devops".'),
        technology: str('Exact technology name, for example "Kubernetes".'),
        year: int('Only talks of this summit year, for example 2025.'),
        limit: int('Maximum number of talks.', { minimum: 1, maximum: 50, default: 10 }),
        offset: int('Number of talks to skip, to read the next page.', { minimum: 0, maximum: 10000, default: 0 }),
      },
      [],
    ),
    outputSchema: object({ total: int('Number of talks that match.'), talks: list(object(TALK)) }),
  },
  {
    name: 'get_talk',
    title: 'Get one talk',
    description:
      'Get the details of one Reversim Summit talk: summary, key points with video links at the correct time, takeaways, and technologies. Use it after search_talks. An AI wrote the text from a machine transcript, so check a quote with get_transcript.',
    inputSchema: object({ id: ID }),
    outputSchema: object({
      ...TALK,
      technologies: list(str('Technology name.')),
      key_points: list(object({ seconds: int('Time in the video.'), point: str('The key point.'), video: str('YouTube URL at this time.') })),
      takeaways: list(str('A takeaway.')),
      transcript: str('URL of the transcript in Markdown.'),
    }),
  },
  {
    name: 'get_transcript',
    title: 'Read or search a transcript',
    description:
      'Read what was said in one Reversim Summit talk, with times. Give a time range to read a part (15 minutes by default), or give "query" to find the paragraphs with those words in the full talk. Use it for quotes and details. Most talks are in Hebrew, so search in Hebrew and in English. The machine transcript can contain errors.',
    inputSchema: object(
      {
        id: ID,
        query: str('Optional. Return only the paragraphs that contain all these words. Without a time range, it searches the full talk.'),
        from_seconds: int('Start time in the video.', { minimum: 0, maximum: 86400, default: 0 }),
        to_seconds: int('End time in the video. Default: 900 seconds after from_seconds.', { minimum: 0, maximum: 86400 }),
      },
      ['id'],
    ),
    outputSchema: object({
      id: TALK.id,
      title: TALK.title,
      speaker: TALK.speaker,
      duration_seconds: int('Time of the last paragraph of the transcript.'),
      paragraphs: list(object({ seconds: int('Time in the video.'), text: str('The spoken words.'), video: str('YouTube URL at this time.') })),
    }),
  },
  {
    name: 'list_topics',
    title: 'List topics',
    description:
      'List the topics of the Reversim Summit archive with the number of talks for each. Use it to see which subjects the archive has, or to get a topic slug for search_talks and get_topic.',
    inputSchema: object({}),
    outputSchema: object({ topics: list(object({ topic: str('Topic slug.'), talks: int('Number of talks.'), page: str('Topic page.') })) }),
  },
  {
    name: 'get_topic',
    title: 'Get a topic overview',
    description:
      'Get the overview of one topic across all years of Reversim Summit: the main themes, how the subject changed, the different views, and the talks to start with. Use it for broad questions, before you read single talks. An AI wrote the text. Returns Markdown.',
    inputSchema: object({ topic: str('Topic slug from list_topics, for example "microservices".') }),
    outputSchema: object({ topic: str('Topic slug.'), page: str('Topic page.'), markdown: str('The overview in Markdown.') }),
  },
].map((t) => ({ ...t, annotations: READ_ONLY }));

// ── Server ───────────────────────────────────────────────────────────────────

/**
 * @param {string} jsonl the content of _wiki/talks.jsonl
 * @param {{site: string, fetchText: (url: string) => Promise<string>}} options
 */
export function createServer(jsonl, { site, fetchText }) {
  const talks = jsonl.split('\n').filter(Boolean).map((l) => JSON.parse(l)).sort((a, b) => b.year - a.year);
  const byId = new Map(talks.map((t) => [t.id, t]));
  const index = new Map(talks.map((t) => [t.id, {
    title: norm(t.title),
    speaker: norm(t.speaker),
    all: norm([t.title, t.speaker, t.summary, ...t.tags, ...t.technologies, ...t.key_points.map((k) => k.point)].join(' ')),
  }]));
  const topics = new Map();
  for (const t of talks) for (const s of t.topics) topics.set(s, (topics.get(s) ?? 0) + 1);

  const at = (t, seconds) => `${t.youtube}&t=${seconds}s`;
  const topicPage = (slug) => `${site}/wiki/topics/${slug}/`;
  const brief = (t) => ({
    id: t.id, year: t.year, title: t.title, speaker: t.speaker, language: t.language,
    topics: t.topics, summary: t.summary, video: t.youtube, page: site + t.wiki.replace(/\.md$/, '/'),
  });
  const talk = (args) => {
    const id = text(args, 'id', true);
    const t = byId.get(id);
    if (!t) throw new ToolError(`No talk has the id "${id.slice(0, 80)}". Use search_talks to find the id.`);
    return t;
  };

  const run = {
    search_talks(args) {
      const query = words(text(args, 'query'));
      const speaker = words(text(args, 'speaker'));
      const topic = text(args, 'topic');
      const technology = norm(text(args, 'technology'));
      const year = integer(args, 'year', null, 2013, 2100);
      const limit = integer(args, 'limit', 10, 1, 50);
      const offset = integer(args, 'offset', 0, 0, 10000);
      if (topic && !topics.has(topic)) throw new ToolError(`No topic "${topic.slice(0, 60)}". Use list_topics.`);
      const hits = talks.filter((t) => {
        const x = index.get(t.id);
        return (year === null || t.year === year) && (!topic || t.topics.includes(topic)) && hasAll(x.speaker, speaker)
          && (!technology || t.technologies.some((n) => norm(n) === technology)) && hasAll(x.all, query);
      });
      // Talks with all the words in the title come first. The sort is stable, so the newest stay first in each group.
      if (query.length) hits.sort((a, b) => hasAll(index.get(b.id).title, query) - hasAll(index.get(a.id).title, query));
      return { total: hits.length, talks: hits.slice(offset, offset + limit).map(brief) };
    },
    get_talk(args) {
      const t = talk(args);
      return {
        ...brief(t),
        technologies: t.technologies,
        key_points: t.key_points.map((k) => ({ seconds: k.sec, point: k.point, video: at(t, k.sec) })),
        takeaways: t.takeaways,
        transcript: site + t.transcript,
      };
    },
    async get_transcript(args) {
      const t = talk(args);
      const query = words(text(args, 'query'));
      const from = integer(args, 'from_seconds', 0, 0, 86400);
      const to = integer(args, 'to_seconds', query.length ? 86400 : from + 900, 0, 86400);
      if (to < from) throw new ToolError('"to_seconds" must not be less than "from_seconds".');
      const all = parseTranscript(await fetchText(site + t.transcript));
      return {
        id: t.id, title: t.title, speaker: t.speaker, duration_seconds: all.at(-1)?.seconds ?? 0,
        paragraphs: all.filter((p) => p.seconds >= from && p.seconds <= to && hasAll(norm(p.text), query))
          .map((p) => ({ ...p, video: at(t, p.seconds) })),
      };
    },
    list_topics() {
      return { topics: [...topics].sort((a, b) => b[1] - a[1]).map(([topic, n]) => ({ topic, talks: n, page: topicPage(topic) })) };
    },
    async get_topic(args) {
      const topic = text(args, 'topic', true);
      if (!topics.has(topic)) throw new ToolError(`No topic "${topic.slice(0, 60)}". Use list_topics.`);
      return { topic, page: topicPage(topic), markdown: await fetchText(`${site}/wiki/topics/${topic}.md`) };
    },
  };

  const info = { name: 'reversim-summit', title: 'Reversim Summit talk archive', version: VERSION };
  const ok = (id, result) => ({ jsonrpc: '2.0', id, result });
  const fail = (id, code, message) => ({ jsonrpc: '2.0', id: id ?? null, error: { code, message } });
  const isObject = (v) => typeof v === 'object' && v !== null && !Array.isArray(v);

  async function callTool(id, params) {
    const name = String(params.name ?? '');
    if (!TOOLS.some((t) => t.name === name)) return fail(id, -32602, `Unknown tool: ${name.slice(0, 60)}. Use tools/list.`);
    try {
      const args = params.arguments ?? {};
      if (!isObject(args)) throw new ToolError('"arguments" must be an object.');
      const known = Object.keys(TOOLS.find((t) => t.name === name).inputSchema.properties);
      const unknown = Object.keys(args).find((k) => !known.includes(k));
      if (unknown) throw new ToolError(`Unknown argument "${unknown.slice(0, 60)}". ${name} accepts: ${known.join(', ') || 'no arguments'}.`);
      const data = await run[name](args);
      // The same JSON two times: structuredContent for clients that read outputSchema, text for the others.
      return ok(id, { content: [{ type: 'text', text: JSON.stringify(data) }], structuredContent: data });
    } catch (e) {
      if (!(e instanceof ToolError)) console.error('tool error', name, e);
      const message = e instanceof ToolError ? e.message : 'The archive did not answer. Try again later.';
      return ok(id, { content: [{ type: 'text', text: message }], isError: true });
    }
  }

  /** Answers one JSON-RPC message. Returns null for a notification. */
  async function handleRpc(msg) {
    if (!isObject(msg) || msg.jsonrpc !== '2.0' || typeof msg.method !== 'string') return fail(null, -32600, 'Invalid Request');
    if (msg.id === undefined) return null;
    const params = isObject(msg.params) ? msg.params : {};
    switch (msg.method) {
      case 'initialize':
        return ok(msg.id, {
          protocolVersion: PROTOCOLS.includes(params.protocolVersion) ? params.protocolVersion : PROTOCOLS[0],
          capabilities: { tools: {} },
          serverInfo: info,
          instructions:
            'Archive of the talks of Reversim Summit, a software conference in Israel (2013 onward). Start with search_talks or get_topic. Summaries are written by an AI from machine transcripts. Before you quote a speaker, read the paragraph with get_transcript. Cite the talk title, speaker, year, and the video link at the correct time. This server does not have the Reversim podcast.',
        });
      case 'ping':
        return ok(msg.id, {});
      case 'tools/list':
        return ok(msg.id, { tools: TOOLS });
      case 'tools/call':
        return callTool(msg.id, params);
      default:
        return fail(msg.id, -32601, `Method not found: ${msg.method.slice(0, 60)}`);
    }
  }

  const CORS = {
    'access-control-allow-origin': '*',
    'access-control-allow-methods': 'POST, GET, OPTIONS',
    'access-control-allow-headers': 'content-type, accept, mcp-protocol-version, mcp-session-id',
  };
  const json = (body, status = 200) =>
    new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json; charset=utf-8', ...CORS } });

  const card = (origin) => ({
    $schema: 'https://static.modelcontextprotocol.io/schemas/mcp-server-card/v1.json',
    name: 'com.reversim/summit',
    title: info.title,
    version: VERSION,
    description: 'Search the talks, summaries, and transcripts of Reversim Summit (2013 onward). Read-only, free, no login.',
    websiteUrl: `${site}/developers/`,
    icons: [{ src: `${site}/assets/images/reversim-logo.png`, mimeType: 'image/png', sizes: ['75x75'] }],
    serverInfo: info,
    protocolVersion: PROTOCOLS[0],
    transport: { type: 'streamable-http', endpoint: `${origin}/mcp` },
    remotes: [{ type: 'streamable-http', url: `${origin}/mcp` }],
    authentication: { required: false, schemes: [] },
    capabilities: { tools: {} },
    tools: TOOLS.map(({ name, description, annotations }) => ({ name, description, annotations })),
  });

  /** Answers an HTTP request. */
  return async function handle(request) {
    const { pathname, origin } = new URL(request.url);
    if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
    if (request.method === 'GET' && ['/.well-known/mcp/server-card.json', '/mcp/server-card'].includes(pathname)) return json(card(origin));
    if (request.method === 'GET' && pathname === '/') {
      return new Response(`Reversim Summit MCP server.\nEndpoint: ${origin}/mcp (Streamable HTTP, no login).\nDocs: ${site}/developers/\n`,
        { headers: { 'content-type': 'text/plain; charset=utf-8', ...CORS } });
    }
    if (pathname !== '/mcp') return json({ error: { code: 'not_found', message: `Use ${origin}/mcp.` } }, 404);
    if (request.method !== 'POST') return new Response(null, { status: 405, headers: { allow: 'POST, OPTIONS', ...CORS } });
    const body = await request.text();
    if (body.length > MAX_BODY) return json(fail(null, -32600, 'Request too large'), 413);
    let msg;
    try {
      msg = JSON.parse(body);
    } catch {
      return json(fail(null, -32700, 'Parse error'), 400);
    }
    const reply = await handleRpc(msg);
    if (reply === null) return new Response(null, { status: 202, headers: CORS });
    return json(reply, reply.error?.code === -32600 ? 400 : 200);
  };
}
