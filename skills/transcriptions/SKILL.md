---
name: transcriptions
description: Find, read, and cite talks from Reversim Summit, the Israeli software engineering conference (2013 onward). Use when a question is about a Reversim Summit talk, speaker, agenda, team, sponsors, or what was said about a topic at the summit.
---

# Reversim Summit archive

Reversim Summit is a community software conference in Israel, held every year since 2013.
The archive site is https://summit.reversim.com. Every page has a plain Markdown version for agents.
You need only HTTP GET. No API key.

If your client supports MCP, you can use the MCP server https://summit-mcp.reversim.com/mcp (no login).
Its tools are `search_talks`, `get_talk`, `get_transcript`, `list_topics`, and `get_topic`.
The rules in "Use and cite" also apply to its results.

## Entry points

| URL | Content |
|---|---|
| https://summit.reversim.com/llms.txt | Index of the whole site. Start here. |
| https://summit.reversim.com/developers.md | Data API, MCP servers, and WebMCP tools. |
| https://summit.reversim.com/llms-full.txt | All site pages in one file (no transcripts). |
| https://summit.reversim.com/<year>.md | One year: website, photos, YouTube playlist, team, sponsors, agenda (as text). |
| https://summit.reversim.com/wiki/index.md | **Talk wiki.** Topics, years, speakers, technologies. Start here for questions about content. |
| https://summit.reversim.com/wiki/topics/<slug>.md | One topic: overview, themes, how it changed over the years, different views, all talks. |
| https://summit.reversim.com/wiki/talks/<year>/<NN>-<video_id>.md | One talk: summary, key points with video links, takeaways, technologies. |
| https://summit.reversim.com/wiki/years/<year>.md | One year: overview, themes, and all talks of that year. |
| https://summit.reversim.com/wiki/speakers/index.md | All speakers. Each speaker page lists their talks. |
| https://summit.reversim.com/wiki/technologies.md | Technologies and the talks that discuss them. |
| https://summit.reversim.com/wiki/talks.jsonl | One JSON record per talk (year, topics, tags, technologies, language, type, summary). Use it for counts and charts. |
| https://summit.reversim.com/transcripts/index.md | Years that have talk transcripts, with counts. |
| https://summit.reversim.com/transcripts/<year>/index.md | Talks of one year: title, speaker, transcript link, video link. |
| https://summit.reversim.com/transcripts/<year>/<NN>-<video_id>.md | Transcript of one talk. |

Not all talks have a transcript yet. Read `transcripts/index.md` to see what exists.

## Find a talk

Use the wiki first, then the transcript. The wiki is in English, even for Hebrew talks.

1. By subject ("what did Reversim say about X"): read `wiki/index.md`, open the topic pages that match,
   then open the talk pages they link to. A topic page already compares the talks and lists "Start here" talks.
2. By technology: read `wiki/technologies.md`.
3. By speaker: read `wiki/speakers/index.md`, then the speaker page.
4. By year: read `wiki/years/<year>.md` for the themes of the year.
5. For counts, trends, and charts: download `wiki/talks.jsonl` and compute. Do not count by hand from pages.
   Fields: `id`, `year`, `title`, `speaker`, `youtube`, `language`, `talk_type`, `audience_level`,
   `topics` (topic slugs), `tags`, `technologies`, `summary`, `key_points` (list of `{sec, point}`),
   `takeaways`, `questions`, `wiki` and `transcript` (site paths of the talk's wiki page and transcript).
6. By agenda (time slot, track, day): read `<year>.md`. It has the agenda as text.
7. By exact words: the wiki does not have them. Search the transcripts. The site has a full-text search at
   https://summit.reversim.com/transcripts/ for people. Agents download the transcripts of candidate talks
   and search the text. Most talks are in Hebrew. Search in Hebrew and in English, because English terms stay
   in Latin script.

## Read a transcript

A transcript file has a header and a body:

```
# <talk title>

- Speaker: <name>
- Event: Reversim Summit <year>
- YouTube: https://www.youtube.com/watch?v=<video_id>
- Model: <model that made the transcript>

> Machine transcript, may contain errors.

---

[mm:ss] Paragraph text ...
[h:mm:ss] Paragraph text ...
```

- Each paragraph starts with the time from the start of the video.
- `Speaker 1:`, `Speaker 2:` mark different voices, usually in the Q&A at the end.
- `[?]` marks a word or part that was not clear.
- The text is verbatim speech, not a summary. Expect filler words and spoken style.

## Use and cite

- The wiki pages are LLM summaries of machine transcripts. Use them to find and compare talks.
  Before you quote or state a detail as fact, read the transcript paragraph at that time.
  Each key point on a talk page starts with a time, for example `[7:53]`. The talk page has a `Transcript:` link.
  Open the transcript and read the paragraph with that time stamp, or the paragraphs just after it.
- The transcripts are machine-made. Names, numbers, and rare terms can be wrong.
  Do not present a quote as exact. Check important claims in the video.
- Cite the talk title, the speaker, the year, and the video link at the time of the quote.
  Make the link from the YouTube URL and the timestamp: `[12:34]` becomes `&t=754s`.
  Example: `https://www.youtube.com/watch?v=<video_id>&t=754s`
- Answer in the language of the user, even when the talk is in Hebrew.

## Related

Reversim also has a Hebrew podcast ("רברס עם פלטפורמה", since 2009, 500+ episodes). It is a different source.
This skill covers the summit only. For the podcast:

- Index for agents: https://www.reversim.com/llms.txt
- MCP server (search episodes and transcripts, no login): https://mcp.reversim.com/mcp
- Many speakers are also podcast guests. To find both, search the speaker name in the wiki and in the podcast.
- Cite each source with its own link. Do not mix a talk and an episode in one citation.
