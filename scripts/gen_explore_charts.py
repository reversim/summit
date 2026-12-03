#!/usr/bin/env python3
"""Make the charts of the /explore/ page from _wiki/talks.jsonl. Python 3, stdlib only.

Writes _includes/explore/*.html: inline SVG (hover a mark for its value) plus a data table.
Run it after `scripts/build_wiki.py render`, and commit the output.
Colors: the dataviz reference palette, dark steps, validated on the site's dark surface (#252a34).
"""
import json
import re
from collections import Counter
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_includes" / "explore"
TEXT, MUTED, GRID = "#eaeaea", "#a0a4ab", "#3b4250"
S1, S2, S3 = "#338ced", "#e76624", "#00a888"
RAMP = ["#2b3140", "#0e3d7e", "#0f4a96", "#1757ac", "#1b64be", "#2370cd", "#257de0", "#338ced", "#519ced",
        "#6aabf1", "#84b9f3", "#9dc8f7", "#b6d5f8", "#cce3fd"]  # first step = zero, then blue 700 -> 100
FONT = "font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif"

talks = [json.loads(x) for x in (ROOT / "_wiki" / "talks.jsonl").read_text(encoding="utf-8").splitlines() if x]
YEARS = sorted({t["year"] for t in talks})
N = Counter(t["year"] for t in talks)


def pct(n, y):
    return 100.0 * n / N[y] if N[y] else 0.0


def svg(w, h, body, label):
    return ('<svg viewBox="0 0 %d %d" width="100%%" role="img" aria-label="%s" style="max-width:%dpx;%s">%s</svg>'
            % (w, h, escape(label), w, FONT, body))


def text(x, y, s, size=12, color=MUTED, anchor="middle", weight="normal"):
    return '<text x="%.1f" y="%.1f" font-size="%d" fill="%s" text-anchor="%s" font-weight="%s">%s</text>' % (
        x, y, size, color, anchor, weight, escape(str(s)))


def table(head, rows, summary="Show the data as a table"):
    h = "".join("<th>%s</th>" % escape(str(c)) for c in head)
    b = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % escape(str(c)) for c in r) for r in rows)
    return '<details class="viz-table"><summary>%s</summary><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></details>' % (
        summary, h, b)


def write(name, html):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text('<figure class="viz">%s</figure>\n' % html, encoding="utf-8")


def x_axis(xs, y0, years):
    return "".join(text(xs[i], y0 + 18, "'%02d" % (y % 100)) for i, y in enumerate(years))


# ------------------------------------------------------------------ 1. Generative AI and ML share per year
def chart_ai():
    series = [("Generative AI", "generative-ai", S2), ("Machine learning", "machine-learning", S1)]
    W, H, L, R, T, B = 720, 300, 44, 130, 16, 30
    pw, ph = W - L - R, H - T - B
    xs = [L + pw * i / (len(YEARS) - 1) for i in range(len(YEARS))]
    data = {k: [pct(sum(1 for t in talks if t["year"] == y and k in t["topics"]), y) for y in YEARS] for _, k, _ in series}
    top = 50
    yv = lambda v: T + ph * (1 - v / top)  # noqa: E731
    body = ""
    for g in range(0, top + 1, 10):
        body += '<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="%s" stroke-width="1"/>' % (L, L + pw, yv(g), yv(g), GRID)
        body += text(L - 6, yv(g) + 4, "%d%%" % g, anchor="end")
    body += x_axis(xs, T + ph, YEARS)
    for name, k, c in series:
        pts = " ".join("%.1f,%.1f" % (xs[i], yv(v)) for i, v in enumerate(data[k]))
        body += '<polyline points="%s" fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round"/>' % (pts, c)
        for i, v in enumerate(data[k]):
            body += '<circle cx="%.1f" cy="%.1f" r="4" fill="%s" stroke="#252a34" stroke-width="2"><title>%s %d: %.0f%% of talks</title></circle>' % (
                xs[i], yv(v), c, name, YEARS[i], v)

    # End labels, pushed apart so they do not overlap.
    ends = sorted(((yv(data[k][-1]), name, data[k][-1]) for name, k, _ in series))
    for j in range(1, len(ends)):
        if ends[j][0] - ends[j - 1][0] < 16:
            ends[j] = (ends[j - 1][0] + 16,) + ends[j][1:]
    for y, name, v in ends:
        body += text(xs[-1] + 10, y + 4, "%s %.0f%%" % (name, v), color=TEXT, anchor="start")
    rows = [[y] + ["%.0f%%" % data[k][i] for _, k, _ in series] + [N[y]] for i, y in enumerate(YEARS)]
    write("ai.html", svg(W, H, body, "Share of talks about generative AI and machine learning, per year")
          + table(["Year", "Generative AI", "Machine learning", "Talks"], rows))


