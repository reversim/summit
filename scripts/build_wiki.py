#!/usr/bin/env python3
"""Build the talk wiki (_wiki/) from the transcripts (_transcripts/), in the "LLM wiki" pattern.

Layers:
  _transcripts/   raw sources. Never changed by this script.
  _wiki/data/     what the LLM extracted (JSON). Committed, so `render` needs no API key.
  _wiki/*.md      the wiki pages. Written by `render` only. Do not edit them by hand.

Stages (run in this order; each one is resumable and skips work that is done):
  ingest   one LLM call per talk -> _wiki/data/talks/<year>/<stem>.json
  topics   one LLM call: free tags -> canonical topic list -> _wiki/data/topics.json
  synth    one LLM call per topic and per year -> _wiki/data/synth/{topics,years}/<id>.json
  render   no LLM: writes all the Markdown pages, index.md and log.md

Usage:
  GEMINI_API_KEY=... uv run --with google-genai python3 scripts/build_wiki.py ingest [--years 2020 2021] [--batch]
  GEMINI_API_KEY=... uv run --with google-genai python3 scripts/build_wiki.py topics
  GEMINI_API_KEY=... uv run --with google-genai python3 scripts/build_wiki.py synth [--only years|topics]
  python3 scripts/build_wiki.py render
"""
import argparse
import datetime
import json
import os
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_llms import ROOT, read_transcripts  # noqa: E402

WIKI = ROOT / "_wiki"
DATA = WIKI / "data"
MODEL = "gemini-3.5-flash-lite"
PRICE_IN, PRICE_OUT = 0.30, 2.50  # USD per 1M tokens, standard tier. Batch is half price.
TS_RE = re.compile(r"^\[((?:\d+:)?\d+:\d\d)\]", re.M)

# ---------------------------------------------------------------- helpers


def secs(ts):
    p = [int(x) for x in ts.strip("[]").split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]


def slug(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s or "x"


def talk_id(year, name):
    return "%s/%s" % (year, name[:-3])


def load_json(p, default=None):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def save_json(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def client():
    from google import genai
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        sys.exit("GEMINI_API_KEY is not set")
    return genai.Client(api_key=key, http_options={"api_version": "v1beta"})


def config(schema, max_out=8192):
    from google.genai import types
    return types.GenerateContentConfig(
        response_mime_type="application/json", response_schema=schema,
        thinking_config=types.ThinkingConfig(thinking_level="minimal"),
        max_output_tokens=max_out, temperature=0.2)


def usage_cost(resp, batch=False):
    u = resp.usage_metadata
    i = u.prompt_token_count or 0
    o = (u.candidates_token_count or 0) + (u.thoughts_token_count or 0)
    return (i * PRICE_IN + o * PRICE_OUT) / 1e6 * (0.5 if batch else 1.0)


def call(cl, prompt, schema, max_out=8192, tries=5):
    delay = 5
    for a in range(tries):
        try:
            r = cl.models.generate_content(model=MODEL, contents=prompt, config=config(schema, max_out))
            return json.loads(r.text), usage_cost(r)
        except Exception as e:  # noqa: BLE001
            if a == tries - 1:
                raise
            print("  retry after:", str(e)[:150], flush=True)
            time.sleep(delay)
            delay *= 2


def log(kind, what):
    p = WIKI / "data" / "log.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"date": datetime.date.today().isoformat(), "kind": kind, "what": what},
                           ensure_ascii=False) + "\n")


# ---------------------------------------------------------------- ingest

TALK_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "summary": {"type": "STRING"},
        "language": {"type": "STRING", "enum": ["he", "en", "mixed", "none"]},
        "talk_type": {"type": "STRING", "enum": ["talk", "ignite", "panel", "keynote", "workshop", "session", "other"]},
        "audience_level": {"type": "STRING", "enum": ["intro", "intermediate", "advanced", "general"]},
        "key_points": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
            "t": {"type": "STRING"}, "point": {"type": "STRING"}}, "required": ["t", "point"]}},
        "takeaways": {"type": "ARRAY", "items": {"type": "STRING"}},
        "tags": {"type": "ARRAY", "items": {"type": "STRING"}},
        "technologies": {"type": "ARRAY", "items": {"type": "STRING"}},
        "questions": {"type": "ARRAY", "items": {"type": "STRING"}},
    },
    "required": ["summary", "language", "talk_type", "audience_level", "key_points", "takeaways", "tags",
                 "technologies", "questions"],
}

