#!/usr/bin/env python3
"""Generate Jekyll HTML pages for the talk transcripts in _transcripts/.

Run it BEFORE `jekyll build`. It writes (not committed, see .gitignore):
  transcripts/index.html                 -> /transcripts/
  transcripts/<year>/index.html          -> /transcripts/<year>/
  transcripts/<year>/<NN>-<video_id>.html -> /transcripts/<year>/<NN>-<video_id>/
Python 3, stdlib only.
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_llms import ROOT, n_talks, read_transcripts  # noqa: E402

OUT = ROOT / "transcripts"
PARA_RE = re.compile(r"^\[((?:(\d+):)?(\d+):(\d+))\]\s*(.*)$", re.S)
VIDEO_RE = re.compile(r"[?&]v=([\w-]+)")

STYLE = """
<style>
.transcript p { margin: 0 0 1em; line-height: 1.7; }
.transcript .ts { font-family: monospace; font-size: .85em; margin-inline-end: .5em; text-decoration: none; }
</style>
"""

SCRIPT = """
<script>
document.querySelectorAll('.transcript .ts').forEach(function (a) {
  a.addEventListener('click', function (e) {
    var f = document.getElementById('talk-video');
    if (!f) return;
    e.preventDefault();
    var send = function (func, args) {
      f.contentWindow.postMessage(JSON.stringify({event: 'command', func: func, args: args}), '*');
    };
    send('seekTo', [+a.dataset.t, true]);
    send('playVideo', []);
    f.scrollIntoView({behavior: 'smooth', block: 'center'});
  });
});
</script>
"""


def front_matter(title, permalink):
    return "---\ntitle: %s\npermalink: %s\nlayout: single\nclasses: wide\nauthor_profile: false\n---\n\n" % (
        json.dumps(title, ensure_ascii=False), permalink)


def esc(s):
    return html.escape(s, quote=True)


def talk_url(year, t):
    return "/transcripts/%d/%s/" % (year, t["file"].stem)


def talk_page(year, t, prev, nxt):
    head, _, body = t["text"].partition("\n---\n")
    human = "human subtitles" in head.lower()
    vm = VIDEO_RE.search(t["youtube"])
    vid = vm.group(1) if vm else None

    paras = []
    for block in re.split(r"\n\s*\n", body.strip()):
        block = block.strip()
        m = PARA_RE.match(block)
        if not m:
            if block:
                paras.append('<p dir="auto">%s</p>' % esc(block))
            continue
        sec = int(m.group(2) or 0) * 3600 + int(m.group(3)) * 60 + int(m.group(4))
        href = "https://www.youtube.com/watch?v=%s&t=%ds" % (vid, sec) if vid else "#"
        paras.append('<p dir="auto"><a class="ts" href="%s" data-t="%d">%s</a> %s</p>'
                     % (esc(href), sec, m.group(1), esc(m.group(5))))

    meta = []
    if t["speaker"]:
        meta.append("<strong>%s</strong>" % esc(t["speaker"]))
    meta.append('<a href="/transcripts/%d/">Reversim Summit %d transcripts</a>' % (year, year))
    meta.append('<a href="/transcripts/%d/%s">Markdown</a>' % (year, esc(t["name"])))

    out = [front_matter(t["title"], talk_url(year, t)), "<p>%s</p>\n" % " · ".join(meta)]
    if vid:
        out.append('<div class="responsive-video-container">\n<iframe id="talk-video" '
                   'src="https://www.youtube.com/embed/%s?enablejsapi=1" title="%s" frameborder="0" '
                   'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" '
                   'allowfullscreen></iframe>\n</div>\n' % (vid, esc(t["title"])))
    note = "Human subtitles from YouTube." if human else "Machine transcript. It can contain errors."
    out.append('<p class="notice--info">%s Click a time to play the video from that point.</p>\n' % note)
    # {% raw %} keeps Liquid from reading the transcript text.
    out.append('<div class="transcript">\n{%% raw %%}\n%s\n{%% endraw %%}\n</div>\n' % "\n".join(paras))

    nav = []
    if prev:
        nav.append('<a href="%s">← %s</a>' % (talk_url(year, prev), esc(prev["title"])))
    if nxt:
        nav.append('<a href="%s">%s →</a>' % (talk_url(year, nxt), esc(nxt["title"])))
    if nav:
        out.append('<p>%s</p>\n' % " · ".join(nav))
    out.append(STYLE + SCRIPT)
    return "".join(out)


def year_page(year, talks):
    out = [front_matter("Reversim Summit %d: talk transcripts" % year, "/transcripts/%d/" % year),
           '<p><a href="/%d">Reversim Summit %d</a> · <a href="/transcripts/">All years</a> · '
           '<a href="/transcripts/%d/index.md">Markdown</a></p>\n' % (year, year, year),
           "<p>%s. Most talks are in Hebrew.</p>\n<ul>\n" % n_talks(talks)]
    for t in talks:
        by = " — %s" % esc(t["speaker"]) if t["speaker"] else ""
        out.append('<li><a href="%s">%s</a>%s</li>\n' % (talk_url(year, t), esc(t["title"]), by))
    out.append("</ul>\n")
    return "".join(out)


def index_page(transcripts):
    out = [front_matter("Talk transcripts", "/transcripts/"),
           "<p>Transcripts of the Reversim Summit talk videos. Most are machine transcripts and can contain errors. "
           'For agents: <a href="/transcripts/index.md">Markdown index</a>, '
           '<a href="/skills/transcriptions/SKILL.md">skill</a>.</p>\n<ul>\n']
    for year in sorted(transcripts, reverse=True):
        out.append('<li><a href="/transcripts/%d/">%d</a>: %s</li>\n' % (year, year, n_talks(transcripts[year])))
    out.append("</ul>\n")
    return "".join(out)


def main():
    transcripts = read_transcripts()
    if OUT.exists():
        shutil.rmtree(OUT)
    if not transcripts:
        return
    n = 0
    for year, talks in transcripts.items():
        d = OUT / str(year)
        d.mkdir(parents=True)
        (d / "index.html").write_text(year_page(year, talks), encoding="utf-8")
        for i, t in enumerate(talks):
            prev = talks[i - 1] if i > 0 else None
            nxt = talks[i + 1] if i + 1 < len(talks) else None
            (d / (t["file"].stem + ".html")).write_text(talk_page(year, t, prev, nxt), encoding="utf-8")
            n += 1
    (OUT / "index.html").write_text(index_page(transcripts), encoding="utf-8")
    print("Wrote %d talk pages for %d years into %s" % (n, len(transcripts), OUT))


if __name__ == "__main__":
    main()
