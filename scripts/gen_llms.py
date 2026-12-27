#!/usr/bin/env python3
"""Generate llms.txt, llms-full.txt and Markdown twins of the pages.

Reads _pages/*.md (the single source of truth) and writes the files into the
built site directory. Run it after `jekyll build`. Python 3, stdlib only.

Usage: python3 scripts/gen_llms.py [--src _pages] [--out _site] [--base-url URL]
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from moved_urls import exists, read_moved, redirect_html, redirect_md  # noqa: E402

DEFAULT_BASE_URL = "https://summit.reversim.com"
ROOT = Path(__file__).resolve().parent.parent

SUMMARY = (
    "Reversim Summit is Israel's premier community-driven software conference, "
    "held annually since 2013 by a volunteer team. "
    "This archive links to past summits: video playlists, photos, and historical websites."
)

IFRAME_RE = re.compile(r"<iframe\b[^>]*?\bsrc=\"[^\"]*?/embed/videoseries\?list=([\w-]+)[^\"]*\"[^>]*>\s*</iframe>", re.I | re.S)
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
BR_RE = re.compile(r"<br\s*/?>", re.I)
FENCE_RE = re.compile(r"^\s*(```|~~~)")
HEADING_RE = re.compile(r"^(#{1,5})(?=\s)")


def default_base_url():
    try:
        text = (ROOT / "_config.yml").read_text(encoding="utf-8")
        m = re.search(r"^url\s*:\s*[\"']?(https?://[^\s\"'#]+)", text, re.M)
        if m:
            return m.group(1).rstrip("/")
    except OSError:
        pass
    return DEFAULT_BASE_URL


def parse_page(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n?", text, re.S)
    if not m:
        raise ValueError(f"{path}: no front matter")
    meta = {}
    for line in m.group(1).splitlines():
        km = re.match(r"^(title|permalink)\s*:\s*(.*?)\s*$", line)
        if km:
            meta[km.group(1)] = km.group(2).strip("\"'")
    if "title" not in meta or "permalink" not in meta:
        raise ValueError(f"{path}: front matter needs title and permalink")
    return meta["title"], meta["permalink"], text[m.end():]


def twin_path(permalink):
    """llmstxt.org rule: URL + .md; URLs without a file name get index.html.md."""
    p = permalink if permalink.startswith("/") else "/" + permalink
    if p.endswith("/"):
        return p.lstrip("/") + "index.html.md"
    return p.lstrip("/") + ".md"


H1_RE = re.compile(r"^# ", re.M)
LEADING_H1_RE = re.compile(r"\s*# (.+)\n")


def demote_headings(body):
    out, in_fence = [], False
    for line in body.split("\n"):
        if FENCE_RE.match(line):
            in_fence = not in_fence
        elif not in_fence:
            line = HEADING_RE.sub(lambda m: m.group(1) + "#", line, count=1)
        out.append(line)
    return "\n".join(out)


IMAGE_TEXT_DIR = ROOT / "_image_text"
IMAGE_LINE_RE = re.compile(r"^.*!\[[^\]]*\]\(/assets/images/([^)/]+)\.\w+\).*$", re.M)


def insert_image_text(body):
    """After each line with a site image, insert _image_text/<image-stem>.md if it exists."""
    def repl(m):
        f = IMAGE_TEXT_DIR / (m.group(1) + ".md")
        if not f.is_file():
            return m.group(0)
        return "%s\n\n%s\n" % (m.group(0), f.read_text(encoding="utf-8").strip())
    return IMAGE_LINE_RE.sub(repl, body)


TRANSCRIPTS_DIR = ROOT / "_transcripts"
WIKI_DIR = ROOT / "_wiki"
SKILL_PATH = "skills/transcriptions/SKILL.md"
SKILLS_INDEX_PATH = ".well-known/agent-skills/index.json"
MCP_URL = "https://summit-mcp.reversim.com/mcp"
AUTH_SRC = ROOT / "_agent" / "auth.md"
ARD_SRC = ROOT / "_agent" / "ard.json"
OPENAPI_SRC = ROOT / "_agent" / "openapi.json"
# The specVersion of the AI Catalog Standard (ai-catalog.io). ARD has its own version, in ard.json.
AI_CATALOG_VERSION = "0.9"

WHEN_TO_USE = """## When to use this site

