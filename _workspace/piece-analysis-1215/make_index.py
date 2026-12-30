#!/usr/bin/env python3
"""analysis/index.html: ONE place to see the held piece pages while they are previews (her 19 Dec 17:17-17:18).
HELD: noindex, nofollow; not in the sitemap; no open page links to it. Run from the repo root after a piece page is committed:
    python3 _workspace/piece-analysis-1215/make_index.py
Title, composer line and "for beginners" are read from each page; the date is the newest commit of its pages (Sydney).
A new piece: add one line to PIECES. A page in analysis/ that is in neither PIECES nor PARKED stops the script."""
import glob, html, os, re, subprocess
# file, status word (Ready = ready for her look; Fixing = a known fix is still open on the board)
PIECES = [('hot-cross-buns', 'Ready'), ('mary-had-a-little-lamb', 'Ready'), ('twinkle-twinkle-little-star', 'Ready'), ('mozart-minuet-f-major-k2', 'Ready'), ('burgmuller-arabesque-op100-2', 'Ready'),
          ('beethoven-fur-elise', 'Ready'), ('mozart-sonata-c-major-k545-first-movement', 'Ready'), ('mozart-rondo-sonata-c-major-k545', 'Ready'), ('satie-gymnopedie-1', 'Ready'), ('debussy-clair-de-lune', 'Ready'),
          ('mozart-rondo-d-major-k485', 'Ready'), ('bach-sinfonia-13-a-minor-bwv-799', 'Ready'),
          ('debussy-la-fille-aux-cheveux-de-lin', 'Ready')]
NOTE = {}
PARKED = {'villa-lobos-moda-da-carranquinha-guide', 'bach-fantasia-c-minor-bwv-906', 'chopin-nouvelle-etude-1-f-minor',
          'mozart-rondo-sonata-c-major-k545-steps', 'burgmuller-arabesque-op100-2-preview'}   # the preview: a sample for her, in the line at the foot
A = 'analysis/'
have = {os.path.basename(f)[:-5] for f in glob.glob(A + '*.html')} - {'index'}
known = {p for p, _ in PIECES} | PARKED
extra = {h for h in have if h not in known and h.removesuffix('-practice') not in known}
assert not extra, f'not listed: {extra}'
def txt(s): return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s))).strip()
def commit(files):
    r = subprocess.run(['git', 'log', '-1', '--format=%cd', '--date=format-local:%-d %b %Y, %H:%M', '--', *files],
                       capture_output=True, text=True, env={**os.environ, 'TZ': 'Australia/Sydney'}, check=True).stdout.strip()
    assert r, files
    return r
cards = ''
for slug, st in PIECES:
    s = open(f'{A}{slug}.html', encoding='utf8').read()
    assert 'noindex, nofollow' in s, slug
    h1 = txt(re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)[1])
    sub = txt(re.search(r'</h1>\s*<p[^>]*>(.*?)</p>', s, re.S)[1])
    level = 'For beginners' if 'Piece analysis · for beginners' in s else ''
    if slug in ('hot-cross-buns', 'mary-had-a-little-lamb', 'twinkle-twinkle-little-star'): who, rest = 'Traditional', ''
    else:
        who, _, rest = sub.partition(' · ')
        assert re.search(r'\(\d{4}-\d{4}\)$', who), who
    rest = rest[:1].upper() + rest[1:]; h1 = h1.replace('K. ', 'K.\u00a0')
    files = [f'{A}{slug}.html']; links = f'<a class="btn" href="{slug}.html">Analysis</a>'
    if os.path.exists(f'{A}{slug}-practice.html'):
        files.append(f'{A}{slug}-practice.html'); links += f'<a class="btn ghost" href="{slug}-practice.html">Practice</a>'
    else: links = f'<a class="btn" href="{slug}.html">Analysis and practice</a>'
    e = html.escape
    cards += (f'<article class="card"><p class="who">{e(who)}</p><h2>{e(h1)}</h2>'
              + (f'<p class="rest">{e(rest)}</p>' if rest else '') + (f'<p class="rest">{level}</p>' if level else '')
              + (f'<p class="rest">{e(NOTE[slug])}</p>' if slug in NOTE else '')
              + f'<p class="row">{links}</p><p class="meta"><b class="{st.lower()}">{st}</b> Last changed {commit(files)}</p></article>\n')
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Pieces: analysis and practice (preview) | Piano Butler</title>
<style>@font-face{{font-family:PF;src:url(../learn/pf.woff2) format('woff2');font-weight:700}}
:root{{--navy:#26296b;--coral:#e4572e;--bg:#fbfaf6;--line:#e2e1ec;--soft:#5f6190}}
*{{box-sizing:border-box;min-width:0}}html{{-webkit-text-size-adjust:100%}}body{{margin:0;background:var(--bg);color:var(--navy);font:17px/1.6 Inter,system-ui,sans-serif}}
main{{max-width:860px;margin:0 auto;padding:22px 18px 60px}}p{{margin:0}}.kick{{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--soft)}}
h1{{font:700 42px/1.1 PF,Georgia,serif;margin:6px 0 10px}}.lead{{color:var(--soft);margin:0 0 22px}}
.cards{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}.card{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 18px;display:flex;flex-direction:column}}
.who{{font-size:15px;color:var(--soft)}}h2{{font:700 25px/1.2 PF,Georgia,serif;margin:2px 0 4px}}.rest{{font-size:15px;line-height:1.5;color:var(--soft)}}
.row{{display:flex;flex-wrap:wrap;gap:10px;margin-top:auto;padding-top:14px}}.btn{{display:inline-flex;align-items:center;font-weight:600;font-size:16px;background:var(--navy);color:#fff;border:1.5px solid var(--navy);border-radius:10px;padding:8px 16px;min-height:44px;text-decoration:none}}.btn.ghost{{background:#fff;color:var(--navy)}}
.meta{{font-size:14px;color:var(--soft);margin-top:12px}}.meta b{{display:inline-block;border:1.5px solid var(--navy);color:var(--navy);border-radius:99px;padding:0 10px;margin-right:6px}}.meta b.fixing{{border-color:var(--coral);color:#c0431f}}
.parked{{font-size:15px;color:var(--soft);margin-top:30px;border-top:1px solid var(--line);padding-top:14px}}a{{color:var(--navy)}}a:focus-visible{{outline:3px solid var(--coral);outline-offset:2px}}
@media (max-width:640px){{h1{{font-size:34px}}main{{padding:18px 14px 50px}}.cards{{grid-template-columns:1fr}}}}</style></head><body><main>
<p class="kick">Piano Butler · preview</p><h1>Pieces: analysis and practice (preview)</h1>
<p class="lead">All the piece pages in one place while they are being checked. Search engines are asked not to list them.</p>
<div class="cards">
{cards}</div>
<p class="parked">Parked: <a href="villa-lobos-moda-da-carranquinha-guide.html">Villa-Lobos, A moda da carranquinha</a>, a guide to use with your own book. Sample: <a href="burgmuller-arabesque-op100-2-preview.html">L’arabesque, a preview page</a>.</p>
</main></body></html>
'''
open(A + 'index.html', 'w', encoding='utf8').write(page)
print('analysis/index.html', len(page), 'bytes;', cards.count('<article'), 'cards')
