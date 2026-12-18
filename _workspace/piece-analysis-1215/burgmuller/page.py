#!/usr/bin/env python3
"""-> <site>/analysis/burgmuller-arabesque-op100-2.html (HELD). python3 engrave.py; python3 notes.py; python3 page.py <site>"""
import json, os, re, sys, html
from content import *
from score import HEARD
SITE = sys.argv[1]; SLUG = 'burgmuller-arabesque-op100-2'
meta = json.load(open('eng/meta.json')); notes = json.load(open('notes.json'))
defs, sym = [], {}
K = 8.6  # px per staff unit at full width
def line(name, bars, narrow, maxw):
    s = open(f'eng/svg/{name}.svg').read()
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', s)[1].split()]
    s = re.sub(r'<style.*?</style>', '', s, flags=re.S)
    # bar lines: thin/thick strokes of the upper staff, grouped
    xs = sorted({float(m[1]) for m in re.finditer(r'<g class="bl">\s*((?:(?!<g class="(?:bl|nh|st)").)*?)</g>\s*</g>', s, re.S) for m in re.finditer(r'translate\(([-\d.]+), [-\d.]+\)">\s*<rect', m[1])})
    cl = []
    for x in xs:
        if cl and x - cl[-1][1] < 2.2: cl[-1][1] = x
        else: cl.append([x, x])
    heads = {int(m[1]): None for m in re.finditer(r'id="h(\d+)"', s)}
    n = len(bars); right = cl[-n:]; assert len(cl) in (n, n + 1), (name, cl)
    left0 = cl[0][1] + .4 if len(cl) == n + 1 else (6.6 if bars[0] == 1 else 3.6)
    edges = [left0] + [c[0] for c in right]
    B = [[b, round(100 * (edges[i] - vb[0]) / vb[2], 2), round(100 * (edges[i + 1] - edges[i]) / vb[2], 2)] for i, b in enumerate(bars)]
    def glyph(m):
        d = m[2]
        if len(d) < 60: return m[0]
        k = sym.setdefault(d, f'g{len(sym)}')
        return f'<use href="#{k}" {m[1].strip()} fill="currentColor"/>'
    s = re.sub(r'<path ([^>]*?)d="([^"]+)" fill="currentColor"\s*/>', glyph, s)
    s = re.sub(r'<g (?:id="h(\d+)" class="nh"|class="nh" id="h(\d+)")>', lambda m: f'<g class="nh" data-h="{m[1] or m[2]}">', s); assert 'id="h' not in s
    s = re.sub(r'width="[^"]+mm" height="[^"]+mm" ', 'aria-hidden="true" ', s, count=1).replace('xmlns:xlink="http://www.w3.org/1999/xlink" version="1.2" ', '')
    s = re.sub(r'\.(\d{3})\d+', r'.\1', s); s = re.sub(r' ry="0.000"| x="0.000"', '', s); s = re.sub(r'\s*\n\s*', '', s)
    return dict(svg=s, w=round(100 * vb[2] / maxw, 1), bars=B), vb[2]