TALK_PROMPT = """You build a wiki of talks from Reversim Summit, an Israeli software engineering conference.
Below is the machine transcript of one talk. Most talks are in Hebrew. The transcript can have errors.

Return JSON. Write everything in English.
- summary: 3 to 5 sentences. What the talk is about, the main argument, and what the audience learns.
  Call the speaker "the speaker". Do not name people. Do not name the speaker's employer.
- language: the main spoken language ("he" Hebrew, "en" English, "mixed", or "none" if there is no speech).
- talk_type: "ignite" for a 5-minute talk, "panel" for several speakers in discussion, "session" for a group
  session with several short stories, "keynote", "workshop", "talk" otherwise, "other" for clips and intros.
- audience_level: "intro", "intermediate", "advanced", or "general" (not technical).
- key_points: 4 to 8 items, in the order of the talk. "t" is the timestamp of the transcript paragraph where
  the point is made, copied exactly as it appears, for example "[12:34]" or "[1:02:03]". "point" is one sentence.
- takeaways: 2 to 4 practical lessons a listener can apply.
- tags: 4 to 8 short lowercase topic tags in English, for example "microservices", "hiring",
  "postgres performance", "career growth". Use general, reusable terms, not the talk title.
- technologies: named languages, frameworks, databases, tools, cloud services and products that the talk
  discusses (not only mentions in passing). Use the official English spelling. Omit a name if you are not sure
  of its spelling.
- questions: 2 to 3 questions that this talk answers well, as a developer would ask them.

Talk title: {title}
Speaker: {speaker}
Event: Reversim Summit {year}

TRANSCRIPT:
{body}
"""


def talk_prompt(year, t):
    body = t["text"].split("\n---\n", 1)[-1].strip()
    return TALK_PROMPT.format(title=t["title"], speaker=t["speaker"] or "(unknown)", year=year, body=body)


def fix_points(data, text):
    """Snap each key-point timestamp to a real paragraph timestamp in the transcript."""
    stamps = sorted({secs(m) for m in TS_RE.findall(text)})
    out = []
    for kp in data.get("key_points", []):
        m = re.search(r"(\d+:)?\d+:\d\d", kp.get("t", ""))
        if not m or not stamps:
            continue
        s = secs(m.group(0))
        best = max([x for x in stamps if x <= s] or [stamps[0]])
        out.append({"sec": best, "point": kp["point"].strip()})
    data["key_points"] = out
    return data


def todo_talks(years):
    tr = read_transcripts()
    out = []
    for y in sorted(tr):
        if years and y not in years:
            continue
        for t in tr[y]:
            p = DATA / "talks" / str(y) / (t["name"][:-3] + ".json")
            if not p.exists():
                out.append((y, t, p))
    return out


def finish_talk(y, t, p, data, cost):
    data = fix_points(data, t["text"])
    data.update({"id": talk_id(y, t["name"]), "year": y, "title": t["title"], "speaker": t["speaker"],
                 "youtube": t["youtube"], "model": MODEL, "cost_usd": round(cost, 5)})
    data["tags"] = sorted({x.strip().lower() for x in data.get("tags", []) if x.strip()})
    save_json(p, data)


def ingest(args):
    todo = todo_talks(set(args.years or []))
    chars = sum(len(t["text"]) for _, t, _ in todo)
    print(f"{len(todo)} talks to ingest, {chars/1e6:.1f} M chars")
    if not todo:
        return
    cl = client()
    if not args.batch:
        total = 0.0
        for y, t, p in todo:
            data, cost = call(cl, talk_prompt(y, t), TALK_SCHEMA)
            finish_talk(y, t, p, data, cost)
            total += cost
            print(f"  {y} {t['name']}  ${cost:.4f}", flush=True)
        print(f"total ${total:.3f}")
        log("ingest", f"{len(todo)} talks (sync), ${total:.3f}")
        return
    from google.genai import types
    reqs = [types.InlinedRequest(contents=talk_prompt(y, t), metadata={"k": str(i)}, config=config(TALK_SCHEMA))
            for i, (y, t, p) in enumerate(todo)]
    job = cl.batches.create(model=MODEL, src=reqs, config=types.CreateBatchJobConfig(display_name="reversim-wiki"))
    print("batch job:", job.name, flush=True)
    while True:
        job = cl.batches.get(name=job.name)
        st = str(getattr(job.state, "name", job.state))
        print(time.strftime("%H:%M:%S"), st, flush=True)
        if st.endswith(("SUCCEEDED", "FAILED", "CANCELLED", "EXPIRED")):
            break
        time.sleep(60)
    total, failed = 0.0, []
    for i, r in enumerate(job.dest.inlined_responses or []):
        k = int((r.metadata or {}).get("k", i))
        y, t, p = todo[k]
        try:
            finish_talk(y, t, p, json.loads(r.response.text), usage_cost(r.response, batch=True))
            total += usage_cost(r.response, batch=True)
        except Exception as e:  # noqa: BLE001
            failed.append(t["name"])
            print("  failed:", y, t["name"], str(e)[:120])
    print(f"batch total ${total:.3f}, {len(failed)} failed (run ingest again without --batch to retry)")
    log("ingest", f"{len(todo) - len(failed)} talks (batch), ${total:.3f}")


