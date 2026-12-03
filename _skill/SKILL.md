---
name: reversim-summit
description: Find, read, and cite talks from Reversim Summit, the Israeli software engineering conference (2013 onward). Use when a question is about a Reversim Summit talk, speaker, agenda, team, sponsors, or what was said about a topic at the summit.
---

# Reversim Summit archive

Reversim Summit is a community software conference in Israel, held every year since 2013.
The archive site is https://summit.reversim.com. Every page has a plain Markdown version for agents.
You need only HTTP GET. No API key.

## Entry points

| URL | Content |
|---|---|
| https://summit.reversim.com/llms.txt | Index of the whole site. Start here. |
| https://summit.reversim.com/llms-full.txt | All site pages in one file (no transcripts). |
| https://summit.reversim.com/<year>.md | One year: website, photos, YouTube playlist, team, sponsors, agenda (as text). |
| https://summit.reversim.com/transcripts/index.md | Years that have talk transcripts, with counts. |
| https://summit.reversim.com/transcripts/<year>/index.md | Talks of one year: title, speaker, transcript link, video link. |
| https://summit.reversim.com/transcripts/<year>/<NN>-<video_id>.md | Transcript of one talk. |

Not all talks have a transcript yet. Read `transcripts/index.md` to see what exists.

## Find a talk

1. By topic or title: read `transcripts/<year>/index.md` for each year and match the titles.
   If you do not know the year, read all year indexes (they are small).
2. By speaker: the year indexes list the speaker after "by".
3. By agenda (time slot, track, day): read `<year>.md`. It has the agenda as text.
4. By what was said: the titles are not enough. Download the transcripts of the candidate talks and search their text.
   Most talks are in Hebrew. Search in Hebrew and in English, because English terms stay in Latin script.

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

- The transcripts are machine-made. Names, numbers, and rare terms can be wrong.
  Do not present a quote as exact. Check important claims in the video.
- Cite the talk title, the speaker, the year, and the video link at the time of the quote.
  Make the link from the YouTube URL and the timestamp: `[12:34]` becomes `&t=754s`.
  Example: `https://www.youtube.com/watch?v=<video_id>&t=754s`
- Answer in the language of the user, even when the talk is in Hebrew.

## Related

Reversim also has a Hebrew podcast ("רברס עם פלטפורמה"). It is a different source. This skill covers the summit only.
