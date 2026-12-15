#!/usr/bin/env python3
"""Styles through time, Baroque 1, "The little signs: ornaments": two held pages in the Handbook's own look (the head, CSS,
fonts and fit script of _workspace/piano-story-1214/f8.html, which are the Part VIII source's own). Every fact: SOURCES.md.
Usage: pages.py <f8.html> <out.html>"""
import sys
F8, OUT = sys.argv[1], sys.argv[2]
s = open(F8, encoding='utf-8').read()
HEAD = s[:s.index('<body>')]; TAIL = s[s.rindex('</section>') + len('</section>'):]
N, C, SOFT = '#26296b', '#e4572e', '#5a5d8f'
CSS = (f'<style>.body{{position:relative}}.mk .eph{{margin-top:10px}}.mk .qa p{{margin:3px 0}}.mk .qa b{{color:{N}}}'
       f'.mk .tn{{border:1px solid #d9dbea;border-radius:10px;padding:8px 12px;margin-top:10px}}.mk .tn .bh{{font-weight:700;color:{N};font-size:12px;letter-spacing:.08em;text-transform:uppercase}}'
       f'.mk ol.viva{{margin:4px 0 0 18px;padding:0}}.mk ol.viva li{{margin:3px 0}}.mk .ans{{color:{SOFT}}}'
       f'.mk .bars{{display:flex;gap:4%;margin:8px 0 0}}.mk .bars>div{{flex:1 1 48%}}.mk .bars svg{{width:100%;height:auto;display:block}}.mk .bcap{{font-size:11.5px;color:{SOFT};margin:4px 0 0}}</style>')
def T(x, y, t, size=13, w=400, fill=N, fam='AH,Arial', anchor='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-size="{size}" font-weight="{w}" fill="{fill}">{t}</text>'
# the three signs (Director's note 15 Dec 23:08, her "트릴 더 뾰족하게"): the engraved music-font shapes (LilyPond's Feta glyphs
# scripts.prallprall, scripts.mordent, scripts.turn, read from bars/feta-ornaments.json), pointed zigzags like the signs in
# Bach's table, not soft waves. The same shapes are drawn by moments.js and in the engraved bars (bars/).
import json as _json, os as _os
GL = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'bars', 'feta-ornaments.json')))
def glyph(name, x, y, w, fill=N):
    g = GL[name]; k = w / g['vb'][2]
    return f'<path transform="translate({x} {y}) scale({k:.4f} {-k:.4f})" d="{g['d']}" fill="{fill}"/>'
def sign(kind, x, y):
    if kind == 'tr': return glyph('prallprall', x, y, 30)
    if kind == 'mo': return glyph('mordent', x, y, 21)
    return glyph('turn', x, y, 26)
LV = {'D': 0, 'C': 1, 'B': 2}
def panel(x0, kind, name, sub, notes):
    out = sign(kind, x0 + 40, 30)
    out += f'<circle cx="{x0 + 40}" cy="62" r="15" fill="#fff" stroke="{N}" stroke-width="1.8"/>' + T(x0 + 40, 67, 'C', 15, 700)
    out += f'<path d="M{x0 + 66} 62 H{x0 + 86}" stroke="{C}" stroke-width="2" marker-end="url(#ar)"/>'
    step = min(22, 116 / len(notes)); xs = [x0 + 100 + step * i for i in range(len(notes))]
    pts = ' '.join(f'{x:.1f},{40 + 22 * LV[n]}' for x, n in zip(xs, notes))
    out += f'<polyline points="{pts}" fill="none" stroke="#d9dbea" stroke-width="2"/>'
    for x, n in zip(xs, notes):
        y = 40 + 22 * LV[n]; first = x == xs[0]
        out += f'<circle cx="{x:.1f}" cy="{y}" r="8.5" fill="{C if first else "#fff"}" stroke="{C if first else N}" stroke-width="1.6"/>' + T(round(x, 1), y + 4, n, 10.5, 700, '#fff' if first else N)
    out += T(x0 + 110, 120, name, 17, 700, N, 'PF,serif') + T(x0 + 110, 139, sub, 12, 400, SOFT)
    return out
FIG = (f'<svg viewBox="0 0 690 146" style="width:100%;max-width:640px;height:auto;display:block;margin:0 auto">'
       f'<defs><marker id="ar" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{C}"/></marker></defs>'
       + panel(0, 'tr', 'Trillo · trill', 'starts on the note above', list('DCDCDC'))
       + panel(235, 'mo', 'Mordant · mordent', 'the note, one step down, back', list('CBC'))
       + panel(470, 'tu', 'Cadence · turn', 'above, the note, below, the note', list('DCBC')) + '</svg>')
def _svg(k):   # the engraved bar, inline (vector in the PDF); width set by the page's CSS
    t = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'bars', k + '.svg'), encoding='utf-8').read()
    t = t[t.index('<svg'):]; import re as _re
    return _re.sub(r'<svg ([^>]*?)width="[^"]*" height="[^"]*"', r'<svg \1', t, count=1).replace('<svg ', '<svg role="img" aria-label="Invention No. 1, bar ' + k[3:] + '" ', 1)