# ------------------------------------------------------------------ 2. Topic heatmap
def chart_heatmap():
    tc = Counter(s for t in talks for s in t["topics"])
    names = {}
    for line in (ROOT / "_wiki" / "index.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"- \[([^\]]+)\]\(/wiki/topics/([\w-]+)\.md\)", line)
        if m:
            names[m.group(2)] = m.group(1)
    tops = [s for s, _ in tc.most_common(16)]
    W, L, T, cw, ch = 720, 170, 8, 42, 22
    H = T + ch * len(tops) + 28
    vals = {(s, y): pct(sum(1 for t in talks if t["year"] == y and s in t["topics"]), y) for s in tops for y in YEARS}
    vmax = max(vals.values())
    body = ""
    for r, s in enumerate(tops):
        y0 = T + r * ch
        body += text(L - 8, y0 + ch / 2 + 4, names.get(s, s), color=TEXT, anchor="end")
        for i, y in enumerate(YEARS):
            v = vals[(s, y)]
            step = 0 if v == 0 else 1 + min(len(RAMP) - 2, int(v / vmax * (len(RAMP) - 1)))
            body += '<rect x="%d" y="%d" width="%d" height="%d" rx="3" fill="%s"><title>%s, %d: %.0f%% of talks</title></rect>' % (
                L + i * cw + 1, y0 + 1, cw - 2, ch - 2, RAMP[step], names.get(s, s), y, v)
    body += "".join(text(L + i * cw + cw / 2, T + ch * len(tops) + 16, "'%02d" % (y % 100)) for i, y in enumerate(YEARS))
    # legend
    lx = L + len(YEARS) * cw + 14
    body += text(lx, T + 10, "% of talks", anchor="start")
    for j, c in enumerate(RAMP[1:][::-1][::3]):
        body += '<rect x="%d" y="%d" width="14" height="14" rx="2" fill="%s"/>' % (lx, T + 20 + j * 18, c)
    body += text(lx + 20, T + 31, "%.0f%%" % vmax, anchor="start")
    body += text(lx + 20, T + 20 + 4 * 18 + 11, "low", anchor="start")
    rows = [[names.get(s, s)] + ["%.0f" % vals[(s, y)] for y in YEARS] for s in tops]
    write("topics.html", svg(max(W, lx + 70), H, body, "Share of talks per topic and year")
          + table(["Topic (% of the year's talks)"] + YEARS, rows))


# ------------------------------------------------------------------ 3. Technologies, small multiples
TECH = [("Hadoop", ["hadoop"]), ("Ruby", ["ruby", "ruby on rails", "rails"]), ("Scala", ["scala"]),
        ("Angular", ["angular", "angularjs"]), ("Docker", ["docker"]), ("Kubernetes", ["kubernetes", "k8s"]),
        ("React", ["react", "react native"]), ("TypeScript", ["typescript"]),
        ("LLM APIs", ["openai", "chatgpt", "gpt-4", "gpt", "claude", "gemini", "llama", "langchain", "gpt-3", "copilot",
                      "github copilot", "cursor", "anthropic"])]


