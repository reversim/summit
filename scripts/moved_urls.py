#!/usr/bin/env python3
"""Keep old page URLs alive when a transcript or wiki page is renamed or removed.

scripts/moved_urls.json maps each old path to its current path. gen_llms.py writes a redirect page for each entry.
  python3 scripts/moved_urls.py --update   # add the renamed pages from the git history
  python3 scripts/moved_urls.py --check    # exit 1 if an old URL has no redirect (the deploy job runs this)
Both need the full git history. Python 3, stdlib only.
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOVED_FILE = ROOT / "scripts" / "moved_urls.json"
TALK_RE = re.compile(r"^(transcripts|wiki/talks)/(\d{4})/\d+-([\w-]{11})$")
# YouTube id F3xQVdhJu7I was replaced by oCs3ardG2-A. The old number must 404.
# Do not write a redirect, and do not let --update add one back.
RETIRED = {
    "transcripts/2026/42-F3xQVdhJu7I",
    "wiki/talks/2026/42-F3xQVdhJu7I",
}


def read_moved():
    return json.loads(MOVED_FILE.read_text(encoding="utf-8")) if MOVED_FILE.is_file() else {}


def exists(path):
    """path is a URL path without a slash at the start and without .md, for example wiki/speakers/ran-levi."""
    return (ROOT / ("_%s.md" % path)).is_file()


def old_paths():
    """Every page path that was in the git history and is not in the working tree now."""
    log = subprocess.run(
        ["git", "log", "--format=", "--name-only", "--no-renames", "--diff-filter=D", "-m", "--", "_transcripts", "_wiki"],
        cwd=ROOT, check=True, capture_output=True, text=True).stdout
    paths = {f[1:-3] for f in log.split("\n") if f.endswith(".md") and not f.startswith("_wiki/data/")}
    return sorted(p for p in paths if not exists(p))


def same_video(path):
    """The current page for the same video, or None."""
    m = TALK_RE.match(path)
    if not m:
        return None
    hits = list((ROOT / ("_%s" % m[1]) / m[2]).glob("*-%s.md" % m[3]))
    hits = [h for h in hits if TALK_RE.match(h.relative_to(ROOT).as_posix()[1:-3])]
    return hits[0].relative_to(ROOT).as_posix()[1:-3] if len(hits) == 1 else None


def duplicate_videos():
    """One video id must have one number inside transcripts, and one inside the wiki.
    The transcript and the wiki page for the same video are two pages, not a renumber.
    """
    bad = []
    for kind in ("transcripts", "wiki/talks"):
        root = ROOT / ("_%s" % kind)
        if not root.is_dir():
            continue
        seen = {}
        for f in sorted(root.glob("*/*.md")):
            path = f.relative_to(ROOT).as_posix()[1:-3]
            m = TALK_RE.match(path)
            if not m:
                continue
            prev = seen.get(m[3])
            if prev:
                bad.append("video %s is published at /%s/ and /%s/" % (m[3], prev, path))
            else:
                seen[m[3]] = path
    return bad


def problems(moved, old):
    out = ["no redirect for the old page /%s/" % p for p in old if p not in moved and p not in RETIRED]
    out += ["retired page /%s/ must not be a redirect" % p for p in RETIRED if p in moved]
    out += ["the redirect target of /%s/ does not exist: /%s/" % (k, v) for k, v in moved.items() if not exists(v)]
    out += ["/%s/ is a page and also a redirect" % k for k in moved if exists(k)]
    out += duplicate_videos()
    return out


def redirect_html(url):
    """GitHub Pages cannot send a 301. Search engines read an immediate refresh as a permanent redirect.
    The script keeps the query (?t=<seconds>) and the hash."""
    u = html.escape(url, quote=True)
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>This page moved</title>\n'
            '<link rel="canonical" href="%s">\n<script>location.replace(%s + location.search + location.hash)</script>\n'
            '<meta http-equiv="refresh" content="0; url=%s">\n</head>\n<body>\n<p>This page moved to <a href="%s">%s</a>.</p>\n'
            "</body>\n</html>\n") % (u, json.dumps(url).replace("<", "\\u003c"), u, u, u)


def redirect_md(url):
    return "# This page moved\n\nThe new address is %s\n" % url


def main():
    if sys.argv[1:] not in (["--update"], ["--check"]):
        sys.exit(__doc__)
    moved, old = read_moved(), old_paths()
    if sys.argv[1] == "--update":
        # A target that moved again: follow it, so that no redirect points to another redirect.
        for p in old:
            if p in RETIRED:
                continue
            new = same_video(p)
            if new and p not in moved:
                moved[p] = new
        for k, v in moved.items():
            if not exists(v):
                moved[k] = moved.get(v) or same_video(v) or v
        moved = {k: v for k, v in moved.items() if k not in RETIRED and not exists(k)}
        MOVED_FILE.write_text(json.dumps(dict(sorted(moved.items())), indent=2) + "\n", encoding="utf-8")
    bad = problems(moved, old)
    if bad:
        sys.exit("\n".join("error: " + b for b in bad) + "\nAdd the missing entries to scripts/moved_urls.json.")
    print("%d redirects, %d old pages: OK" % (len(moved), len(old)))


if __name__ == "__main__":
    main()