L = []
allw = {}
for P in PIECES:
    for w in 'wn': allw[P['id'], w] = [(n, b, float(re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+)', open(f'eng/svg/{n}.svg').read())[1])) for n, b in meta[P['id'] + '-' + w]]
MW = max(x[2] for (p, w), v in allw.items() for x in v if w == 'w'); MN = max(x[2] for (p, w), v in allw.items() for x in v if w == 'n')
# wide: one scale for all pieces except piece 1 (six bars), which sets the width
MW2 = sorted({round(x[2], 2) for (p, w), v in allw.items() for x in v if w == 'w'})[-2]
for P in PIECES:
    L.append(dict(wide=[line(n, b, 0, MW if P['id'] == 'p1' else MW2 * 1.02)[0] for n, b, _ in allw[P['id'], 'w']], narrow=[line(n, b, 1, MN)[0] for n, b, _ in allw[P['id'], 'n']]))
for x in L:
    for y in x['wide'] + x['narrow']: y['w'] = min(100, y['w'])
pieceOf = {b: i for i, P in enumerate(PIECES) for b in range(P['bars'][0], P['bars'][1] + 1)}
JN = [[6, 7], [11, 12], [15, 16], [19, 20], [23, 24], [26, 28], [31, 32]]
J, joins = [], {}
for i, P in enumerate(PIECES):
    J.append([list(range(P['bars'][0], P['bars'][1] + 1)), str(i + 1), f'Piece {i + 1}: {P["t"]} (bars {P["bars"][0]}-{P["bars"][1]})', i])
    if i < 7:
        J.append([JN[i], f'{i + 1}+{i + 2}', f'Join {i + 1} and {i + 2}: bars {JN[i][0]} and {JN[i][1]}', f'j{i}']); ln, wd = line(f'j{i}', JN[i], 0, 1); ln['w'] = 100; joins[f'j{i}'] = [ln]
D = dict(notes=notes, bpm=152, slow=.6, stretch={'18': [1.08, 1.18], '19': [1.35, 1.6], '33': [1.9, 1.9]}, lines=L, pieces=[P['bars'] for P in PIECES], titles=[P['t'] for P in PIECES], pieceOf=pieceOf, heard=HEARD, phrases=J, joins=joins)
q = 60 / 152
def secs(bars, rate=1): return sum((D['stretch'].get(str(b), [1, 1])[0] + D['stretch'].get(str(b), [1, 1])[1]) * q for b in bars) / rate
fmt = lambda s: f'{int(round(s)) // 60}:{int(round(s)) % 60:02d}'
E = html.escape
SC = {'A': 'A', 'A′': 'A', 'B': 'B', 'Coda': 'C'}
tmap = ''
for sec, ps in (('A', [0, 1]), ('B', [2, 3]), ('A′', [4, 5]), ('Coda', [6, 7])):
    tmap += f'<div class="tsec {SC[sec]}" style="flex:{len(ps)}"><b>{sec}</b><div>' + ''.join(f'<button class="pb" data-p="{p}" aria-label="Go to piece {p+1}: {E(PIECES[p]["t"])}">{p+1}</button>' for p in ps) + '</div></div>'
def cell(x, r, a, b, c, t, extra='', tag='div'): return f'<{tag} class="{c}" style="grid-row:{r};grid-column:{a+1}/{b+1}" {extra}>{t}</{tag}>'
# the whole, in the order you hear it
spans, i = [], 0
while i < len(HEARD):
    j = i
    while j + 1 < len(HEARD) and pieceOf[HEARD[j + 1]] == pieceOf[HEARD[i]] and HEARD[j + 1] > HEARD[j]: j += 1
    spans.append((i, j + 1, pieceOf[HEARD[i]])); i = j + 1
secsp = [(0, 10, 'A', 'A'), (10, 18, 'A', 'A again'), (18, 26, 'B', 'B'), (26, 34, 'A', 'A′'), (34, 42, 'B', 'B again'), (42, 49, 'A', 'A′'), (49, 55, 'C', 'Coda')]
assert HEARD[10] == 3 and HEARD[18] == 12 and HEARD[26] == 20 and HEARD[34] == 12 and HEARD[42] == 20 and HEARD[49] == 28, HEARD
keys = [(0, 6, 'm', 'A minor'), (6, 10, 'M', 'C major'), (10, 14, 'm', 'A min.'), (14, 18, 'M', 'C major'), (18, 55, 'm', 'A minor')]
assert HEARD[6] == 7 and HEARD[14] == 7
W2 = ''.join(cell(0, 1, a, b, 'ws ' + c, t) for a, b, c, t in secsp) + ''.join(cell(0, 2, a, b, 'wp', p + 1, f'data-s="{a}" data-e="{b}" aria-label="Play from piece {p+1}"', 'button') for a, b, p in spans)
W2 += ''.join(cell(0, 3, a, b, 'wk ' + c, t) for a, b, c, t in keys)
W2 += ''.join(cell(0, 4, a, min(55, a + 6), 'wb', HEARD[a]) for a in (0, 2, 6, 10, 14, 18, 22, 26, 30, 34, 38, 42, 46, 49, 53))
W2 += cell(0, 5, 0, 10, 'wm', 'p, light') + cell(0, 5, 18, 26, 'wm', 'f, loud') + cell(0, 5, 26, 34, 'wm', 'p, dolce') + cell(0, 5, 34, 42, 'wm', 'f, loud') + cell(0, 5, 42, 49, 'wm', 'p, dolce') + cell(0, 5, 49, 55, 'wm', 'top note')
chips = lambda ts: ''.join(f'<button class="chip" data-t="{t}">{T[t][0]}</button>' for t in ts)
pieces = ''
for i, P in enumerate(PIECES):
    a, b = P['bars']
    pieces += f'''<section class="piece" id="piece{i+1}" data-p="{i}"><h3><span class="pn {SC[P['sec']]}">{i+1}</span> {E(P['t'])} <small>bars {a}-{b} · {P['sec']}</small></h3>
<p>{E(P['line'])}</p><div class="score"></div><div class="row"><button class="btn listen">▶ Listen ({secs(range(a,b+1)):.0f} s)</button><button class="btn ghost slow">Slow</button></div>
<div class="roll"></div><div class="words">{''.join(f'<p>{w}</p>' for w in P['words'])}</div><details><summary>More detail</summary><p>{P['more']}</p></details><div>{chips(P['terms'])}</div>
<p class="links"><a href="#rhythm">↑ Rhythm: how to count it</a> · <a class="toprac" data-p="{[x[1] for x in J].index(str(i+1))}" href="#practise">Practise this piece →</a></p></section>'''
know = ''.join(f'<div class="know"><h4>{i+1}. {t}</h4>{"".join(f"<p>{x}</p>" for x in ps)}<details><summary>More detail</summary><p>{E(m)}</p></details></div>' for i, (t, ps, m) in enumerate(KNOW))
def grid(bar, title, say, text):
    R, Lh = [''] * 8, [''] * 8
    for n in notes:
        if n[0] != bar: continue
        row, c = (Lh, 'l') if n[4] else (R, 'r'); k0 = int(n[1] * 4); k1 = int((n[1] + n[2]) * 4)
        for k in range(k0, k1): row[k] = c if k == k0 else c + ' hold'
    h = '<div class="gr"><span></span>' + ''.join(f'<div class="gc c {"big" if k in (0,4) else ""}" data-c="{k}">{x}</div>' for k, x in enumerate(say)) + '</div>'
    h += '<div class="gr"><span>right</span>' + ''.join(f'<div class="gc {c}" data-c="{k}"></div>' for k, c in enumerate(R)) + '</div><div class="gr"><span>left</span>' + ''.join(f'<div class="gc {c}" data-c="{k}"></div>' for k, c in enumerate(Lh)) + '</div>'
    return f'<div class="grid" data-bar="{bar}"><h4>{title} <small style="font-weight:500;color:var(--soft)">· bar {bar}</small></h4>{text}{h}<div class="row"><button class="btn gplay" data-r="0.4">▶ Slow</button><button class="btn ghost gplay" data-r="1">▶ As written</button></div></div>'
ALL = ['1', 'e', '+', 'a', '2', 'e', '+', 'a']
rh = grid(3, 'The run', ALL, '<p>Four quick notes fill beat 1. The landing note is on beat 2. Then rest.</p>') + grid(7, 'The answer', ['1', '', '+', '', '2', '', '+', ''], '<p>The right hand waits on beat 1. It comes in on “and”.</p>') + grid(12, 'Long note, quick run', ALL, '<p>The right hand holds for one and a half beats, then plays a short note on the last “and”. The left hand runs.</p>')
cards = ''.join(f'<div class="card" id="t-{k}"><h4>{n}</h4><p>{E(p) if "&" not in p else p}</p><p class="where"><b>In this piece:</b> {E(w)}</p>' + (f'<button class="btn ghost hear" data-a="{h[0]}" data-z="{h[1]}">▶ Hear it in the piece</button>' if h else '') + '</div>' for k, (n, p, w, h) in T.items())
TITLE = 'Burgmüller: L’arabesque, Op. 100 No. 2 — analysis, piece by piece, with score and sound'
DESC = 'Burgmüller’s L’arabesque in eight small pieces: our own score, lit as it plays, plain words, how to count it, the whole map, and practice phrase by phrase.'
total = secs(HEARD)
body = f'''<main><p class="kick">Piece analysis</p><h1>L’arabesque</h1><p class="sub">Friedrich Burgmüller (1806-1874) · No. 2 of 25 easy studies, Op. 100 · printed in 1851</p>
<div class="tmap" role="group" aria-label="The whole piece in eight small pieces">{tmap}</div>
<p>This is the whole piece. We’ll go through it piece by piece, then put it back together.</p>
<div class="row"><button class="btn" id="listenFirst">▶ Listen first ({fmt(total)})</button></div><p class="legend">Watch the numbers: the one that lights is the piece you hear.</p>
<h2 id="know">Know your piece</h2>{know}
<h2 id="rhythm">Rhythm: how to count it</h2><p>The piece is in {W('twofour','2/4')}: two beats in every bar.</p><p>Slowly, count every small part: <b>1 e + a 2 e + a</b>. At speed, just feel <b>1</b> and <b>2</b>. (Say “and” for +.)</p>
<p class="legend"><span class="sw" style="background:#f6b9a6"></span>right hand <span class="sw" style="background:#9a9dc9"></span>left hand. Stripes: hold the note. Two clicks come first.</p>{rh}
<h2 id="pieces">Piece by piece</h2><p>Eight small pieces, in order. Tap a bar on the score to play from there.</p><p class="legend">In the picture under each score: <span class="sw" style="background:#f3a58e"></span>right hand <span class="sw" style="background:#9a9dc9"></span>left hand. Higher notes sit higher. Longer notes are longer.</p>{pieces}
<h2 id="whole">The whole piece</h2><p>Here it is in the order you hear it. The score has 33 bars, but you hear {len(HEARD)}. Bars 3-9 and bars 12-26 are played twice, each time with a new ending.</p>
<div class="whole" tabindex="0" aria-label="Map of the whole piece"><div class="wgrid">{W2}</div></div>
<p class="legend">Row 1: the parts. Row 2: the eight pieces (tap one to hear from there). Row 3: the key. Small numbers: bar numbers in the score. On a phone, the map slides sideways.</p>
<div class="row"><button class="btn" id="playWhole">▶ Play the whole piece ({fmt(total)})</button><span class="home" id="home" aria-live="polite"></span></div>
<p class="legend">Now playing: <b id="followT"></b></p><div class="score" id="follow"></div>
<p class="bigline">What the whole shows: one tiny run builds everything. The right hand has it, then the left hand, and at the end both hands play it together.</p>
<h2 id="practise">Practise it</h2><section id="prac"></section></main>'''
prac = f'''<p>The same eight pieces, one at a time. A number like 1+2 is a join: the last bar of one piece and the first bar of the next.</p>
<div class="ptabs">{''.join(f'<button class="btn ghost ptab{" join" if "+" in p[1] else ""}">{p[1]}</button>' for p in J)}</div><h3 id="pTitle"></h3><div class="score" id="pScore"></div>
<div class="kb" id="kb" role="img" aria-label="Piano keys: they light as the notes sound"></div><div class="roll" id="pRoll"></div>
<div class="row"><button class="btn" id="pPlay">▶ Play</button><button class="btn ghost" id="pLoop" aria-pressed="false">Loop</button><button class="btn ghost sel" id="pClick" aria-pressed="true">Clicks</button></div>
<div class="row ctl"><span>Hands</span><button class="btn ghost sel" data-hand="b" aria-pressed="true">Both</button><button class="btn ghost" data-hand="0" aria-pressed="false">Right</button><button class="btn ghost" data-hand="1" aria-pressed="false">Left</button></div>
<div class="row ctl"><span>Speed</span><button class="btn ghost sel" data-rate="0.5" aria-pressed="true">76</button><button class="btn ghost" data-rate="0.7" aria-pressed="false">106</button><button class="btn ghost" data-rate="0.85" aria-pressed="false">129</button><button class="btn ghost" data-rate="1" aria-pressed="false">152</button></div>
<p class="legend">The speed is beats in a minute. 152 is the speed printed in the score.</p>
<h4>Three in a row</h4><p>Play it on your piano. Tap a circle each time it goes well. A slip? Start the row again.</p><div class="row dots"><button class="dot" aria-label="Good, 1"></button><button class="dot" aria-label="Good, 2"></button><button class="dot" aria-label="Good, 3"></button><button class="btn ghost" id="pReset">Start again</button></div><p class="msg" id="starmsg"></p>
<div class="parent"><b>For parents:</b> pick one piece, set the speed to 76, and press Play together. Three good tries earn a star (kept on this device).</div>'''
body = body.replace('<section id="prac"></section></main>', '</h2>').replace('<h2 id="practise">Practise it</h2></h2>', f'<section id="practise"><h2>Practise it</h2>{prac}</section>')
body += f'''<h2 id="words">Every word</h2><div class="cards">{cards}</div><h2 id="check">Check yourself</h2>{''.join(f'<details class="know"><summary>{E(a)}</summary><p>{E(b)}</p></details>' for a, b in CHECK)}
<details class="know"><summary>About the score and the sound</summary><p>We typed every note from the first edition, then two readers compared every bar with the two old editions. The engraving, the fingering (his own, from 1851) and the bar numbers are laid out by us; both endings are counted, so the last bar is 33. The sound plays this same score with sampled piano notes. The score prints very short marks on the left hand only in bars 1 and 2; we keep the left hand short and light after that too.</p></details>
<div class="src"><b>Sources</b><ul>{''.join(f'<li>{x}</li>' for x in SOURCES)}</ul><p>© 2026 Piano Butler. All rights reserved.</p></div></main>'''
for t in set(re.findall(r'data-t="(\w+)"', body)): assert t in T, t
defs = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + ''.join(f'<path id="{k}" d="{d}"/>' for d, k in sym.items()) + '</defs></svg>'
head = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{TITLE} | Piano Butler</title><meta name="description" content="{DESC}"><link rel="canonical" href="https://thepianobutler.com/analysis/{SLUG}.html"><meta property="og:title" content="{TITLE}"><meta property="og:description" content="{DESC}"><meta property="og:type" content="article"><meta property="og:site_name" content="Piano Butler">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){{try{{p=p||{{}};p.page='{SLUG}';p.held=true;gtag('event',n,p)}}catch(e){{}}}}</script><style>{open('page.css').read()}</style></head><body>'''
out = head + defs + body + '<script>var D=' + json.dumps(D, separators=(',', ':'), ensure_ascii=False).replace('</', '<\\/') + ';</script><script>' + open('page.js').read() + '</script></body></html>\n'
vis = re.sub(r'<script.*?</script>|<style.*?</style>', '', out, flags=re.S)
for bad in ('TODO', 'Director', 'her yes', 'pending', 'AMEB', 'ABRSM', 'Trinity', ' exam', 'Grade', 'Series 19', '&amp;amp;'): assert bad not in vis, bad
os.makedirs(SITE + '/analysis', exist_ok=True); open(f'{SITE}/analysis/{SLUG}.html', 'w').write(out); print(len(out), 'total', total, 'glyphs', len(sym))
