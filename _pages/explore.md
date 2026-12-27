---
title: Reversim Summit / What can you do with 13 years of talks?
description: "Examples of what you can do with 13 years of Reversim Summit talks: search, trends by topic and year, and charts with their data."
permalink: /explore/
layout: single
classes: wide
author_profile: false
---

<style>
.viz-tiles{display:flex;flex-wrap:wrap;gap:12px;margin:1em 0 1.5em}
.viz-tile{flex:1 1 140px;border:1px solid #3b4250;border-radius:8px;padding:12px 16px}
.viz-num{font-size:2em;font-weight:700;line-height:1.1;color:#eaeaea}
.viz-lbl{font-size:.8em;color:#a0a4ab}
figure.viz{margin:1em 0 1.5em;overflow-x:auto}
.viz-table{font-size:.75em;margin-top:.5em}
.viz-table summary{cursor:pointer;color:#a0a4ab}
.viz-table table{display:table;width:auto}
.viz-table td,.viz-table th{padding:2px 8px;text-align:right}
.viz-table td:first-child,.viz-table th:first-child{text-align:left}
</style>

686 Reversim Summit talks from 2013 to 2026 now have a transcript, a summary, and a place in a topic wiki.
People can search it. AI agents can read it. Here is what you can do with it, from a simple search to analytics.

{% include explore/hero.html %}

The archive has three layers:

* **[Transcripts](/transcripts/)**: the full text of every talk, with timestamps. Most talks are in Hebrew.
* **[Talk wiki](/wiki/)**: an LLM-written wiki over the transcripts, in English. One page per talk, topic, year, and speaker.
* **[Agent skill](/skills/transcriptions/SKILL.md)**: one file that teaches an AI agent how to use the first two.

## Give the archive to your agent

Tell any agent that can read the web (Claude, ChatGPT, Gemini, Cursor, and others):

```
Read https://summit.reversim.com/skills/transcriptions/SKILL.md and use it to answer:
<your question>
```

To install the skill in Claude Code:

```sh
mkdir -p ~/.claude/skills/transcriptions
curl -o ~/.claude/skills/transcriptions/SKILL.md https://summit.reversim.com/skills/transcriptions/SKILL.md
```

The examples below go from simple to advanced. All results are real.

## 1. Search the words

The [transcripts page](/transcripts/) has a full-text search. It finds the exact paragraph and starts the video there.

Tip: most talks are in Hebrew, so search in both scripts.
[kafka](/transcripts/?q=kafka) finds 10 talks.
[קפקא](/transcripts/?q=קפקא) finds 34 talks, because Hebrew speakers say the name in Hebrew.
Try also [חוב טכני](/transcripts/?q=חוב%20טכני) (technical debt, 18 talks) or [llm](/transcripts/?q=llm) (48 talks).

## 2. Jump to the moment

```
Where in the Reversim talks is the JavaScript event loop explained? Give me the exact minute.
```

The agent opens the [Frontend](/wiki/topics/frontend/) topic and the talk page, and answers:

> Yonatan Mevorach explains it in the 2015 Ignite talk "Loop into the Javascript Event Loop".
> At [3:18](/transcripts/2015/40-uWg8Vuz_k94/?t=198) he explains the loop that checks again and again for an event to handle, and how to keep a long task from blocking the browser.

## 3. Ask a question across 13 years

```
What did Reversim speakers learn from running microservices in production?
Cite the talks, with timestamps.
```

The agent reads the [Microservices](/wiki/topics/microservices/) topic page (50 talks, 2013–2026), then two talk pages:

> The community treats microservices as a tool for organizational scale, and warns that they are not a silver bullet.
> Tomer Gabel's [Microservices: A retrospective](/transcripts/2019/19-cR0d0hIpkxI/?t=473) (2019) says that the real driver is organizational scaling and inter-team dependencies ([7:53](/transcripts/2019/19-cR0d0hIpkxI/?t=473)), and that observability is an absolute requirement ([22:28](/transcripts/2019/19-cR0d0hIpkxI/?t=1348)).
> Natan Silnitsky's [Lessons learned from working with 2000 event-driven microservices](/transcripts/2022/21-MqRL2vwRlJg/?t=143) (2022) lists the problems at scale: message loss, out-of-order delivery, and payload limits ([2:23](/transcripts/2022/21-MqRL2vwRlJg/?t=143)). The fixes were version IDs on entities ([13:14](/transcripts/2022/21-MqRL2vwRlJg/?t=794)) and stored event IDs for idempotent consumers ([16:33](/transcripts/2022/21-MqRL2vwRlJg/?t=993)).

## 4. Find where speakers disagree

Each topic page has a "Different views" section. From [Frontend](/wiki/topics/frontend/):

> While many talks emphasize building feature-rich client-side single-page applications, others advocate returning to server-side apps and minimal JavaScript using tools like HTMX to avoid bundle-size bloat.
> See [Isomorphic Javascript - The Next Big Thing in Web Development](/wiki/talks/2015/27-XGo-GjbaL9U/) (2015) and [Server-Side Apps: The Real Alternative to React](/wiki/talks/2026/06-Nf4cE_Zns3o/) (2026).

## 5. Follow a speaker

```
What did Tomer Gabel talk about at Reversim, over the years?
```

The [speaker page](/wiki/speakers/tomer-gabel/) lists 8 talks from 2014 to 2025: from "DevOps Redux" (2014) and Scala adoption (2015), through event sourcing (2017) and a microservices retrospective (2019), to computer preservation (2025).
The [speakers list](/wiki/speakers/) lists every speaker, with their talks.

## 6. Analytics: the rise of AI and LLMs

```
Download https://summit.reversim.com/wiki/talks.jsonl.
Chart the share of talks per year about AI and LLMs, and about machine learning.
```

In 2026, 67% of the talks were about AI and LLMs (38 of 57), up from 45% in 2025 (25 of 56). From 2013 to 2022, it was never more than 7% of a year's talks.

{% include explore/ai.html %}

The archive has no talks from 2023. Hover over a point to see its value. The table under each chart has the numbers.

## 7. Analytics: what Reversim talked about, year by year

```
Make a heatmap of the 16 largest topics: the share of each year's talks.
```

{% include explore/topics.html %}

## 8. Analytics: technologies come and go

```
For each of these technologies, count the talks per year that discuss it:
Hadoop, Ruby, Scala, Angular, Docker, Kubernetes, React, TypeScript, and LLM APIs.
```

Hadoop, Ruby, and Scala peak in the first years. Docker comes before Kubernetes. LLM APIs appear in 2024 and jump in 2025.

{% include explore/tech.html %}

## 9. Analytics: the language of the talks

```
What share of the talks were in Hebrew, in English, or in both, per year?
```

{% include explore/lang.html %}

## Build your own

* [talks.jsonl](/wiki/talks.jsonl): one record per talk: year, title, speaker, topics, tags, technologies, language, type, level, summary, key points.
* [Wiki index](/wiki/), [technologies](/wiki/technologies/), [speakers](/wiki/speakers/). Each wiki page also has a Markdown version for agents: add `.md` to the path, for example [/wiki/index.md](/wiki/index.md).
* [llms.txt](/llms.txt): the index of the whole site for agents.

## Also: the Reversim podcast

The Hebrew podcast [רברס עם פלטפורמה](https://www.reversim.com/) has more than 500 episodes since 2009.
Agents can search its episodes and transcripts with its [MCP server](https://www.reversim.com/mcp.html) (`https://mcp.reversim.com/mcp`, no login).
Many summit speakers are also podcast guests.

The transcripts and the wiki are machine-made (Gemini Flash-Lite), so names and details can be wrong.
Before you quote a talk, check the transcript or the video.