def chart_tech():
    cols, pw, ph, gx, gy = 3, 220, 90, 20, 46
    W = cols * pw + (cols - 1) * gx
    rows_n = (len(TECH) + cols - 1) // cols
    H = rows_n * (ph + gy) + 4
    counts = {}
    for name, keys in TECH:
        counts[name] = [sum(1 for t in talks if t["year"] == y and any(x.lower() in keys for x in t["technologies"]))
                        for y in YEARS]
    vmax = max(max(v) for v in counts.values())
    body = ""
    bw = pw / len(YEARS)
    for k, (name, _) in enumerate(TECH):
        ox, oy = (k % cols) * (pw + gx), (k // cols) * (ph + gy)
        base = oy + 20 + ph - 16
        peak = max(range(len(YEARS)), key=lambda i: counts[name][i])
        body += text(ox, oy + 13, "%s · peak %d talks in %d" % (name, counts[name][peak], YEARS[peak]),
                     color=TEXT, anchor="start", size=13, weight="600")
        body += '<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="%s"/>' % (ox, ox + pw, base, base, GRID)
        for i, v in enumerate(counts[name]):
            h = (ph - 22) * v / vmax
            if v:
                body += '<path d="M%.1f,%.1f v%.1f a3,3 0 0 1 3,-3 h%.1f a3,3 0 0 1 3,3 v%.1f z" fill="%s"><title>%s, %d: %d talks</title></path>' % (
                    ox + i * bw + 2, base, -(h - 3), bw - 10, h - 3, S1, name, YEARS[i], v)
        body += text(ox + bw / 2 + 1, base + 14, "'%02d" % (YEARS[0] % 100), size=11)
        body += text(ox + pw - bw / 2 + 1, base + 14, "'%02d" % (YEARS[-1] % 100), size=11)
    rows = [[name] + counts[name] for name, _ in TECH]
    write("tech.html", svg(W, H, body, "Number of talks per year that discuss each technology")
          + table(["Technology (talks)"] + YEARS, rows))


# ------------------------------------------------------------------ 4. Language per year
def chart_lang():
    series = [("Hebrew", "he", S1), ("Hebrew and English", "mixed", S3), ("English", "en", S2)]
    W, H, L, T, B = 720, 250, 44, 34, 26
    pw, ph = W - L - 10, H - T - B
    bw = pw / len(YEARS)
    body = ""
    for g in (0, 50, 100):
        y = T + ph * (1 - g / 100)
        body += '<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="%s"/>' % (L, L + pw, y, y, GRID)
        body += text(L - 6, y + 4, "%d%%" % g, anchor="end")
    lx = L
    for name, _, c in series:
        body += '<rect x="%d" y="6" width="12" height="12" rx="2" fill="%s"/>' % (lx, c) + text(lx + 17, 16, name, color=TEXT, anchor="start")
        lx += 30 + 7 * len(name)
    rows = []
    for i, y in enumerate(YEARS):
        n = sum(1 for t in talks if t["year"] == y and t["language"] in ("he", "mixed", "en"))
        acc = 0.0
        row = [y]
        for name, k, c in series:
            v = 100.0 * sum(1 for t in talks if t["year"] == y and t["language"] == k) / n
            row.append("%.0f%%" % v)
            h = ph * v / 100
            if h > 0:
                body += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"><title>%d, %s: %.0f%%</title></rect>' % (
                    L + i * bw + 4, T + ph - acc - h + 1, bw - 8, max(h - 2, 0.5), c, y, name, v)
            acc += h
        rows.append(row)
        body += text(L + i * bw + bw / 2, T + ph + 17, "'%02d" % (y % 100))
    write("lang.html", svg(W, H, body, "Language of the talks per year") + table(["Year"] + [s[0] for s in series], rows))


# ------------------------------------------------------------------ hero numbers
def hero():
    hours = 0
    for f in (ROOT / "_transcripts").glob("*/*.md"):
        stamps = re.findall(r"^\[((?:\d+:)?\d+:\d\d)\]", f.read_text(encoding="utf-8"), re.M)
        if stamps:
            p = [int(x) for x in stamps[-1].split(":")]
            hours += (p[0] * 3600 + p[1] * 60 + p[2]) if len(p) == 3 else p[0] * 60 + p[1]
    spk = set()
    for t in talks:
        for s in re.split(r"\s*(?:,|&|\band\b|/)\s*", t.get("speaker") or ""):
            if len(s.split()) >= 2:
                spk.add(re.sub(r"[^a-z0-9]+", "-", s.strip().lower()).strip("-"))
    tiles = [("%d" % len(talks), "talks"), ("%d" % len(YEARS), "summits, %d–%d" % (YEARS[0], YEARS[-1])),
             (re.search(r"(\d+) speakers", (ROOT / "_wiki" / "speakers" / "index.md").read_text(encoding="utf-8")).group(1), "speakers"), ("%d+" % (hours // 36000 * 10), "hours of video")]
    html = "".join('<div class="viz-tile"><div class="viz-num">%s</div><div class="viz-lbl">%s</div></div>' % (a, escape(b))
                   for a, b in tiles)
    (OUT / "hero.html").write_text('<div class="viz-tiles">%s</div>\n' % html, encoding="utf-8")


OUT.mkdir(parents=True, exist_ok=True)
chart_ai()
chart_heatmap()
chart_tech()
chart_lang()
hero()
print("wrote", sorted(p.name for p in OUT.iterdir()))