# ---------------------------------------------------------------- loading


def load_talks():
    talks = []
    for p in sorted((DATA / "talks").glob("*/*.json")):
        talks.append(load_json(p))
    return talks


def yt(t, sec=None):
    return t["youtube"] + ("&t=%ds" % sec if sec else "")


def hms(sec):
    h, r = divmod(int(sec), 3600)
    m, s = divmod(r, 60)
    return "%d:%02d:%02d" % (h, m, s) if h else "%d:%02d" % (m, s)


def speakers_of(t):
    s = t.get("speaker") or ""
    if not s or s.lower().startswith("multiple"):
        return []
    parts = re.split(r"\s*(?:,|&|\band\b|/)\s*", s)
    # Skip parts that are not a full name, for example "Shai (Tutango)".
    return [x.strip() for x in parts if len(x.strip().split()) >= 2 and not re.search(r"[()\d]", x)]


# ---------------------------------------------------------------- topics

TAXO_SCHEMA = {"type": "OBJECT", "properties": {"topics": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
    "slug": {"type": "STRING"}, "name": {"type": "STRING"}, "description": {"type": "STRING"}},
    "required": ["slug", "name", "description"]}}}, "required": ["topics"]}

TAXO_PROMPT = """You design the topic list of a wiki of {n} talks from Reversim Summit (2013-2025), an Israeli
software engineering conference. Below are the free-form tags that were given to the talks, with the number of
talks per tag.

Make a list of 50 to 80 canonical topics that together cover the tags. Rules:
- A topic is a stable subject a developer would browse, for example "Microservices", "Engineering management",
  "Hiring and interviews", "Kubernetes", "Machine learning", "Frontend frameworks", "Databases", "Security".
- Each topic should cover at least 5 talks. Merge small, related subjects. Do not make a topic per technology,
  except for technologies with many talks.
- slug: lowercase, words joined by "-". name: short title case. description: one sentence.

TAGS (count, tag):
{tags}
"""

MAP_SCHEMA = {"type": "OBJECT", "properties": {"map": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
    "tag": {"type": "STRING"}, "topics": {"type": "ARRAY", "items": {"type": "STRING"}}},
    "required": ["tag", "topics"]}}}, "required": ["map"]}

MAP_PROMPT = """Map each tag to 0, 1 or 2 topics from the topic list. Use only the slugs from the list.
Use 0 topics only if no topic fits. Return every tag exactly once.

TOPICS (slug: description):
{topics}

TAGS:
{tags}
"""


def topics(args):
    talks = load_talks()
    cnt = Counter(tag for t in talks for tag in t["tags"])
    cl = client()
    path = DATA / "topics.json"
    st = load_json(path, {})
    cost = 0.0
    if not st.get("topics"):
        lines = "\n".join("%d %s" % (c, tag) for tag, c in cnt.most_common() if c >= 2)
        res, c = call(cl, TAXO_PROMPT.format(n=len(talks), tags=lines), TAXO_SCHEMA, 16384)
        cost += c
        seen = set()
        st["topics"] = []
        for tp in res["topics"]:
            tp["slug"] = slug(tp["slug"])
            if tp["slug"] not in seen:
                seen.add(tp["slug"])
                st["topics"].append(tp)
        st["map"] = {}
        save_json(path, st)
        print(len(st["topics"]), "topics")
    slugs = {tp["slug"] for tp in st["topics"]}
    tlist = "\n".join("%s: %s" % (tp["slug"], tp["description"]) for tp in st["topics"])
    todo = [tag for tag in cnt if tag not in st["map"]]
    for i in range(0, len(todo), 300):
        chunk = todo[i:i + 300]
        res, c = call(cl, MAP_PROMPT.format(topics=tlist, tags="\n".join(chunk)), MAP_SCHEMA, 32768)
        cost += c
        for row in res["map"]:
            if row["tag"] in cnt:
                st["map"][row["tag"]] = [s for s in row["topics"] if s in slugs][:2]
        save_json(path, st)
        print(f"  mapped {min(i + 300, len(todo))}/{len(todo)} tags", flush=True)
    print(f"topics: ${cost:.3f}")
    log("topics", f"{len(st['topics'])} topics, {len(st['map'])} tags mapped, ${cost:.3f}")


