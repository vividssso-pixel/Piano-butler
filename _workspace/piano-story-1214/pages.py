#!/usr/bin/env python3
"""The piano's story (F8): two held Handbook pages in the Handbook's own look (Library, 14 Dec 2026).
Head (CSS + fonts) and the fit script are taken unchanged from the Handbook's Part VIII source
(src-2026-11-25d.tgz: hr/shape-pilot.pre-rooms.html). Every fact: see SOURCES.md (F1..F20)."""
import sys
HEAD, TAIL, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
N, C = '#26296b', '#e4572e'
ARCH = f'<svg viewBox="0 0 12 14" style="width:7px;height:8.2px;vertical-align:-1px;margin-right:5px"><path d="M1.5 13.5 V6 a4.5 4.5 0 0 1 9 0 V13.5" fill="none" stroke="{C}" stroke-width="1.4"/><line x1="0" y1="13.4" x2="12" y2="13.4" stroke="{C}" stroke-width="1.4"/></svg>'
CSS = f'<style>.body{{position:relative}}.hroom{{position:absolute;right:0;top:1px;font-size:7.5px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:{N};white-space:nowrap}}.mk .tl td:first-child{{white-space:nowrap}}</style>'
def T(x, y, s, size=13, w=400, fill=N, fam='AH,Arial', anchor='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-size="{size}" font-weight="{w}" fill="{fill}">{s}</text>'
def panel(x0, kind):
    # one string (seen from the side) and what the key moves under it
    s = f'<line x1="{x0+20}" y1="58" x2="{x0+180}" y2="58" stroke="{N}" stroke-width="2.4"/>' + T(x0 + 186, 62, 'string', 11, 400, '#5a5d8f', anchor='start')
    if kind == 'h':   # jack with a quill: plucks past the string
        s += f'<rect x="{x0+88}" y="64" width="14" height="66" rx="2" fill="#e9e9f5" stroke="{N}" stroke-width="1.6"/><polygon points="{x0+102},70 {x0+124},62 {x0+102},78" fill="{C}"/>'
        s += f'<path d="M{x0+70} 120 V84" stroke="{C}" stroke-width="2" marker-end="url(#ar)"/>'
        s += T(x0 + 100, 158, 'Harpsichord', 18, 700, N, 'PF,serif') + T(x0 + 100, 178, 'a quill plucks', 13, 400, '#5a5d8f')
    if kind == 'c':   # tangent: pushes up and stays on the string
        s += f'<rect x="{x0+94}" y="59" width="6" height="70" fill="#d9b44a" stroke="{N}" stroke-width="1.2"/>'
        s += f'<path d="M{x0+70} 120 V84" stroke="{C}" stroke-width="2" marker-end="url(#ar)"/>'
        s += T(x0 + 100, 158, 'Clavichord', 18, 700, N, 'PF,serif') + T(x0 + 100, 178, 'a tangent pushes and stays', 13, 400, '#5a5d8f')
    if kind == 'p':   # hammer: strikes and falls back
        s += f'<line x1="{x0+97}" y1="128" x2="{x0+97}" y2="96" stroke="{N}" stroke-width="3"/><rect x="{x0+84}" y="76" width="26" height="22" rx="10" fill="#f6c2ad" stroke="{N}" stroke-width="1.6"/>'
        s += f'<path d="M{x0+128} 84 V118" stroke="{C}" stroke-width="2" marker-end="url(#ar)"/><path d="M{x0+66} 118 V84" stroke="{C}" stroke-width="2" marker-end="url(#ar)"/>'
        s += T(x0 + 100, 158, 'Piano', 18, 700, N, 'PF,serif') + T(x0 + 100, 178, 'a hammer strikes, falls back', 13, 400, '#5a5d8f')
    return s
HERO1 = (f'<svg viewBox="0 0 660 190" style="width:100%;max-width:600px;height:auto;display:block;margin:0 auto">'
         f'<defs><marker id="ar" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{C}"/></marker></defs>'
         + panel(0, 'h') + panel(220, 'c') + panel(440, 'p') + '</svg>')
def bar(y, lo, hi, label, sub, fill):
    X = lambda m: 20 + (m - 21) / (108 - 21) * 540
    return (f'<rect x="{X(lo):.1f}" y="{y}" width="{X(hi) - X(lo):.1f}" height="26" rx="4" fill="{fill}" stroke="{N}" stroke-width="1.2"/>'
            + T(X(lo) + 8, y + 18, label, 14, 700, N, 'PF,serif', 'start') + T(X(hi) + 8, y + 18, sub, 12.5, 400, '#5a5d8f', anchor='start'))
HERO2 = (f'<svg viewBox="0 0 660 150" style="width:100%;max-width:600px;height:auto;display:block;margin:0 auto">'
         + bar(14, 29, 89, '61 keys', 'to about 1790', '#e9e9f5') + bar(56, 21, 105, '85 keys', 'about 1850', '#fde3d8')
         + bar(98, 21, 108, '88 keys', 'today', '#f6c2ad')
         + T(20, 142, '◂ lower', 12, 400, '#5a5d8f', anchor='start') + T(580, 142, 'higher ▸', 12, 400, '#5a5d8f', anchor='end') + '</svg>')
TOP = '<div class="top"><span>THE PIANO BUTLER HANDBOOK</span><span>PART VIII · SHAPE AND STYLE</span></div><div class="rule"></div>'
P1 = f'''<section class="pg mk" data-k="F8">{TOP}<div class="body"><div class="fitw"><div class="kick">Part VIII · Shape and style · 8</div><span class="hroom">{ARCH}The Attic</span><h1>The piano’s story</h1><p class="lead" id="lead">The harpsichord, the clavichord and the piano all have keys and strings. What differs is how a key sets its string sounding. The piano, first made in Florence about 1700, could play soft and loud: its name says so.<span class="sbi" id="clara"><b>Clara</b>“So piano means soft, and forte means loud?”</span></p><div class="secret1" id="remember"><span class="sl">Remember</span><span>The harpsichord plucks, the clavichord pushes, the piano strikes.</span></div><div class="bigh" id="picture"><div class="hero">{HERO1}<p class="hcap">Three ways to sound a string</p></div></div><table class="ht" id="table"><colgroup><col style="width:22%"><col style="width:42%"><col style="width:36%"></colgroup><thead><tr><th>Instrument</th><th>When you press a key</th><th>What you hear</th></tr></thead><tbody><tr id="r-h"><td><b>harpsichord</b></td><td>a quill plucks the string</td><td>little change, soft or hard</td></tr><tr id="r-c"><td><b>clavichord</b></td><td>a brass tangent presses up against the string and stays on it while you hold the key</td><td>very quiet; a little softer or louder</td></tr><tr id="r-p"><td><b>piano</b></td><td>a hammer strikes the string and falls straight back</td><td>soft to loud, from your finger</td></tr></tbody></table><h3 id="h-name">The first piano</h3><p id="name">Bartolomeo Cristofori looked after the harpsichords of the Medici court in Florence. A court musician’s note gives the year he first made it: 1700. In 1711 a writer called it a <i>gravicembalo col piano e forte</i>, a harpsichord with soft and loud: <b>pianoforte</b>, now simply <b>piano</b>. Three of his pianos survive, from 1720, 1722 and 1726.</p></div></div><div class="foot"><span>148</span></div></section>'''
P2 = f'''<section class="pg mk" data-k="F8">{TOP}<div class="body"><div class="fitw"><div class="kick">Part VIII · Shape and style · 8 · continued</div><h3 id="h-grew">How the piano grew</h3><div class="bigh" id="keys"><div class="hero">{HERO2}<p class="hcap">The keyboard grows</p></div></div><table class="ht tl" id="grew"><colgroup><col style="width:24%"><col style="width:76%"></colgroup><thead><tr><th>When</th><th>What changed</th></tr></thead><tbody><tr id="g-knee"><td><b>about 1765</b></td><td>in Germany, a <b>knee lever</b> lifts the dampers (before it, a hand stop)</td></tr><tr id="g-61"><td><b>to about 1790</b></td><td><b>61 keys</b>, five octaves: Mozart’s piano all his life</td></tr><tr id="g-ped"><td><b>after 1810</b></td><td><b>pedals</b> for the feet replace the knee levers</td></tr><tr id="g-esc"><td><b>1821</b></td><td>Erard’s <b>double escapement</b>: the same note repeated fast</td></tr><tr id="g-felt"><td><b>1826</b></td><td>Pape’s <b>felt</b> hammers</td></tr><tr id="g-iron"><td><b>1843</b></td><td>a one-piece <b>iron frame</b> for the grand (Chickering)</td></tr><tr id="g-88"><td><b>by the 1880s</b></td><td><b>88 keys</b>, as today</td></tr></tbody></table><div class="secret1" id="why" style="margin-top:16px"><span class="sl">Why it matters</span><span>Music was written for the piano of its day. Mozart’s had 61 keys, a light touch and knee levers: on today’s piano, keep Mozart light and clear.</span></div><div data-cat="4" class="watch" id="trap"><div class="bh trapst">Trap</div><div class="wr"><span class="x">✗</span><span>Calling the harpsichord an early piano: it plucks; a piano strikes.</span></div></div><div data-cat="9" class="plinks"><div><span class="lab ear">Listen</span>Worked examples, step by step: Read &amp; listen › Shape and style › 8</div><div><span class="lab">See also</span>Musical periods: Baroque to Modern <span class="pref">p.&nbsp;124</span> · The pedals <span class="pref">p.&nbsp;68</span></div></div></div></div><div class="foot"><span>149</span></div></section>'''
html = open(HEAD).read().replace('</head>', CSS + '</head>', 1) + '<body>' + P1 + P2 + open(TAIL).read()
open(OUT, 'w').write(html); print('wrote', OUT, len(html))
