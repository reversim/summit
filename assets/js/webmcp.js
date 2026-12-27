// WebMCP: read-only tools over the talk archive, for AI agents that run in the browser.
// The tools read static files of this site. The files load only when an agent calls a tool.
// Current draft: window.toolManager (https://webmachinelearning.github.io/webmcp/).
// Older drafts and the Chrome origin trial: document.modelContext, then navigator.modelContext.
(function () {
  'use strict';

  var cache = {};
  function load(path, parse) {
    if (!cache[path]) {
      cache[path] = fetch(path).then(function (r) {
        if (!r.ok) throw new Error('Could not load ' + path + ' (HTTP ' + r.status + ').');
        return r.text();
      }).then(parse);
      cache[path].catch(function () { delete cache[path]; });
    }
    return cache[path];
  }
  function talks() {
    return load('/wiki/talks.jsonl', function (s) {
      return s.split('\n').filter(Boolean).map(function (l) { return JSON.parse(l); });
    });
  }
  function paragraphs() { return load('/transcripts/search.json', JSON.parse); }

  function norm(s) { return String(s).toLowerCase().replace(/[\u0591-\u05C7]/g, ''); }
  function words(s) { return norm(s || '').split(/\s+/).filter(Boolean); }
  function hasAll(text, ws) { return ws.every(function (w) { return text.indexOf(w) >= 0; }); }
  function site(path) { return location.origin + path; }
  function pageUrl(mdPath) { return site(mdPath.replace(/\.md$/, '/')); }
  function at(youtube, sec) { return youtube + '&t=' + sec + 's'; }
  function int(value, fallback, min, max) {
    var n = value === undefined || value === null ? fallback : Math.floor(Number(value));
    if (!(n >= min && n <= max)) throw new Error('Expected a number from ' + min + ' to ' + max + ', got ' + value + '.');
    return n;
  }
  function brief(t) {
    return {
      id: t.id, year: t.year, title: t.title, speaker: t.speaker, language: t.language,
      topics: t.topics, summary: t.summary, video: t.youtube, page: pageUrl(t.wiki)
    };
  }
  function findTalk(id) {
    return talks().then(function (all) {
      var t = all.filter(function (k) { return k.id === id; })[0];
      if (!t) throw new Error('No talk has the id "' + id + '". Use an id from search_talks, for example "2013/01-p12xEOD4d5w".');
      return t;
    });
  }

  function searchTalks(a) {
    var limit = int(a.limit, 10, 1, 50), q = words(a.query), sp = words(a.speaker), tech = norm(a.technology || '');
    return talks().then(function (all) {
      var hits = all.filter(function (t) {
        if (a.year && t.year !== Number(a.year)) return false;
        if (a.topic && t.topics.indexOf(a.topic) < 0) return false;
        if (!hasAll(norm(t.speaker), sp)) return false;
        if (tech && !t.technologies.some(function (x) { return norm(x) === tech; })) return false;
        if (!q.length) return true;
        return hasAll(norm([t.title, t.speaker, t.summary, t.tags.join(' '), t.technologies.join(' '),
          t.key_points.map(function (k) { return k.point; }).join(' ')].join(' ')), q);
      });
      // Title matches first, then the newest talks.
      var score = function (t) { return q.length && hasAll(norm(t.title), q) ? 1 : 0; };
      hits.sort(function (x, y) { return score(y) - score(x) || y.year - x.year; });
      return { total: hits.length, talks: hits.slice(0, limit).map(brief) };
    });
  }

  function getTalk(a) {
    return findTalk(a.id).then(function (t) {
      var r = brief(t);
      r.technologies = t.technologies;
      r.key_points = t.key_points.map(function (k) { return { seconds: k.sec, point: k.point, video: at(t.youtube, k.sec) }; });
      r.takeaways = t.takeaways;
      r.transcript = site(t.transcript);
      return r;
    });
  }

  function searchTranscripts(a) {
    var limit = int(a.limit, 10, 1, 50), q = words(a.query);
    if (!q.length) throw new Error('"query" must have at least one word.');
    return paragraphs().then(function (all) {
      var total = 0, out = [];
      all.forEach(function (k) {
        if (a.year && k.y !== Number(a.year)) return;
        k.p.forEach(function (p) {
          if (!hasAll(norm(p[1]), q)) return;
          total++;
          if (out.length < limit) {
            out.push({
              talk_id: k.u.replace(/^\/transcripts\/|\/$/g, ''), title: k.ti, speaker: k.s, year: k.y,
              seconds: p[0], text: p[1], page: site(k.u + '?t=' + p[0])
            });
          }
        });
      });
      return { total: total, passages: out };
    });
  }

  function getTranscript(a) {
    var from = int(a.from_seconds, 0, 0, 1e6), to = int(a.to_seconds, from + 900, from, 1e6);
    return Promise.all([findTalk(a.id), paragraphs()]).then(function (r) {
      var t = r[0], k = r[1].filter(function (x) { return x.u === '/transcripts/' + t.id + '/'; })[0];
      if (!k) throw new Error('The talk "' + a.id + '" has no transcript.');
      return {
        id: t.id, title: t.title, speaker: t.speaker,
        paragraphs: k.p.filter(function (p) { return p[0] >= from && p[0] <= to; }).map(function (p) {
          return { seconds: p[0], text: p[1], video: at(t.youtube, p[0]) };
        })
      };
    });
  }

  function listTopics() {
    return talks().then(function (all) {
      var n = {};
      all.forEach(function (t) { t.topics.forEach(function (s) { n[s] = (n[s] || 0) + 1; }); });
      return {
        topics: Object.keys(n).sort(function (x, y) { return n[y] - n[x]; }).map(function (s) {
          return { topic: s, talks: n[s], page: site('/wiki/topics/' + s + '/') };
        })
      };
    });
  }

  // Adapts a tool to the current draft (window.toolManager). The tools below use the older, flat format.
  function adapter(toolManager) {
    return {
      registerTool: function (tool) {
        var ready = toolManager.registerTool({
          name: tool.name,
          naturalLanguageProperties: {
            title: tool.title, description: tool.description, inputSchema: tool.inputSchema, outputSchema: tool.outputSchema,
            annotations: { effectHint: 'none', outputTrustHint: 'untrusted', audienceHint: 'user' }
          },
          execute: tool.execute
        });
        if (toolManager.waitForToolsUntil) toolManager.waitForToolsUntil(ready);
        return ready;
      }
    };
  }

  var modelContext = window.toolManager ? adapter(window.toolManager) : (document.modelContext || navigator.modelContext);
  if (!modelContext) return;

  // Keep each registration a plain literal, with no loops or shared schema parts. Scanners read this code without running it.

  modelContext.registerTool({
    name: 'search_talks',
    title: 'Search talks',
    description: 'Find Reversim Summit talks (2013 onward) by subject, speaker, topic, technology, or year. Use this first for questions about what was presented at the summit. It searches titles and English summaries, so query in English. Returns the talk ids, summaries, and video links.',
    inputSchema: {
      type: 'object',
      properties: {
        query: { type: 'string', description: 'Words to find. All words must match, for example "kafka" or "technical debt".' },
        speaker: { type: 'string', description: 'Full or partial speaker name.' },
        topic: { type: 'string', description: 'Topic slug from list_topics, for example "devops".' },
        technology: { type: 'string', description: 'Exact technology name, for example "Kubernetes".' },
        year: { type: 'integer', description: 'Only talks of this summit year, for example 2025.' },
        limit: { type: 'integer', minimum: 1, maximum: 50, default: 10, description: 'Maximum number of results.' }
      },
      required: []
    },
    outputSchema: {
      type: 'object',
      properties: {
        total: { type: 'integer' },
        talks: { type: 'array', items: {
          type: 'object',
          properties: {
            id: { type: 'string' },
            year: { type: 'integer' },
            title: { type: 'string' },
            speaker: { type: 'string' },
            language: { type: 'string' },
            topics: { type: 'array', items: { type: 'string' } },
            summary: { type: 'string' },
            video: { type: 'string', description: 'YouTube URL of the talk.' },
            page: { type: 'string', description: 'Summary page of the talk.' }
          },
          required: ['id', 'year', 'title', 'speaker', 'language', 'topics', 'summary', 'video', 'page']
        } }
      },
      required: ['total', 'talks']
    },
    annotations: { readOnlyHint: true, destructiveHint: false, untrustedContentHint: true },
    execute: async function (input) { return searchTalks(input || {}); }
  });

  modelContext.registerTool({
    name: 'get_talk',
    title: 'Get one talk',
    description: 'Get the summary of one Reversim Summit talk: key points with video links at the correct time, takeaways, and technologies. Use it after search_talks. The summary is written by an AI from a machine transcript.',
    inputSchema: {
      type: 'object',
      properties: {
        id: { type: 'string', description: 'Talk id from search_talks or search_transcripts, for example "2013/01-p12xEOD4d5w".' }
      },
      required: ['id']
    },
    outputSchema: {
      type: 'object',
      properties: {
        id: { type: 'string' },
        year: { type: 'integer' },
        title: { type: 'string' },
        speaker: { type: 'string' },
        language: { type: 'string' },
        topics: { type: 'array', items: { type: 'string' } },
        summary: { type: 'string' },
        video: { type: 'string', description: 'YouTube URL of the talk.' },
        page: { type: 'string', description: 'Summary page of the talk.' },
        technologies: { type: 'array', items: { type: 'string' } },
        key_points: { type: 'array', items: {
          type: 'object',
          properties: {
            seconds: { type: 'integer' },
            point: { type: 'string' },
            video: { type: 'string' }
          },
          required: ['seconds', 'point', 'video']
        } },
        takeaways: { type: 'array', items: { type: 'string' } },
        transcript: { type: 'string' }
      },
      required: ['id', 'year', 'title', 'speaker', 'language', 'topics', 'summary', 'video', 'page', 'technologies', 'key_points', 'takeaways', 'transcript']
    },
    annotations: { readOnlyHint: true, destructiveHint: false, untrustedContentHint: true },
    execute: async function (input) { return getTalk(input || {}); }
  });

  modelContext.registerTool({
    name: 'search_transcripts',
    title: 'Search transcripts',
    description: 'Search the exact words that speakers said in Reversim Summit talks. Use it for quotes and for details that the summaries do not have. Most talks are in Hebrew, so search in Hebrew and in English. Returns passages with the time in the video. The first call loads about 6 MB.',
    inputSchema: {
      type: 'object',
      properties: {
        query: { type: 'string', description: 'Words to find in one paragraph, for example "קפקא" or "kafka".' },
        year: { type: 'integer', description: 'Only talks of this summit year, for example 2025.' },
        limit: { type: 'integer', minimum: 1, maximum: 50, default: 10, description: 'Maximum number of results.' }
      },
      required: ['query']
    },
    outputSchema: {
      type: 'object',
      properties: {
        total: { type: 'integer' },
        passages: { type: 'array', items: {
          type: 'object',
          properties: {
            talk_id: { type: 'string' },
            title: { type: 'string' },
            speaker: { type: 'string' },
            year: { type: 'integer' },
            seconds: { type: 'integer' },
            text: { type: 'string' },
            page: { type: 'string' }
          },
          required: ['talk_id', 'title', 'speaker', 'year', 'seconds', 'text', 'page']
        } }
      },
      required: ['total', 'passages']
    },
    annotations: { readOnlyHint: true, destructiveHint: false, untrustedContentHint: true },
    execute: async function (input) { return searchTranscripts(input || {}); }
  });

  modelContext.registerTool({
    name: 'get_transcript',
    title: 'Read a transcript',
    description: 'Read a time range of the transcript of one Reversim Summit talk. Use it to check a quote or to read the text around a search result. Returns 15 minutes by default. The machine transcript can contain errors.',
    inputSchema: {
      type: 'object',
      properties: {
        id: { type: 'string', description: 'Talk id from search_talks or search_transcripts, for example "2013/01-p12xEOD4d5w".' },
        from_seconds: { type: 'integer', minimum: 0, default: 0, description: 'Start time in the video, in seconds.' },
        to_seconds: { type: 'integer', minimum: 0, description: 'End time in seconds. Default: 900 seconds after from_seconds.' }
      },
      required: ['id']
    },
    outputSchema: {
      type: 'object',
      properties: {
        id: { type: 'string' },
        title: { type: 'string' },
        speaker: { type: 'string' },
        paragraphs: { type: 'array', items: {
          type: 'object',
          properties: {
            seconds: { type: 'integer' },
            text: { type: 'string' },
            video: { type: 'string' }
          },
          required: ['seconds', 'text', 'video']
        } }
      },
      required: ['id', 'title', 'speaker', 'paragraphs']
    },
    annotations: { readOnlyHint: true, destructiveHint: false, untrustedContentHint: true },
    execute: async function (input) { return getTranscript(input || {}); }
  });

  modelContext.registerTool({
    name: 'list_topics',
    title: 'List topics',
    description: 'List the topics of the Reversim Summit archive with the number of talks in each. Use it to get a topic slug for search_talks, or to see which subjects the archive has.',
    inputSchema: { type: 'object', properties: {} },
    outputSchema: {
      type: 'object',
      properties: {
        topics: { type: 'array', items: {
          type: 'object',
          properties: {
            topic: { type: 'string' },
            talks: { type: 'integer' },
            page: { type: 'string' }
          },
          required: ['topic', 'talks', 'page']
        } }
      },
      required: ['topics']
    },
    annotations: { readOnlyHint: true, destructiveHint: false, untrustedContentHint: true },
    execute: async function (input) { return listTopics(input || {}); }
  });
})();