Use this site when the user asks about:

- A Reversim Summit talk, speaker, agenda, sponsor, or team, from 2013 onward.
- What practitioners in the Israeli software industry said about a subject, with a video link as the source.
- How a technology or an engineering topic changed over the years at a conference.
- A quote or a moment in a talk video. The transcripts have timestamps.

Do not use it for podcast episodes, for news, or as the official docs of a technology.

How to call it: use the MCP server, or send HTTP GET requests. No login and no API key.

1. For a question about content, read {base}/wiki/index.md, then the topic and talk pages that match.
2. For counts and lists, download {base}/wiki/talks.jsonl and compute.
3. For exact words, read the transcript of the talk. Most talks are in Hebrew.
4. Cite the talk title, the speaker, the year, and the video link at the correct time."""


def skills_index(skill_text):
    """Agent Skills discovery index (https://github.com/cloudflare/agent-skills-discovery-rfc, v0.2.0)."""
    front = re.match(r"\A---\n(.*?)\n---\n", skill_text, re.S).group(1)
    field = lambda k: re.search(r"^%s:\s*(.+)$" % k, front, re.M).group(1).strip()  # noqa: E731
    return json.dumps({
        "$schema": "https://schemas.agentskills.io/discovery/0.2.0/schema.json",
        "skills": [{
            "name": field("name"),
            "type": "skill-md",
            "description": field("description"),
            "url": "/" + SKILL_PATH,
            "digest": "sha256:" + hashlib.sha256(skill_text.encode("utf-8")).hexdigest(),
        }],
    }, ensure_ascii=False, indent=2) + "\n"


SCHEMA_FEED_PATH = "feeds/talks.schema.jsonl"
SCHEMA_MAP_PATH = "schemamap.xml"
LANGUAGES = {"he": "he", "en": "en", "mixed": ["he", "en"]}


def schema_feed(talks_jsonl, base):
    """One schema.org VideoObject per talk, as JSON Lines."""
    out = []
    for line in talks_jsonl.splitlines():
        t = json.loads(line)
        page = base + re.sub(r"\.md$", "/", t["wiki"])
        video = {
            "@context": "https://schema.org",
            "@type": "VideoObject",
            "@id": page,
            "url": page,
            "name": t["title"],
            "description": t["summary"],
            "sameAs": t["youtube"],
            "keywords": t["tags"],
            "recordedAt": {"@type": "Event", "name": "Reversim Summit %d" % t["year"], "url": "%s/%d" % (base, t["year"])},
        }
        if t["speaker"]:
            video["creditText"] = t["speaker"]  # Can hold more than one name, so not a Person.
        if t["language"] in LANGUAGES:
            video["inLanguage"] = LANGUAGES[t["language"]]
        out.append(json.dumps(video, ensure_ascii=False))
    return "\n".join(out) + "\n"


def schema_map(base):
    """Schema Map (https://github.com/nlweb-ai/website/blob/main/SCHEMA_SPEC.md). robots.txt points to it."""
    return """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:sf="http://schema.org/schemas/schemafeed/0.1">
  <url>
    <loc>%s/%s</loc>
    <sf:contentType>structuredData/schema.org</sf:contentType>
  </url>
</urlset>
""" % (base, SCHEMA_FEED_PATH)


def change_dates():
    """{file: date of its last commit} from the git history. Empty if there is no git or only a shallow clone."""
    git = ["git", "-c", "safe.directory=*", "-c", "core.quotePath=off", "-C", str(ROOT)]
    try:
        shallow = subprocess.run(git + ["rev-parse", "--is-shallow-repository"], capture_output=True, text=True, check=True)
        if shallow.stdout.strip() == "true":
            return {}
        log = subprocess.run(git + ["log", "--format=@%cs", "--name-only", "--no-renames"],
                             capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return {}
    dates, day = {}, ""
    for line in log.splitlines():
        if line.startswith("@"):
            day = line[1:]
        elif line:
            dates.setdefault(line, day)
    return dates


def add_lastmod(sitemap, base, page_files):
    """Add <lastmod> to each sitemap URL with a known source. page_files: {url path: source file}."""
    dates = change_dates()
    # The HTML of the generated pages also changes when their generator changes.
    generator = dates.get("scripts/gen_transcript_pages.py", "")

    def source(path):
        if path in page_files:
            return page_files[path]
        path = path.strip("/")
        for folder in ("transcripts", "wiki"):
            if path == folder or path.startswith(folder + "/"):
                name = "_" + path
                return name + ".md" if (ROOT / (name + ".md")).is_file() else name + "/index.md"
        return None

    def add(m):
        path = m.group(1)[len(base):]
        src = source(path)
        day = dates.get(src, "")
        if src and not src.startswith("_pages/"):
            day = max(day, generator)
        return "<loc>%s</loc>\n<lastmod>%s</lastmod>" % (m.group(1), day) if day else m.group(0)

    return re.sub(r"<loc>([^<]+)</loc>(?!\s*<lastmod>)", add, sitemap)


def n_talks(talks):
    return "1 talk" if len(talks) == 1 else "%d talks" % len(talks)


def read_transcripts():
    """Return {year: [talk, ...]} from _transcripts/<year>/*.md (machine transcripts of the talk videos)."""
    years = {}
    if not TRANSCRIPTS_DIR.is_dir():
        return years
    for ydir in sorted(TRANSCRIPTS_DIR.iterdir()):
        if not (ydir.is_dir() and re.fullmatch(r"\d{4}", ydir.name)):
            continue
        talks = []
        for f in sorted(ydir.glob("*.md")):
            text = f.read_text(encoding="utf-8")
            title = re.search(r"^# (.+)$", text, re.M)
            speaker = re.search(r"^- Speaker: (.*)$", text, re.M)
            youtube = re.search(r"^- YouTube: (\S+)$", text, re.M)
            talks.append({
                "file": f, "name": f.name, "text": text,
                "title": title.group(1).strip() if title else f.stem,
                "speaker": speaker.group(1).strip() if speaker else "",
                "youtube": youtube.group(1) if youtube else "",
            })
        if talks:
            years[int(ydir.name)] = talks
    return years


STYLE_RE = re.compile(r"<style\b.*?</style>", re.S | re.I)
INCLUDE_RE = re.compile(r"\{%\s*include\s+([\w./-]+)\s*%\}")


def include_md(m):
    """Markdown for a Jekyll include: its data table, or the text of its tiles."""
    path = ROOT / "_includes" / m.group(1)
    if not path.is_file():
        return ""
    html = path.read_text(encoding="utf-8")
    cell = lambda c: re.sub(r"<[^>]+>", "", c).strip()  # noqa: E731
    rows = [[cell(c) for c in re.findall(r"<t[hd]>(.*?)</t[hd]>", r)] for r in re.findall(r"<tr>(.*?)</tr>", html)]
    if rows:
        out = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * len(rows[0])]
        out += ["| " + " | ".join(r) + " |" for r in rows[1:]]
        return "\n" + "\n".join(out) + "\n"
    tiles = re.findall(r'viz-num">(.*?)</div><div class="viz-lbl">(.*?)</div>', html)
    return " · ".join("%s %s" % t for t in tiles)


def transform(title, permalink, body, base, is_home):
    body = STYLE_RE.sub("", body)
    body = INCLUDE_RE.sub(include_md, body)
    body = COMMENT_RE.sub("", body)
    body = BR_RE.sub("", body)
    body = re.sub(r'<p lang="he"[^>]*>(.*?)</p>', r"\1", body)
    body = IFRAME_RE.sub(
        lambda m: "\n\n[Videos (YouTube playlist)](https://www.youtube.com/playlist?list=%s)\n\n" % m.group(1),
        body,
    )
    # The Markdown copy starts with the page title as its first-level heading, so the page cannot have a second one.
    first = LEADING_H1_RE.match(body)
    if first:
        body = ("" if title.endswith(first.group(1).strip()) else "## %s\n" % first.group(1)) + body[first.end():]
    if H1_RE.search(body):
        body = demote_headings(body)
    body = insert_image_text(body)
    body = re.sub(r"\]\(/transcripts/(\d{4})/\)", r"](/transcripts/\1/index.md)", body)
    # Wiki links for people (HTML) become the Markdown pages for agents.
    body = re.sub(r"\]\(/wiki/((?:speakers/)?)\)", r"](/wiki/\1index.md)", body)
    body = re.sub(r"\]\(/wiki/([\w/-]+?)/\)", r"](/wiki/\1.md)", body)
    if is_home:
        title = "Reversim Summit"  # the HTML title is longer, for search engines
        body = re.sub(r"\]\((/\d{4})/?\)", lambda m: "](%s%s.md)" % (base, m.group(1)), body)
    body = re.sub(r"\]\(/(?!/)", "](%s/" % base, body)
    body = "\n".join(l.rstrip() for l in body.split("\n"))
    body = re.sub(r"\n{3,}", "\n\n", body).strip("\n")
    canonical = base + (permalink if permalink.startswith("/") else "/" + permalink)
    return "# %s\n\nSource: %s\n\n%s\n" % (title, canonical, body)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--src", default="_pages")
    ap.add_argument("--out", default="_site")
    ap.add_argument("--base-url", default=None)
    args = ap.parse_args()
    base = (args.base_url or default_base_url()).rstrip("/")

    src, out = Path(args.src), Path(args.out)
    if not out.is_dir():
        sys.exit(f"error: output directory '{out}' does not exist. Run `jekyll build` first.")
    files = sorted(src.glob("*.md")) if src.is_dir() else []
    if not files:
        sys.exit(f"error: no pages found in '{src}'.")

    pages = []
    for f in files:
        try:
            title, permalink, body = parse_page(f)
        except ValueError as e:
            sys.exit(f"error: {e}")
        pages.append({"title": title, "permalink": permalink, "body": body, "file": "_pages/" + f.name})

    written = []

    def write(rel, content):
        dest = out / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf-8")
        written.append(str(dest))

    skill = (ROOT / SKILL_PATH).read_text(encoding="utf-8")
    write(SKILL_PATH, skill)
    write(SKILLS_INDEX_PATH, skills_index(skill))
    write("auth.md", AUTH_SRC.read_text(encoding="utf-8"))
    write("openapi.json", OPENAPI_SRC.read_text(encoding="utf-8"))
    catalog = json.loads(ARD_SRC.read_text(encoding="utf-8"))
    write(".well-known/ard.json", json.dumps(catalog, ensure_ascii=False, indent=2) + "\n")
    catalog["specVersion"] = AI_CATALOG_VERSION
    write(".well-known/ai-catalog.json", json.dumps(catalog, ensure_ascii=False, indent=2) + "\n")

    transcripts = read_transcripts()
    for year, talks in transcripts.items():
        idx = ["# Reversim Summit %d: talk transcripts" % year, "",
               "Machine transcripts of the talk videos (Gemini Flash-Lite). They can contain errors.",
               "Most talks are in Hebrew. English terms are in Latin script.", ""]
        for t in talks:
            write("transcripts/%d/%s" % (year, t["name"]), t["text"])
            extra = " by %s" % t["speaker"] if t["speaker"] else ""
            yt = " ([video](%s))" % t["youtube"] if t["youtube"] else ""
            idx.append("- [%s](%s/transcripts/%d/%s)%s%s" % (t["title"], base, year, t["name"], extra, yt))
        write("transcripts/%d/index.md" % year, "\n".join(idx) + "\n")
    if transcripts:
        idx = ["# Reversim Summit: talk transcripts", "",
               "Machine transcripts of the talk videos, one Markdown file per talk. They can contain errors.", ""]
        for year in sorted(transcripts, reverse=True):
            idx.append("- [%d](%s/transcripts/%d/index.md): %s" % (year, base, year, n_talks(transcripts[year])))
        write("transcripts/index.md", "\n".join(idx) + "\n")

    # The talk wiki (made by scripts/build_wiki.py). Publish the pages and talks.jsonl, not data/.
    wiki = []
    if (WIKI_DIR / "index.md").is_file():
        for f in sorted(WIKI_DIR.rglob("*")):
            rel = f.relative_to(WIKI_DIR)
            if f.is_file() and rel.parts[0] != "data" and f.suffix in (".md", ".jsonl"):
                write("wiki/%s" % rel.as_posix(), f.read_text(encoding="utf-8"))
                wiki.append(rel.as_posix())

    # Redirect pages for old URLs. They are written after the Jekyll build, so they are not in the sitemap.
    for old, new in read_moved().items():
        if exists(old) or not exists(new):
            sys.exit(f"error: bad entry in scripts/moved_urls.json: {old} -> {new}")
        write(f"{old}/index.html", redirect_html(f"{base}/{new}/"))
        write(f"{old}.md", redirect_md(f"{base}/{new}.md"))

    talks_file = WIKI_DIR / "talks.jsonl"
    if talks_file.is_file():
        write(SCHEMA_FEED_PATH, schema_feed(talks_file.read_text(encoding="utf-8"), base))
        write(SCHEMA_MAP_PATH, schema_map(base))
        # jekyll-sitemap makes robots.txt. Add the Schema Map to it.
        robots = out / "robots.txt"
        rules = robots.read_text(encoding="utf-8") if robots.is_file() else ""
        if "schemamap:" not in rules:
            write("robots.txt", rules.rstrip("\n") + "\nschemamap: %s/%s\n" % (base, SCHEMA_MAP_PATH))

    sitemap = out / "sitemap.xml"
    if sitemap.is_file():
        page_files = {p["permalink"]: p["file"] for p in pages}
        write("sitemap.xml", add_lastmod(sitemap.read_text(encoding="utf-8"), base, page_files))

    home = media = explore = developers = contact = None
    years = []
    for p in pages:
        p["md"] = transform(p["title"], p["permalink"], p["body"], base, p["permalink"] == "/")
        p["twin"] = twin_path(p["permalink"])
        write(p["twin"], p["md"])
        if p["permalink"] == "/":
            home = p
        elif p["permalink"].strip("/") == "media":
            media = p
        elif p["permalink"].strip("/") == "explore":
            explore = p
        elif p["permalink"].strip("/") == "developers":
            developers = p
        elif p["permalink"].strip("/") == "contact":
            contact = p
        m = re.fullmatch(r"/(\d{4})/?", p["permalink"])
        if m:
            p["year"] = int(m.group(1))
            years.append(p)
    years.sort(key=lambda p: -p["year"])

    # Aliases for directory-style permalinks.
    if home:
        write("index.md", home["md"])
    if media:
        write("media.md", media["md"])
    if explore:
        write("explore.md", explore["md"])
    if developers:
        write("developers.md", developers["md"])
    if contact:
        write("contact.md", contact["md"])

    def url(p):
        return "%s/%s" % (base, p["twin"] if p["permalink"] != "/" else "index.html.md")

    lines = ["# Reversim Summit", "", "> " + SUMMARY, "",
             "Every page of this site has a Markdown version. "
             "Add `.md` to the page URL (for example %s/2025.md). "
             "The full text of all pages is in %s/llms-full.txt." % (base, base), "",
             "Agent skill: %s/%s explains how to find, read, and cite talks and transcripts." % (base, SKILL_PATH), "",
             "MCP server: %s searches the talks and transcripts (Streamable HTTP, no login)." % MCP_URL, ""]
    lines += [WHEN_TO_USE.format(base=base), ""]
    lines += ["## Pages", ""]
    if home:
        lines.append("- [Home](%s): About Reversim Summit and the list of all summits with links" % url(home))
    if media:
        lines.append("- [Media](%s): News, blog posts, and social media links" % url(media))
    if explore:
        lines.append("- [Explore](%s): Examples of what agents can do with the talks, from search to analytics, with data tables" % url(explore))
    if developers:
        lines.append("- [Developer docs](%s): Reversim Summit data API, MCP servers, WebMCP tools, and agent skill" % url(developers))
    if contact:
        lines.append("- [Contact](%s): Email, community group, and how to report an error" % url(contact))
    lines.append("- [OpenAPI file](%s/openapi.json): The data API: talks, transcripts, and topics" % base)
    lines.append("- [Authentication](%s/auth.md): No credentials are necessary" % base)
    lines += ["", "## Summits by year", ""]
    for p in years:
        lines.append("- [Reversim Summit %d](%s): Website, photos, YouTube playlist, team, sponsors, and agenda" % (p["year"], url(p)))

    def section(path, title, intro, links):
        """Add a section to llms.txt, and write the same links to <path>/llms.txt."""
        write("%s/llms.txt" % path, "\n".join(
            ["# Reversim Summit: %s" % title.lower(), "", "> " + intro, "", "## Links", ""] + links
            + ["", "## Other", "", "- [Full site index](%s/llms.txt): All pages of the site" % base]) + "\n")
        lines.extend(["", "## " + title, "", intro, "", "- [Index of this section only](%s/%s/llms.txt)" % (base, path)] + links)

    if transcripts:
        links = ["- [All transcripts](%s/transcripts/index.md): Machine transcripts of the talk videos, one Markdown file per talk" % base]
        for year in sorted(transcripts, reverse=True):
            links.append("- [Transcripts %d](%s/transcripts/%d/index.md): %s" % (year, base, year, n_talks(transcripts[year])))
        section("transcripts", "Talk transcripts",
                "Machine transcripts with timestamps. Most talks are in Hebrew. Use them for exact words and quotes. "
                "Each year index lists its talks.", links)
    if wiki:
        topics = re.findall(r"^- \[([^\]]+)\]\(/wiki/topics/([\w-]+)\.md\): (.*)$",
                            (WIKI_DIR / "index.md").read_text(encoding="utf-8"), re.M)
        links = ["- [Wiki index](%s/wiki/index.md): Topics, years, speakers, technologies" % base,
                  "- [Speakers](%s/wiki/speakers/index.md): Every speaker and their talks" % base,
                  "- [Technologies](%s/wiki/technologies.md): Technologies and the talks that discuss them" % base,
                  "- [Talk data](%s/wiki/talks.jsonl): One JSON record per talk (topics, tags, summary, key points), for analytics" % base]
        for name, s, desc in topics:
            links.append("- [%s](%s/wiki/topics/%s.md): %s" % (name, base, s, desc))
        section("wiki", "Talk wiki",
                "An LLM-written wiki over the transcripts: summaries, topics, speakers, technologies. "
                "Start here for questions about what was said at Reversim Summit.", links)
    lines += ["", "## Related: Reversim podcast", "",
              "The Hebrew podcast \"רברס עם פלטפורמה\" (since 2009) is a separate source by the same community. "
              "Use it for podcast episodes; use this site for conference talks.", "",
              "- [Podcast llms.txt](https://www.reversim.com/llms.txt): Index of the podcast site for agents",
              "- [Podcast MCP server](https://mcp.reversim.com/mcp): Search episodes and transcripts (Streamable HTTP, no login)",
              "- [Podcast episode list](https://www.reversim.com/episodes.json): Number, title, date, and URL of each episode"]
    header ="\n".join(lines) + "\n"
    write("llms.txt", header)

    ordered = [p for p in (home, media, explore, developers, contact) if p] + years
    full = header + "".join("\n---\n\n" + p["md"] for p in ordered)
    write("llms-full.txt", full)

    print("Wrote %d files:" % len(written))
    for w in written:
        print("  " + w)


if __name__ == "__main__":
    main()
