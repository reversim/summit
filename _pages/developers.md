---
title: "Reversim Summit API and MCP: developer docs"
description: "Free, read-only access to the Reversim Summit talks as JSON or Markdown, with an MCP server and an agent skill. No API key and no login."
permalink: /developers/
layout: single
classes: wide
author_profile: false
---

Reversim Summit gives developers and AI agents free, read-only access to its talks from 2013 onward.
You can read the data as JSON or Markdown, connect to an MCP server, or install an agent skill.
You do not need an API key or a login. See [auth.md](/auth.md).

## Reversim Summit data API

The API is a set of static files. Send an HTTP GET request. There are no query parameters.
The [OpenAPI file](/openapi.json) describes each URL and the fields of each record.

| URL | Format | Content |
|---|---|---|
| [/wiki/talks.jsonl](/wiki/talks.jsonl) | JSON Lines | One record per talk |
| [/transcripts/search.json](/transcripts/search.json) | JSON (about 20 MB) | Every transcript paragraph with its time |
| `/transcripts/<year>/<NN>-<video_id>.md` | Markdown | The transcript of one talk |
| `/wiki/talks/<year>/<NN>-<video_id>.md` | Markdown | The summary of one talk |
| [/feeds/talks.schema.jsonl](/feeds/talks.schema.jsonl) | JSON Lines | One schema.org `VideoObject` per talk |
| [/llms.txt](/llms.txt) | Markdown | An index of the site |

### Example: find talks about Kafka

```sh
curl -s https://summit.reversim.com/wiki/talks.jsonl \
  | jq -r 'select(.technologies | index("Kafka")) | "\(.year) \(.title) \(.youtube)"'
```

### Fields of a talk record

* `id`, `year`, `title`, `speaker`, `youtube`, `language`
* `talk_type`, `audience_level`, `topics`, `tags`, `technologies`
* `summary`, `key_points` (a list of `sec` and `point`), `takeaways`, `questions`
* `wiki` and `transcript`: the site paths of the Markdown pages

An AI wrote the summaries from machine transcripts. Check important details in the video.

### Changes to the data

We can add fields to a talk record at any time. We do not rename or remove fields.
Ignore the fields that you do not know.

## Reversim podcast API

The Reversim podcast has its own HTTP API on `mcp.reversim.com`. It searches the episodes and their transcripts.
Read the [podcast API docs](https://www.reversim.com/api.html) or the [OpenAPI file](https://www.reversim.com/openapi.json).

## Reversim Summit MCP server

The Reversim Summit MCP server searches the talks of all years. It reads summaries, transcripts, and topic overviews.
The Reversim podcast has a separate MCP server. Both servers use Streamable HTTP and need no login.

| Server | URL | Use it for |
|---|---|---|
| Reversim Summit | `https://summit-mcp.reversim.com/mcp` | Conference talks from 2013 onward |
| [Reversim podcast](https://www.reversim.com/mcp.html) | `https://mcp.reversim.com/mcp` | Podcast episodes and their transcripts |

The summit server has these tools: `search_talks`, `get_talk`, `get_transcript`, `list_topics`, and `get_topic`.
All tools are read-only.

To add the servers to Claude Code:

```sh
claude mcp add --transport http reversim-summit https://summit-mcp.reversim.com/mcp
claude mcp add --transport http reversim-podcast https://mcp.reversim.com/mcp
```

## WebMCP tools

Each page of this site registers tools for AI agents that run in the browser:
`search_talks`, `get_talk`, `search_transcripts`, `get_transcript`, and `list_topics`.
The browser must support [WebMCP](https://webmachinelearning.github.io/webmcp/).

## Agent skill

The [transcriptions skill](/skills/transcriptions/SKILL.md) teaches an agent how to find, read, and cite talks.

```sh
npx skills add reversim/summit
```

## Source code

The site and its data are on GitHub: [reversim/summit](https://github.com/reversim/summit).
Other Reversim projects are in the [reversim organization](https://github.com/reversim).