TOP = '<div class="top"><span>THE PIANO BUTLER · STYLES THROUGH TIME</span><span>SEASON 1 · BAROQUE</span></div><div class="rule"></div>'
def page(num, k, kick, inner):
    return f'<section class="pg mk" data-k="{k}">{TOP}<div class="body"><div class="fitw"><div class="kick">{kick}</div>{inner}</div></div><div class="foot"><span>{num}</span></div></section>'
def good(text): return f'<div class="secret1" id="good"><span class="sl">Good to know</span><span>{text}</span></div>'
K = 'Styles through time · Baroque · 1'
P1 = page(1, 'B1', K, f'''<h1>The little signs: ornaments</h1><p class="lead" id="lead">Baroque music is full of small signs over the notes. Each one asks for an <b>ornament</b>: a few quick notes around the main note. Here is how to read them, from Bach’s own table.</p><h3 id="h-listen">Listen first</h3><p id="listen">The first bar of Bach’s Invention No. 1 in C, twice: plain, then as Bach marked it. What changes?<span class="sbi" id="clara1"><b>Clara</b>“The second one has extra notes, on the B!”</span></p><h3 id="h-bg">Background</h3><p id="bg">Composers of Bach’s time marked ornaments with little signs, a kind of shorthand. In 1753 C. P. E. Bach, J. S. Bach’s son, called ornaments indispensable: they connect the notes, bring them to life, and give them weight where needed.</p><h3 id="h-c1">Composer: a book for Friedemann</h3><p id="c1">On 22 January 1720, in Köthen, Bach began a little keyboard book for his eldest son, Wilhelm Friedemann, then nine. In it he wrote a table: <i>Explanation of various signs, suggesting how to play certain ornaments nicely</i>. Each sign stands over a note, with the notes to play written out below it. Probably around 1722-23, early versions of his Inventions went into the same book. It is now at Yale University.<span class="sbi" id="clara2"><b>Clara</b>“So Friedemann had the answers right there in his book.”</span></p><div class="bigh" id="table"><div class="hero">{FIG}<p class="hcap">Three signs from Bach’s table, on the note C (coral: the first note)</p></div></div>{good('Bach’s own table starts the trill on the note above, and in 1753 C. P. E. Bach wrote that a trill always begins on the note above. <b>So in Bach, start a trill on the upper note.</b>')}''')
P2 = page(2, 'B1-2', K + ' · continued', f'''<h3 id="h-ex">Worked examples: Invention No. 1 in C, BWV 772</h3><table class="ht" id="ex"><colgroup><col style="width:18%"><col style="width:82%"></colgroup><tbody><tr id="ex1"><td><b>bar 1</b></td><td>Right hand: C D E F D E C, then G C <b>B</b> C, with a short trill sign over the B. The C before it is already the note above, so hold it on into the trill: (C) <b>B C B</b>, then on to C.</td></tr><tr id="ex5"><td><b>bar 5</b></td><td>A dotted C with a mordent sign: <b>C B C</b>, quickly, then hold the C.</td></tr></tbody></table><div class="bars" id="bars"><div id="sc1">{{SC1}}</div><div id="sc5">{{SC5}}</div></div><p class="bcap" id="bcap">Invention No. 1, bars 1 and 5, after the Bach-Gesellschaft edition (1853). The sign and its note in coral.</p><h3 id="h-c2">Composer: Bach, told off</h3><p id="c2">On 14 May 1737 the critic Johann Adolph Scheibe wrote in an unsigned letter in his magazine, <i>Der critische Musicus</i>, about “the most eminent of the music makers”. He meant Bach. One complaint: Bach wrote his ornaments out in full notes. This, with his thick counterpoint, hid the beauty of the music, Scheibe said.<span class="sbi" id="clara3"><b>Clara</b>“So when the notes are written out, I just play them?”</span></p><p id="c2b"><b>The Butler</b> Yes. And where Bach writes a sign, use his table.</p><div class="tn" id="tn"><div class="bh">True or not?</div><p style="margin:4px 0 0"><b>“Bach wrote the famous Minuet in G major (BWV Anh. 114).”</b> Not true. Anna Magdalena Bach copied it into her notebook from a suite by Christian Petzold, a musician the Bach family knew well. For many years it was thought to be Bach’s.</p></div><h3 id="h-own">Say it in your own words</h3><div class="qa" id="own"><p><b>Why does a trill in Bach start on the upper note?</b></p><p class="ans">One short answer: “Because Bach’s own table of 1720 writes it that way, and C. P. E. Bach’s book of 1753 says a trill always begins on the note above. So I begin each trill in my Bach piece on the upper note.”</p></div><div class="tn" id="try"><div class="bh">Try it</div><p style="margin:4px 0 0">Play a trill on C starting on D, slowly, then faster: D C D C D C. Then start it on C, and listen to the difference.</p></div><div data-cat="9" class="plinks"><div><span class="lab ear">Listen</span>Learn › Styles through time › Baroque 1</div><div><span class="lab">See also</span>The piano’s story, episode 1 (Baroque touch) · Musical periods: Baroque</div></div>''')
P2 = P2.replace('{SC1}', _svg('bar1')).replace('{SC5}', _svg('bar5'))
html = HEAD.replace('</head>', CSS + '</head>', 1) + '<body>' + P1 + P2 + TAIL
open(OUT, 'w', encoding='utf-8').write(html); print('wrote', OUT, len(html))
