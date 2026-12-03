#!/usr/bin/env python3
"""Builds every page of Lauren's handoff site. Run from anywhere:  python3 tools/build_site.py   (needs: pip install markdown)

- Markdown docs (guide.md, changelog.md, ...) are rendered to .html beside them.
- Hand-written pages live in tools/pages/ and are written to their place in the site.
- Every page gets the same header, navigation, footer and the stylesheet from assets/site.css, inlined so each page
  also opens on its own from a downloaded folder.
"""
import html, os, re, markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = open(os.path.join(ROOT, 'assets/site.css'), encoding='utf-8').read()
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400'
         '&family=Pixelify+Sans:wght@500;600&display=swap" rel="stylesheet">')
NAV = [('index.html', 'Home'), ('01-visualize/overview.html', 'Story map'), ('02-document/guide.html', 'Guide'),
       ('03-showcase/showcase.html', 'Video'), ('04-prove/test-report.html', 'Tests'), ('04-prove/changelog.html', 'Changelog'),
       ('tool-log.html', 'Tools'), ('reflection.html', 'Reflection')]
MD = [('02-document/guide.md', 'Story writer\'s guide'), ('01-visualize/text-summary.md', 'Story summary (text)'),
      ('04-prove/test-report.md', 'Test report'), ('04-prove/changelog.md', 'Story changelog'),
      ('04-prove/changelog-update-prompt.md', 'Changelog update prompt'), ('tool-log.md', 'Tool log'), ('reflection.md', 'Reflection'), ('04-prove/evidence/agent-results-raw.md', 'Agent test notes')]
PAGES = [('index.html', 'index.html', 'Grey Plague Story Handoff'), ('overview.html', '01-visualize/overview.html', 'Story and world overview'),
         ('showcase.html', '03-showcase/showcase.html', 'Showcase video')]


def page(out, title, body, extra=''):
    depth = out.count('/')
    up = '../' * depth
    nav = ''.join(f'<a href="{up}{href}"{" aria-current=page" if href == out else ""}>{label}</a>' for href, label in NAV)
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="claude:viewport-fit-sides" content="cover">
<title>{html.escape(title)}</title>
{FONTS}
<style>
{CSS}{extra}
</style>
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="{up}index.html">The Grey Plague</a><nav class="nav" aria-label="Handoff sections">{nav}</nav></div></header>
<main class="wrap">
{body}
</main>
<footer class="foot"><div class="wrap">A handoff for the next story writer, by Lauren (GitHub: laurendian04), Dec 2026. Map: Falcon's Rock by Studio-Winthor.
Built with Claude (AI) from the project's files and Lauren's playtest recording; every screenshot and clip is real gameplay.</div></footer>
</body>
</html>
'''
    path = os.path.join(ROOT, out)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(doc)
    print('wrote', out)


def md_links(s):
    # point links at the rendered pages, not the Markdown sources
    return re.sub(r'href="(?!https?:)([^"#]+)\.md(#[^"]*)?"', lambda m: f'href="{m.group(1)}.html{m.group(2) or ""}"', s)


for src, title in MD:
    text = open(os.path.join(ROOT, src), encoding='utf-8').read()
    body = markdown.markdown(text, extensions=['tables', 'fenced_code', 'sane_lists'])
    body = md_links(body)
    body = re.sub(r'<table>', '<div class="scroll"><table>', body).replace('</table>', '</table></div>')
    body = re.sub(r'<img ', '<img class="shot" loading="lazy" ', body)
    page(src[:-3] + '.html', title, body)

for frag, out, title in PAGES:
    raw = open(os.path.join(ROOT, 'tools/pages', frag), encoding='utf-8').read()
    extra = ''
    m = re.search(r'<style>(.*?)</style>', raw, re.S)
    if m:
        extra, raw = '\n' + m.group(1), raw.replace(m.group(0), '')
    page(out, title, raw, extra)