def talk_topics(t, tmap):
    c = Counter(s for tag in t["tags"] for s in tmap.get(tag, []))
    return [s for s, _ in c.most_common(4)]


# ---------------------------------------------------------------- synth

TOPIC_SCHEMA = {"type": "OBJECT", "properties": {
    "overview": {"type": "STRING"},
    "evolution": {"type": "STRING"},
    "themes": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
        "name": {"type": "STRING"}, "description": {"type": "STRING"},
        "talks": {"type": "ARRAY", "items": {"type": "STRING"}}}, "required": ["name", "description", "talks"]}},
    "contrasts": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
        "description": {"type": "STRING"},
        "talks": {"type": "ARRAY", "items": {"type": "STRING"}}}, "required": ["description", "talks"]}},
    "start_here": {"type": "ARRAY", "items": {"type": "STRING"}},
    "related": {"type": "ARRAY", "items": {"type": "STRING"}},
}, "required": ["overview", "evolution", "themes", "contrasts", "start_here", "related"]}

TOPIC_PROMPT = """You write the page about one topic in a wiki of talks from Reversim Summit, an Israeli software
engineering conference (2013-2025). Below are the summaries of all talks on this topic. Each talk has an id.

Topic: {name} ({description})

Return JSON in English. Base every statement only on the talk summaries. Do not name people.
- overview: 1 to 2 paragraphs. What the Reversim community said about this topic, the main ideas and lessons.
- evolution: 1 paragraph. How the talks on this topic changed over the years (technologies, concerns, opinions).
  Mention years. If there are too few talks to see a change, say so in one sentence.
- themes: 3 to 6 sub-themes. Each has a name, a one or two sentence description, and the ids of its talks.
- contrasts: 0 to 3 places where talks disagree, or recommend different approaches. Each with the talk ids.
  Do not invent disagreement.
- start_here: the ids of 3 talks that are the best introduction to the topic.
- related: up to 5 slugs of related topics, from this list: {slugs}

TALKS:
{talks}
"""

YEAR_SCHEMA = {"type": "OBJECT", "properties": {
    "overview": {"type": "STRING"},
    "themes": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
        "name": {"type": "STRING"}, "description": {"type": "STRING"},
        "talks": {"type": "ARRAY", "items": {"type": "STRING"}}}, "required": ["name", "description", "talks"]}},
}, "required": ["overview", "themes"]}

YEAR_PROMPT = """You write the page about one year of Reversim Summit, an Israeli software engineering conference,
in a wiki of its talks. Below are the summaries of the year's talks. Each talk has an id.

Return JSON in English. Base every statement only on the summaries. Do not name people.
- overview: 1 paragraph. What the year's program focused on, and what stands out compared to a typical
  software conference of that time.
- themes: 4 to 7 themes of the year. Each has a name, a one or two sentence description, and the ids of its talks.

YEAR: {year}
TALKS:
{talks}
"""


def brief(t):
    kp = " ".join(p["point"] for p in t["key_points"][:5])
    return "id: %s | year: %s | title: %s\nsummary: %s\nkey points: %s\n" % (
        t["id"], t["year"], t["title"], t["summary"], kp)


