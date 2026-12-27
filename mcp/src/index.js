// Cloudflare Worker entry. The talk data is part of the bundle: deploy again after _wiki/talks.jsonl changes.
import talks from '../../_wiki/talks.jsonl';
import { createServer } from './server.js';

const handle = createServer(talks, {
  site: 'https://summit.reversim.com',
  async fetchText(url) {
    const r = await fetch(url, { cf: { cacheTtl: 3600, cacheEverything: true } });
    if (!r.ok) throw new Error(`HTTP ${r.status} for ${url}`);
    return r.text();
  },
});

export default { fetch: (request) => handle(request) };
