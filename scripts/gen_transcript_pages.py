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
.transcript p.hit { background: rgba(255, 220, 0, .25); }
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
(function () {
  var t = parseInt(new URLSearchParams(location.search).get('t'), 10);
  if (!(t >= 0)) return;
  var f = document.getElementById('talk-video');
  if (f) f.src = f.src.split('?')[0] + '?enablejsapi=1&start=' + t;
  var ps = document.querySelectorAll('.transcript .ts'), hit = null;
  ps.forEach(function (a) { if (+a.dataset.t <= t) hit = a.parentNode; });
  if (hit) { hit.classList.add('hit'); hit.scrollIntoView({block: 'center'}); }
})();
</script>
"""


def front_matter(title, permalink, markdown_url, description):
    """markdown_url is the Markdown copy of the page. _includes/head/custom.html links to it.
    Each page needs its own description. Without it, the theme uses the site description on every page."""
    return ("---\ntitle: %s\ndescription: %s\npermalink: %s\nmarkdown_url: %s\nlayout: single\nclasses: wide\n"
            "author_profile: false\n---\n\n") % (json.dumps(title, ensure_ascii=False),
                                              json.dumps(description, ensure_ascii=False), permalink, markdown_url)


def shorten(text, limit=160):
    """Plain text for a meta description, cut at a word."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = " ".join(re.sub(r"[*_`#<>|]", " ", text).split())
    if len(text) <= limit:
        return text
    return text[:limit - 3].rsplit(" ", 1)[0].rstrip(" ,.;:-–—") + "..."


def talk_data():
    """{"<year>/<NN>-<video_id>": talk} from the wiki data."""
    f = ROOT / "_wiki" / "talks.jsonl"
    if not f.is_file():
        return {}
    return {t["id"]: t for t in map(json.loads, f.read_text(encoding="utf-8").splitlines())}


def repeated_titles(talks):
    """Titles that more than one talk has. Their pages get the year (and the part number) in the title."""
    seen, twice = set(), set()
    for title in talks:
        (twice if title in seen else seen).add(title)
    return twice


def esc(s):
    return html.escape(s, quote=True)


def talk_url(year, t):
    return "/transcripts/%d/%s/" % (year, t["file"].stem)


def talk_page(year, t, prev, nxt, data, title):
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
    if data:
        meta.append('<a href="/wiki/talks/%d/%s/">Summary and key points</a>' % (year, t["file"].stem))
    meta.append('<a rel="nofollow" href="/transcripts/%d/%s">Markdown</a>' % (year, esc(t["name"])))

    by = " by %s" % t["speaker"] if t["speaker"] else ""
    desc = shorten("Transcript and video of a talk%s, Reversim Summit %d. %s" % (by, year, (data or {}).get("summary") or t["title"]))
    out = [front_matter(title, talk_url(year, t), "/transcripts/%d/%s" % (year, t["name"]), desc), "<p>%s</p>\n" % " · ".join(meta)]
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
    out = [front_matter("Reversim Summit %d: talk transcripts" % year, "/transcripts/%d/" % year,
                        "/transcripts/%d/index.md" % year,
                        "Transcripts and videos of the %s at Reversim Summit %d (כנס רברסים %d), with the speaker of each talk."
                        % (n_talks(talks), year, year)),
           '<p><a href="/%d">Reversim Summit %d</a> · <a href="/transcripts/">All years</a> · '
           '<a rel="nofollow" href="/transcripts/%d/index.md">Markdown</a></p>\n' % (year, year, year),
           "<p>%s. Most talks are in Hebrew.</p>\n<ul>\n" % n_talks(talks)]
    for t in talks:
        by = " — %s" % esc(t["speaker"]) if t["speaker"] else ""
        out.append('<li><a href="%s">%s</a>%s</li>\n' % (talk_url(year, t), esc(t["title"]), by))
    out.append("</ul>\n")
    return "".join(out)


SEARCH = r"""
<form id="ts-form" role="search" onsubmit="return false">
<input id="ts-q" type="search" placeholder="Search all transcripts (Hebrew or English)" aria-label="Search transcripts" autocomplete="off">
</form>
<p id="ts-status"></p>
<div id="ts-results"></div>
<style>
#ts-q { width: 100%; font-size: 1.1em; padding: .5em; }
#ts-results .talk { margin: 1.2em 0 .3em; font-weight: bold; }
#ts-results .snip { margin: 0 0 .5em; font-size: .9em; }
#ts-results .snip a { font-family: monospace; margin-inline-end: .5em; text-decoration: none; }
#ts-results mark { padding: 0; }
</style>
<script>
(function () {
  var data = null, loading = null, MAX = 300;
  var q = document.getElementById('ts-q'), st = document.getElementById('ts-status'), out = document.getElementById('ts-results');
  var norm = function (s) { return s.toLowerCase().replace(/[\u0591-\u05C7]/g, ''); };
  var esc = function (s) { return s.replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); };
  var fmt = function (t) { var h = Math.floor(t / 3600), m = Math.floor(t % 3600 / 60), s = t % 60, p = function (n) { return (n < 10 ? '0' : '') + n; }; return (h ? h + ':' + p(m) : p(m)) + ':' + p(s); };
  function load() {
    if (!loading) {
      st.textContent = 'Loading the search index...';
      loading = fetch('/transcripts/search.json').then(function (r) { return r.json(); }).then(function (d) {
        d.forEach(function (k) { k.n = norm(k.ti + ' ' + k.s); k.p.forEach(function (p) { p.push(norm(p[1])); }); });
        data = d; st.textContent = '';
      });
    }
    return loading;
  }
  function snippet(text, words) {
    var n = norm(text), i = n.indexOf(words[0]), a = Math.max(0, i - 120), b = Math.min(text.length, i + 180);
    var s = esc((a ? '...' : '') + text.slice(a, b) + (b < text.length ? '...' : ''));
    words.forEach(function (w) {
      var re = new RegExp('(' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'gi');
      s = s.replace(re, '<mark>$1</mark>');
    });
    return s;
  }
  function run() {
    var words = norm(q.value).split(/\s+/).filter(Boolean);
    history.replaceState(null, '', words.length ? '?q=' + encodeURIComponent(q.value) : location.pathname);
    if (!words.length) { out.innerHTML = ''; st.textContent = ''; return; }
    load().then(function () {
      var html = [], hits = 0, talks = 0;
      data.forEach(function (k) {
        var ps = k.p.filter(function (p) { return words.every(function (w) { return p[2].indexOf(w) >= 0; }); });
        var inTitle = words.every(function (w) { return k.n.indexOf(w) >= 0; });
        if (!ps.length && !inTitle) return;
        talks++;
        html.push('<p class="talk"><a href="' + k.u + '">' + esc(k.ti) + '</a> <small>' + k.y + (k.s ? ' \u00b7 ' + esc(k.s) : '') + '</small></p>');
        ps.slice(0, 5).forEach(function (p) {
          if (hits++ > MAX) return;
          html.push('<p class="snip" dir="auto"><a href="' + k.u + '?t=' + p[0] + '">' + fmt(p[0]) + '</a> ' + snippet(p[1], words) + '</p>');
        });
        if (ps.length > 5) html.push('<p class="snip"><a href="' + k.u + '">' + (ps.length - 5) + ' more matches in this talk</a></p>');
      });
      st.textContent = talks ? talks + (talks === 1 ? ' talk' : ' talks') + ' found.' : 'No results.';
      out.innerHTML = html.join('');
    });
  }
  var timer;
  q.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(run, 250); });
  q.addEventListener('focus', load, {once: true});
  var q0 = new URLSearchParams(location.search).get('q');
  if (q0) { q.value = q0; run(); }
})();
</script>
"""


def index_page(transcripts):
    out = [front_matter("Talk transcripts", "/transcripts/", "/transcripts/index.md",
                        "Search the full transcripts of the Reversim Summit talks since 2013, in Hebrew and English. "
                        "Each result opens the video at the correct time."),
           "<p>Transcripts of the Reversim Summit talk videos. Most are machine transcripts and can contain errors. "
           'For agents: <a href="/transcripts/index.md">Markdown index</a>, '
           '<a href="/skills/transcriptions/SKILL.md">skill</a>.</p>\n', SEARCH, "<h2>By year</h2>\n<ul>\n"]
    for year in sorted(transcripts, reverse=True):
        out.append('<li><a href="/transcripts/%d/">%d</a>: %s</li>\n' % (year, year, n_talks(transcripts[year])))
    out.append("</ul>\n")
    return "".join(out)


def search_index(transcripts):
    """One entry per talk: url, title, speaker, year, and [seconds, text] per paragraph."""
    idx = []
    for year in sorted(transcripts, reverse=True):
        for t in transcripts[year]:
            body = t["text"].partition("\n---\n")[2]
            paras = []
            for block in re.split(r"\n\s*\n", body.strip()):
                m = PARA_RE.match(block.strip())
                if m:
                    sec = int(m.group(2) or 0) * 3600 + int(m.group(3)) * 60 + int(m.group(4))
                    paras.append([sec, " ".join(m.group(5).split())])
            idx.append({"u": talk_url(year, t), "ti": t["title"], "s": t["speaker"], "y": year, "p": paras})
    return json.dumps(idx, ensure_ascii=False, separators=(",", ":"))


WIKI_SRC = ROOT / "_wiki"
WIKI_OUT = ROOT / "wiki"


def wiki_link(m):
    url = m.group(1)
    if url.startswith("/wiki/") and url.endswith(".md"):
        url = url[:-3]
        url = url[:-5] if url.endswith("/index") else url + "/"
    elif url == "/transcripts/index.md":
        url = "/transcripts/"
    elif re.fullmatch(r"/transcripts/\d{4}/index\.md", url):
        url = url[:-8]
    elif re.fullmatch(r"/transcripts/\d{4}/[\w-]+\.md", url):
        url = url[:-3] + "/"
    elif re.fullmatch(r"/\d{4}\.md", url):
        url = url[:-3]
    return "](%s)" % url


def wiki_description(rel, title, text, data):
    """The meta description of a wiki page. It comes from the page data or from the page text."""
    kind = rel.parts[0]
    if kind == "talks" and data:
        by = data.get("speaker") or "Reversim Summit"
        return shorten("%s (%d): %s" % (by, data["year"], data["summary"]))
    if kind == "speakers":
        talks = re.findall(r"^- \[(.+?)\]\(/wiki/talks/[^)]*\) \((\d{4})\)", text, re.M)
        return shorten("%s at Reversim Summit: %s. Videos, transcripts, and summaries."
                       % (title, "; ".join("%s (%s)" % t for t in talks[:3]) or "talks"), 200)
    plain = [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip() and b.strip()[0] not in "#>-|<["]
    if kind == "topics" and rel.stem != "index":
        return shorten("%s: Reversim Summit talks. %s" % (title, " ".join(plain[:2])))
    if kind == "years" and rel.stem != "index":
        return shorten("%s in review: %s" % (title, " ".join(plain[1:2] or plain)))
    return shorten("%s: %s" % (title, " ".join(plain[:2]) or "The wiki of the Reversim Summit talks since 2013."))


def wiki_pages():
    """HTML versions (Jekyll pages) of the talk wiki, for people. Agents use the .md files at the same paths."""
    if WIKI_OUT.exists():
        shutil.rmtree(WIKI_OUT)
    if not (WIKI_SRC / "index.md").is_file():
        return 0
    n = 0
    data = talk_data()
    twice = repeated_titles(t["title"] for t in data.values())
    for f in sorted(WIKI_SRC.rglob("*.md")):
        rel = f.relative_to(WIKI_SRC)
        if rel.parts[0] == "data":
            continue
        text = f.read_text(encoding="utf-8")
        m = re.match(r"# (.+)\n", text)
        title = m.group(1).strip() if m else rel.stem
        body = text[m.end():] if m else text
        talk = data.get(rel.as_posix()[6:-3]) if rel.parts[0] == "talks" else None
        desc = wiki_description(rel, title, body, talk)
        if talk and title in twice:
            title = "%s (%d, talk %s)" % (title, talk["year"], rel.stem[:2])
        # LLM-written text: no raw HTML, no Liquid, only http(s) or site-relative links.
        body = body.replace("<", "&lt;").replace("{%", "{&#37;").replace("{{", "{&#123;")
        body = re.sub(r"\]\((?!https?://|/)[^)]*\)", "]", body)
        body = re.sub(r"\]\(([^)\s]+)\)", wiki_link, body)
        stem = rel.as_posix()[:-3]
        permalink = "/wiki/" + (stem[:-5] if stem.endswith("index") else stem + "/")
        md = rel.as_posix()
        note = "<p class=\"notice--info\">For agents: <a rel=\"nofollow\" href=\"/wiki/%s\">Markdown version</a> · " \
               "<a href=\"/wiki/\">Wiki index</a> · <a href=\"/explore/\">Explore</a></p>\n\n" % md
        out = WIKI_OUT / (stem + ".html.md")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(front_matter("Wiki: " + title if stem != "index" else title, permalink, "/wiki/" + md, desc) + note
                       + "{% raw %}\n" + body + "\n{% endraw %}\n", encoding="utf-8")
        n += 1
    return n


def main():
    print("Wrote %d wiki pages into %s" % (wiki_pages(), WIKI_OUT))
    transcripts = read_transcripts()
    if OUT.exists():
        shutil.rmtree(OUT)
    if not transcripts:
        return
    n = 0
    data = talk_data()
    twice = repeated_titles(t["title"] for talks in transcripts.values() for t in talks)
    for year, talks in transcripts.items():
        d = OUT / str(year)
        d.mkdir(parents=True)
        (d / "index.html").write_text(year_page(year, talks), encoding="utf-8")
        for i, t in enumerate(talks):
            prev = talks[i - 1] if i > 0 else None
            nxt = talks[i + 1] if i + 1 < len(talks) else None
            title = "%s (%d, talk %s)" % (t["title"], year, t["file"].stem[:2]) if t["title"] in twice else t["title"]
            (d / (t["file"].stem + ".html")).write_text(
                talk_page(year, t, prev, nxt, data.get("%d/%s" % (year, t["file"].stem)), title), encoding="utf-8")
            n += 1
    (OUT / "index.html").write_text(index_page(transcripts), encoding="utf-8")
    (OUT / "search.json").write_text(search_index(transcripts), encoding="utf-8")
    print("Wrote %d talk pages for %d years into %s" % (n, len(transcripts), OUT))


if __name__ == "__main__":
    main()