def synth(args):
    talks = load_talks()
    st = load_json(DATA / "topics.json")
    if not st:
        sys.exit("run the topics stage first")
    cl = client()
    cost = 0.0
    ids = {t["id"] for t in talks}

    def clean(res):
        for k in ("themes", "contrasts"):
            for th in res.get(k, []):
                th["talks"] = [i for i in th["talks"] if i in ids]
        res["start_here"] = [i for i in res.get("start_here", []) if i in ids]
        return res

    if args.only != "years":
        by = defaultdict(list)
        for t in talks:
            for s in talk_topics(t, st["map"]):
                by[s].append(t)
        slugs = ", ".join(tp["slug"] for tp in st["topics"])
        for tp in st["topics"]:
            p = DATA / "synth" / "topics" / (tp["slug"] + ".json")
            members = by.get(tp["slug"], [])
            if p.exists() or len(members) < 2:
                continue
            res, c = call(cl, TOPIC_PROMPT.format(name=tp["name"], description=tp["description"], slugs=slugs,
                                                  talks="\n".join(brief(t) for t in members)), TOPIC_SCHEMA, 16384)
            res = clean(res)
            res["related"] = [s for s in res["related"] if s != tp["slug"] and any(s == x["slug"] for x in st["topics"])]
            res["n_talks"] = len(members)
            save_json(p, res)
            cost += c
            print(f"  topic {tp['slug']} ({len(members)} talks) ${c:.4f}", flush=True)
    if args.only != "topics":
        by = defaultdict(list)
        for t in talks:
            by[t["year"]].append(t)
        for y, members in sorted(by.items()):
            p = DATA / "synth" / "years" / ("%d.json" % y)
            if p.exists():
                continue
            res, c = call(cl, YEAR_PROMPT.format(year=y, talks="\n".join(brief(t) for t in members)), YEAR_SCHEMA, 8192)
            save_json(p, clean(res))
            cost += c
            print(f"  year {y} ${c:.4f}", flush=True)
    print(f"synth: ${cost:.3f}")
    log("synth", f"topic and year pages, ${cost:.3f}")


# ---------------------------------------------------------------- render

NOTE = "> Written by an LLM from machine transcripts. It can contain errors. Check the transcript before you quote it."


def talk_url(t):
    return "/wiki/talks/%s.md" % t["id"]


def tr_url(t):
    return "/transcripts/%s.md" % t["id"]


def link(t, with_year=True):
    spk = ", ".join(t["speaker"].split(", ")) if t.get("speaker") else ""
    return "[%s](%s)%s%s" % (t["title"], talk_url(t), (" — " + spk) if spk else "",
                              (" (%d)" % t["year"]) if with_year else "")


