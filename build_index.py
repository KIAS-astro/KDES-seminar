#!/usr/bin/env python3
"""Build site/index.html from the year files site/20XX.html.

The year files stay the source that people edit. This script takes the meeting
list out of each one, drops the old table wrapper, turns each date into a
heading, and writes one HTML5 page with a single head.
"""
import html
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent / "site"

TITLE = "KDES Group Meeting"

INTRO = """\
<p>The KIAS Dark Energy Science (KDESci) group meeting is a seminar series at the Korea Institute for Advanced Study, held since 2013. Talks cover observational, theoretical, and computational work in cosmology, galaxy formation, and astrophysics broadly.</p>
<p>Meetings are usually held on Mondays at 2:30 pm at KIAS in Seoul. Participants can also join via Zoom.</p>"""

HEAD = """\
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="Talks, speakers, and abstracts of the KIAS Dark Energy Science group meeting, a seminar series at the Korea Institute for Advanced Study since 2013.">
<link rel="stylesheet" href="style.css?v={version}">
<script>
window.MathJax = {{tex: {{inlineMath: [['$', '$'], ['\\\\(', '\\\\)']]}}}};
</script>
<script async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
</head>
<body>
<header class="site-header">
<h1>{title}</h1>
<div class="intro">
{intro}
</div>
<nav class="years" aria-label="Years">
{nav}
<a href="../" class="home-link">KIAS Astro Home</a>
</nav>
</header>
<main>
<div class="toolbar">
<button type="button" id="abstract-toggle">Expand All Abstracts</button>
</div>
"""

TAIL = """\
</main>
<script>
document.getElementById('abstract-toggle').addEventListener('click', function () {
  var details = document.querySelectorAll('details.abstract');
  var allOpen = Array.prototype.every.call(details, function (d) { return d.open; });
  details.forEach(function (d) { d.open = !allOpen; });
  this.textContent = allOpen ? 'Expand All Abstracts' : 'Collapse All Abstracts';
});
</script>
</body>
</html>
"""

STYLE_VERSION = 4

BODY_RE = re.compile(r"<span class=[\"']texts[\"']>(.*)</span></td></tr></table>", re.S)
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
SECTION_RE = re.compile(r"<span class=[\"']section[\"']>(.*?)</span>", re.S)
YMD_RE = re.compile(r"(\d{4})-(\d{1,2})-(\d{1,2})")


def date_heading(m):
    label = m.group(1).strip()
    ymd = YMD_RE.match(label)
    if not ymd:
        return f'<h2 class="date">{label}</h2>'
    y, mo, d = ymd.groups()
    return (f'<h2 class="date"><time datetime="{y}-{int(mo):02d}-{int(d):02d}">'
            f'{ymd.group(0)}</time>{label[ymd.end():]}</h2>')


def year_body(path):
    text = path.read_text(encoding="utf-8")
    m = BODY_RE.search(text)
    if not m:
        raise SystemExit(f"error: no meeting list found in {path}")
    body = COMMENT_RE.sub("", m.group(1))
    return SECTION_RE.sub(date_heading, body).strip()


def main():
    years = sorted((int(p.stem) for p in SITE.glob("20[0-9][0-9].html")), reverse=True)
    nav = "\n".join(f'<a href="#{y}">{y}</a>' for y in sorted(years))
    parts = [HEAD.format(title=html.escape(TITLE), intro=INTRO, nav=nav, version=STYLE_VERSION)]
    for y in years:
        parts.append(f'<section class="year" id="{y}" aria-label="{y}">\n')
        parts.append(year_body(SITE / f"{y}.html"))
        parts.append("\n</section>\n")
    parts.append(TAIL)
    out = SITE / "index.html"
    out.write_text("".join(parts), encoding="utf-8")
    print(f"wrote {out} ({len(years)} years)")


if __name__ == "__main__":
    main()