def render(args):
    talks = load_talks()
    if not talks:
        sys.exit("no talk data; run ingest first")
    by_id = {t["id"]: t for t in talks}
    st = load_json(DATA / "topics.json", {"topics": [], "map": {}})
    topics_by_slug = {tp["slug"]: tp for tp in st["topics"]}
    for t in talks:
        t["topics"] = talk_topics(t, st["map"])
    by_topic, by_year, by_speaker, by_tech = defaultdict(list), defaultdict(list), defaultdict(list), defaultdict(list)
    tech_name = {}
    for t in talks:
        by_year[t["year"]].append(t)
        for s in t["topics"]:
            by_topic[s].append(t)
        for s in speakers_of(t):
            by_speaker[slug(s)].append((s, t))
        for x in t["technologies"]:
            k = x.strip().lower()
            if k:
                by_tech[k].append(t)
                tech_name.setdefault(k, x.strip())

    # Remove old pages, keep data/.
    for p in WIKI.rglob("*.md"):
        if DATA not in p.parents:
            p.unlink()
    out = {}

    def w(rel, lines):
        out[rel] = "\n".join(lines).rstrip() + "\n"

    def tlink(s):
        tp = topics_by_slug.get(s)
        return "[%s](/wiki/topics/%s.md)" % (tp["name"], s) if tp else s

    def spk_links(t):
        names = speakers_of(t)
        if not names:
            return t.get("speaker") or ""
        return ", ".join("[%s](/wiki/speakers/%s.md)" % (n, slug(n)) for n in names)

    # Talk pages
    for t in talks:
        L = ["# %s" % t["title"], "",
             "- Speaker: %s" % spk_links(t),
             "- Event: [Reversim Summit %d](/wiki/years/%d.md)" % (t["year"], t["year"]),
             "- Video: %s" % t["youtube"],
             "- Transcript: [%s](%s)" % (tr_url(t), tr_url(t)),
             "- Language: %s · Type: %s · Level: %s" % (
                 {"he": "Hebrew", "en": "English", "mixed": "Hebrew and English", "none": "no speech"}.get(t["language"], t["language"]),
                 t["talk_type"], t["audience_level"])]
        if t["topics"]:
            L.append("- Topics: " + ", ".join(tlink(s) for s in t["topics"]))
        L += ["", NOTE, "", "## Summary", "", t["summary"], ""]
        if t["key_points"]:
            L += ["## Key points", ""]
            L += ["- [%s](%s) %s" % (hms(p["sec"]), yt(t, p["sec"]), p["point"]) for p in t["key_points"]]
            L.append("")
        if t["takeaways"]:
            L += ["## Takeaways", ""] + ["- " + x for x in t["takeaways"]] + [""]
        if t["questions"]:
            L += ["## Questions this talk answers", ""] + ["- " + x for x in t["questions"]] + [""]
        if t["technologies"]:
            L += ["## Technologies", "", ", ".join(t["technologies"]), ""]
        if t["tags"]:
            L += ["## Tags", "", ", ".join(t["tags"]), ""]
        w("talks/%s.md" % t["id"], L)

    # Year pages
    for y, members in sorted(by_year.items()):
        syn = load_json(DATA / "synth" / "years" / ("%d.json" % y), {})
        L = ["# Reversim Summit %d" % y, "",
             "%d talks. [Transcripts](/transcripts/%d/index.md) · [Year page](/%d.md)" % (len(members), y, y), ""]
        if syn:
            L += [NOTE, "", "## Overview", "", syn["overview"], "", "## Themes", ""]
            for th in syn["themes"]:
                L += ["### %s" % th["name"], "", th["description"], ""]
                L += ["- " + link(by_id[i], False) for i in th["talks"]] + [""]
        tc = Counter(s for t in members for s in t["topics"])
        if tc:
            L += ["## Topics this year", "", ", ".join("%s (%d)" % (tlink(s), n) for s, n in tc.most_common()), ""]
        L += ["## All talks", ""] + ["- " + link(t, False) for t in members]
        w("years/%d.md" % y, L)

    # Topic pages
    for tp in st["topics"]:
        members = sorted(by_topic.get(tp["slug"], []), key=lambda t: (-t["year"], t["id"]))
        if not members:
            continue
        syn = load_json(DATA / "synth" / "topics" / (tp["slug"] + ".json"), {})
        L = ["# %s" % tp["name"], "", tp["description"], "",
             "%d talks, %d–%d." % (len(members), min(t["year"] for t in members), max(t["year"] for t in members)), ""]
        if syn:
            L += [NOTE, "", "## Overview", "", syn["overview"], ""]
            if syn.get("start_here"):
                L += ["## Start here", ""] + ["- " + link(by_id[i]) for i in syn["start_here"]] + [""]
            L += ["## How it changed over the years", "", syn["evolution"], "", "## Themes", ""]
            for th in syn["themes"]:
                L += ["### %s" % th["name"], "", th["description"], ""]
                L += ["- " + link(by_id[i]) for i in th["talks"]] + [""]
            if syn.get("contrasts"):
                L += ["## Different views", ""]
                for c in syn["contrasts"]:
                    L.append("- %s %s" % (c["description"], " ".join(
                        "[%d: %s](%s)" % (by_id[i]["year"], by_id[i]["title"], talk_url(by_id[i])) for i in c["talks"])))
                L.append("")
            if syn.get("related"):
                L += ["## Related topics", "", ", ".join(tlink(s) for s in syn["related"]), ""]
        L += ["## All talks", ""]
        for y in sorted({t["year"] for t in members}, reverse=True):
            L += ["### %d" % y, ""] + ["- " + link(t, False) for t in members if t["year"] == y] + [""]
        w("topics/%s.md" % tp["slug"], L)

    # Speaker pages
    spk_index = []
    for k, rows in sorted(by_speaker.items()):
        name = rows[0][0]
        ts = sorted({t["id"]: t for _, t in rows}.values(), key=lambda t: (-t["year"], t["id"]))
        tc = Counter(s for t in ts for s in t["topics"])
        L = ["# %s" % name, "", "%d talk%s at Reversim Summit." % (len(ts), "" if len(ts) == 1 else "s"), ""]
        if tc:
            L += ["Topics: " + ", ".join(tlink(s) for s, _ in tc.most_common(6)), ""]
        L += ["## Talks", ""] + ["- [%s](%s) (%d)" % (t["title"], talk_url(t), t["year"]) for t in ts]
        w("speakers/%s.md" % k, L)
        spk_index.append((name, k, len(ts), min(t["year"] for t in ts), max(t["year"] for t in ts)))
    spk_index.sort(key=lambda r: (-r[2], r[0]))
    L = ["# Speakers", "", "%d speakers. Sorted by the number of talks." % len(spk_index), ""]
    L += ["- [%s](/wiki/speakers/%s.md): %d talk%s, %s" % (n, k, c, "" if c == 1 else "s",
                                                          str(a) if a == b else "%d–%d" % (a, b))
          for n, k, c, a, b in spk_index]
    w("speakers/index.md", L)

    # Technologies
    techs = sorted(((k, v) for k, v in by_tech.items() if len({t["id"] for t in v}) >= 2),
                   key=lambda kv: (-len(kv[1]), kv[0]))
    L = ["# Technologies", "",
         "Technologies that at least 2 talks discuss, with the talks. Most talks first.",
         "Each talk page lists all of its technologies.", ""]
    for k, v in techs:
        v = sorted({t["id"]: t for t in v}.values(), key=lambda t: (t["year"], t["id"]))
        L.append("- **%s** (%d): %s" % (tech_name[k], len(v), ", ".join(
            "[%d %s](%s)" % (t["year"], t["title"], talk_url(t)) for t in v)))
    w("technologies.md", L)

    # Log
    rows = [json.loads(x) for x in (DATA / "log.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()] \
        if (DATA / "log.jsonl").exists() else []
    L = ["# Wiki log", "", "Append-only record of what changed in the wiki. Newest last.", ""]
    L += ["## [%s] %s | %s" % (r["date"], r["kind"], r["what"]) for r in rows]
    w("log.md", L)

    # Index
    years = sorted(by_year)
    L = ["# Reversim Summit talk wiki", "",
         "A wiki of the %d talks of Reversim Summit %d–%d, an Israeli software engineering conference." % (
             len(talks), years[0], years[-1]),
         "An LLM wrote it from the machine transcripts of the talk videos, in the \"LLM wiki\" pattern:",
         "the transcripts are the raw sources, and these pages summarize and connect them.", "",
         "How to use it:",
         "1. Find a topic, a year, a speaker or a technology below.",
         "2. Read the topic page. It has an overview, themes, different views, and links to talk pages.",
         "3. Read the talk page. It has a summary and key points with links to the video at that time.",
         "4. Before you quote a talk, read its transcript (linked from the talk page).", "",
         "Also: [Speakers](/wiki/speakers/index.md) · [Technologies](/wiki/technologies.md) · "
         "[All talk data as JSON Lines](/wiki/talks.jsonl) · [Log](/wiki/log.md) · "
         "[Transcripts](/transcripts/index.md)", ""]
    if st["topics"]:
        L += ["## Topics", ""]
        for tp in sorted(st["topics"], key=lambda tp: -len(by_topic.get(tp["slug"], []))):
            n = len(by_topic.get(tp["slug"], []))
            if n:
                L.append("- [%s](/wiki/topics/%s.md): %s (%d talks)" % (tp["name"], tp["slug"], tp["description"], n))
        L.append("")
    L += ["## Years", ""]
    for y in reversed(years):
        syn = load_json(DATA / "synth" / "years" / ("%d.json" % y), {})
        names = ", ".join(th["name"] for th in syn.get("themes", [])[:4])
        L.append("- [%d](/wiki/years/%d.md): %d talks%s" % (y, y, len(by_year[y]), (". " + names) if names else ""))
    w("index.md", L)

    for rel, text in out.items():
        p = WIKI / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    # One JSON Lines file with all talk records, for analytics.
    keep = ["id", "year", "title", "speaker", "youtube", "language", "talk_type", "audience_level", "topics",
            "tags", "technologies", "summary", "key_points", "takeaways", "questions"]
    with (WIKI / "talks.jsonl").open("w", encoding="utf-8") as f:
        for t in talks:
            rec = {k: t.get(k) for k in keep}
            rec["wiki"] = talk_url(t)
            rec["transcript"] = tr_url(t)
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"rendered {len(out)} pages, {len(talks)} talks, {len(by_topic)} topics, {len(spk_index)} speakers")


# ---------------------------------------------------------------- main


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["ingest", "topics", "synth", "render"])
    ap.add_argument("--years", type=int, nargs="*")
    ap.add_argument("--batch", action="store_true")
    ap.add_argument("--only", choices=["years", "topics"])
    args = ap.parse_args()
    globals()[args.stage](args)


if __name__ == "__main__":
    main()
