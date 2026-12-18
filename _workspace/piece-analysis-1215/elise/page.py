#!/usr/bin/env python3
"""-> <site>/analysis/beethoven-fur-elise.html (HELD). python3 engrave.py; python3 notes.py; python3 page.py <site>"""
import json, os, re, sys, html
from content import *
from score import *
from engrave import P as PP_, JOINS, B
SITE = sys.argv[1]; SLUG = 'beethoven-fur-elise'; BPM = 126
meta = json.load(open('eng/meta.json')); notes = json.load(open('notes.json')); sym = {}
for x, y in zip(PIECES, PP_): x.update(id=y[0], show=B(y[1], y[2]), sec=y[3])
for x in PIECES: x['play'] = [b for b in x['show'] if b not in (8, 22)]
assert len(PIECES) == 18 and sum((x['show'] for x in PIECES), []) == ORDER
lab = lambda b: LABEL[b] or '1'
for x in PIECES: x['span'] = (('pickup, ' if x['show'][0] == 0 else '') + f"bars {lab(x['show'][1] if x['show'][0] == 0 else x['show'][0])}-{lab(x['show'][-1])}")
same = sum(S[b] is S.get(b) and (S[b][0].replace('{', '').replace('}', '').replace('(', '').replace(')', '') == S[b - k][0].replace('{', '').replace('}', '').replace('(', '').replace(')', '')) for k, r in ((37, range(38, 59)), (81, range(82, 103))) for b in r if b - k not in (8, 14, 22))
vb = lambda n: [float(x) for x in re.search(r'viewBox="([^"]+)"', open(f'eng/svg/{n}.svg').read())[1].split()]
def line(name, bars, maxw):
    s = open(f'eng/svg/{name}.svg').read(); v = vb(name); s = re.sub(r'<style.*?</style>', '', s, flags=re.S)
    xs = sorted({float(m[1]) for m in re.finditer(r'<g class="bl">\s*((?:(?!<g class="(?:bl|nh|st)").)*?)</g>\s*</g>', s, re.S) for m in re.finditer(r'translate\(([-\d.]+), [-\d.]+\)">\s*<rect', m[1])})
    cl = []
    for x in xs:
        if cl and x - cl[-1][1] < 2.2: cl[-1][1] = x
        else: cl.append([x, x])
    n = len(bars); right = cl[-n:]; assert len(cl) in (n, n + 1), (name, cl, n)
    left0 = cl[0][1] + .4 if len(cl) == n + 1 else (6.4 if bars[0] == 0 else 3.6)
    edges = [left0] + [c[0] for c in right]
    Bx = [[b, round(100 * (edges[i] - v[0]) / v[2], 2), round(100 * (edges[i + 1] - edges[i]) / v[2], 2)] for i, b in enumerate(bars)]
    def glyph(m):
        d = m[2]
        if len(d) < 60: return m[0]
        return f'<use href="#{sym.setdefault(d, f"g{len(sym)}")}" {m[1].strip()} fill="currentColor"/>'
    s = re.sub(r'<path ([^>]*?)d="([^"]+)" fill="currentColor"\s*/>', glyph, s)
    s = re.sub(r'<g (?:id="h(\d+)" class="nh"|class="nh" id="h(\d+)")>', lambda m: f'<g class="nh" data-h="{m[1] or m[2]}">', s); assert 'id="h' not in s
    s = re.sub(r'width="[^"]+mm" height="[^"]+mm" ', 'aria-hidden="true" ', s, count=1).replace('xmlns:xlink="http://www.w3.org/1999/xlink" version="1.2" ', '')
    s = re.sub(r'(scale\([^)]*\))|\.(\d{3})\d+', lambda m: m[1] or '.' + m[2], s); s = re.sub(r' ry="0.000"| x="0.000"', '', s); s = re.sub(r'\s*\n\s*', '', s)
    return dict(svg=s, w=min(100, round(100 * v[2] / maxw, 1)), bars=Bx)
MX = {k: max(vb(n)[2] for p in PIECES for n, _ in meta[f"{p['id']}-{k}"]) for k in 'wn'}
L = [dict(wide=[line(n, b, MX['w']) for n, b in meta[p['id'] + '-w']], narrow=[line(n, b, MX['n']) for n, b in meta[p['id'] + '-n']]) for p in PIECES]
pieceOf = {b: i for i, p in enumerate(PIECES) for b in p['show']}
J, joins = [], {}
for i, p in enumerate(PIECES):
    J.append([p['play'], str(i + 1), f'Piece {i+1}: {p["t"]} ({p["span"]})', i, p['sec']])
    if i < 17: J.append([JOINS[i], f'{i+1}+{i+2}', f'Join {i+1} and {i+2}: bars {" and ".join(lab(b) for b in JOINS[i]) if len(JOINS[i]) < 3 else lab(JOINS[i][0]) + "-" + lab(JOINS[i][-1])}', f'j{i}', p['sec']]); joins[f'j{i}'] = [line(f'j{i}', JOINS[i], 46)]
D = dict(notes=notes, bpm=BPM, slow=.6, len={str(b): BL[b] for b in ORDER}, label={str(b): LABEL[b] for b in ORDER}, stretch={'37': [1.03, 1.08, 1.16], '75': [1, 1.06, 1.12], '76': [1.12, 1.15, 1.2], '81': [1, 1.05, 1.12], '102': [1.05, 1.12, 1.25], '103': [1.8, 1]},
 lines=L, show=[p['show'] for p in PIECES], play=[p['play'] for p in PIECES], titles=[p['t'] for p in PIECES], pieceOf=pieceOf, heard=HEARD, phrases=J, joins=joins)
q = 60 / BPM
secs = lambda bars: sum(sum(D['stretch'].get(str(b), [1] * BL[b])[:BL[b]]) * q for b in bars)
fmt = lambda s: f'{int(round(s)) // 60}:{int(round(s)) % 60:02d}'; E = html.escape
runs = []; 
for i, p in enumerate(PIECES):
    if runs and runs[-1][0] == p['sec']: runs[-1][1].append(i)
    else: runs.append([p['sec'], [i]])
assert ''.join(r[0] for r in runs) == 'ABACA'
tmap = ''.join(f'<div class="tsec {s}" style="flex:{len(ps)}"><b>{s}</b><div>' + ''.join(f'<button class="pb" data-p="{p}" aria-label="Go to piece {p+1}: {E(PIECES[p]["t"])}">{p+1}</button>' for p in ps) + '</div></div>' for s, ps in runs)
def cell(r, a, b, c, t, extra='', tag='div'): return f'<{tag} class="{c}" style="grid-row:{r};grid-column:{a+1}/{b+1}" {extra}>{t}</{tag}>'
spans, i = [], 0
while i < len(HEARD):
    j = i
    while j + 1 < len(HEARD) and pieceOf[HEARD[j + 1]] == pieceOf[HEARD[i]] and ORDER.index(HEARD[j + 1]) > ORDER.index(HEARD[j]): j += 1
    spans.append((i, j + 1, pieceOf[HEARD[i]])); i = j + 1
hi = {b: max(k for k, x in enumerate(HEARD) if x == b) for b in ORDER}; NH = len(HEARD)
secsp = [(0, hi[23], 'A', 'A'), (hi[23], hi[38], 'B', 'B'), (hi[38], hi[59], 'A', 'A'), (hi[59], hi[82], 'C', 'C'), (hi[82], NH, 'A', 'A')]
f9 = HEARD.index(9)
keys = [(0, f9, 'm', 'A minor')] + [(a, a + 2, 'M', 'C') for a in (f9, hi[9])] + [(f9 + 2, hi[9], 'm', 'A minor'), (hi[11], hi[23], 'm', 'A minor'), (hi[23], hi[29], 'M', 'F'), (hi[29], hi[34], 'M', 'C'), (hi[34], hi[46], 'm', 'A minor'), (hi[46], hi[48], 'M', 'C'), (hi[48], hi[90], 'm', 'A minor'), (hi[90], hi[92], 'M', 'C'), (hi[92], NH, 'm', 'A minor')]
W2 = ''.join(cell(1, a, b, 'ws ' + c, t) for a, b, c, t in secsp) + ''.join(cell(2, a, b, 'wp', p + 1, f'data-s="{a}" data-e="{b}" aria-label="Play from piece {p+1}"', 'button') for a, b, p in spans)
W2 += ''.join(cell(3, a, b, 'wk ' + c, t) for a, b, c, t in keys) + ''.join(cell(4, a, b, 'wb', lab(HEARD[a])) for a, b, _ in spans)
chips = lambda ts: ''.join(f'<button class="chip" data-t="{t}">{T[t][0]}</button>' for t in ts)
names = [x[1] for x in J]; pieces = ''
for i, p in enumerate(PIECES):
    pieces += f'''<section class="piece" id="piece{i+1}" data-p="{i}"><h3><span class="pn {p['sec']}">{i+1}</span> {E(p['t'])} <small>{p['span']} · {p['sec']}</small></h3>
<p>{E(p['line'])}</p><div class="score"></div><div class="row"><button class="btn listen">▶ Listen ({secs(p['play']):.0f} s)</button><button class="btn ghost slow">Slow</button></div>
<div class="roll"></div><div class="words">{''.join(f'<p>{w}</p>' for w in p['words'])}</div><details><summary>More detail</summary><p>{p['more']}</p></details><div>{chips(p['terms'])}</div>
<p class="links"><a href="#rhythm">↑ Rhythm: how to count it</a> · <a class="toprac" data-p="{names.index(str(i+1))}" href="#pTitle">Practise this piece →</a></p></section>'''
know = ''.join(f'<div class="know"><h4>{i+1}. {t}</h4>{"".join(f"<p>{x}</p>" for x in ps)}<details><summary>More detail</summary><p>{E(m)}</p></details></div>' for i, (t, ps, m) in enumerate(KNOW))
def grid(bar, title, say, text):
    n = len(say); R = [[''] * n, [''] * n]
    for x in notes:
        if x[0] != bar or x[7] == 3: continue
        k0 = round(x[1] * n / 3); k1 = max(k0 + 1, round((x[1] + x[2]) * n / 3)); c = 'l' if x[4] else 'r'
        for k in range(k0, min(n, k1)): R[x[4]][k] = c if k == k0 else c + ' hold'
    g = f'style="grid-template-columns:34px repeat({n},1fr)"'
    h = f'<div class="gr" {g}><span></span>' + ''.join(f'<div class="gc c {"big" if x.isdigit() else ""}" data-c="{k}">{x}</div>' for k, x in enumerate(say)) + '</div>'
    for nm, r in zip(('right', 'left'), R): h += f'<div class="gr" {g}><span>{nm}</span>' + ''.join(f'<div class="gc {c}" data-c="{k}"></div>' for k, c in enumerate(r)) + '</div>'
    return f'<div class="grid" data-bar="{bar}" data-n="{n}"><h4>{title} <small style="font-weight:500;color:var(--soft)">· bar {bar}</small></h4>{text}{h}<div class="row"><button class="btn gplay" data-r="0.45">▶ Slow</button><button class="btn ghost gplay" data-r="1">▶ As we play it</button></div></div>'
six = ['1', '+', '2', '+', '3', '+']
rh = grid(1, 'The rocking notes', six, '<p>Two notes in every beat. Six in the bar, all even.</p>') + grid(2, 'The hands take turns', six, '<p>Both hands play on 1. The left hand goes on alone. The right hand comes back on the “and” after 2.</p>') + \
 grid(30, 'The quick notes', ['1', 'e', '+', 'a', '2', 'e', '+', 'a', '3', 'e', '+', 'a'], '<p>Four notes in every beat. Say “one-ee-and-a”. The beat does not get faster!</p>') + grid(77, 'Three in a beat', ['1', '+', 'a', '2', '+', 'a', '3', '+', 'a'], '<p>Triplets: three even notes in every beat. Say “one-and-a”.</p>')
cards = ''.join(f'<div class="card" id="t-{k}"><h4>{n}</h4><p>{E(p)}</p><p class="where"><b>In this piece:</b> {E(w)}</p>' + (f'<button class="btn ghost hear" data-b="{",".join(str(b) for b in B(*h) if b not in (8, 22))}">▶ Hear it in the piece</button>' if h else '') + '</div>' for k, (n, p, w, h) in T.items())
TITLE = 'Beethoven: Für Elise — analysis, piece by piece, with score and sound'
DESC = 'Für Elise in eighteen small pieces: our own score, lit as it plays, plain words, how to count it, the whole A B A C A map, and practice phrase by phrase.'
total = secs(HEARD)
tabs = ''
for s, ps in runs: tabs += f'<div class="tabrow"><b class="tl {s}">{s}</b>' + ''.join(f'<button class="btn ghost ptab{" join" if "+" in x[1] else ""}" data-i="{k}">{x[1]}</button>' for k, x in enumerate(J) if int(x[1].split('+')[0]) - 1 in ps) + '</div>'
prac = f'''<p>The same eighteen pieces, one at a time. A number like 1+2 is a join: the end of one piece and the start of the next.</p><p class="legend">Pieces 10-12 and 16-18 are the first tune again. Know pieces 1-5, and you know them too.</p>
<div class="ptabs">{tabs}</div><h3 id="pTitle"></h3><div class="score" id="pScore"></div>
<div class="kb" id="kb" role="img" aria-label="Piano keys: they light as the notes sound"></div><div class="roll" id="pRoll"></div>
<div class="row"><button class="btn" id="pPlay">▶ Play</button><button class="btn ghost" id="pLoop" aria-pressed="false">Loop</button><button class="btn ghost sel" id="pClick" aria-pressed="true">Clicks</button></div>
<div class="row ctl"><span>Hands</span><button class="btn ghost sel" data-hand="b" aria-pressed="true">Both</button><button class="btn ghost" data-hand="0" aria-pressed="false">Right</button><button class="btn ghost" data-hand="1" aria-pressed="false">Left</button></div>
<div class="row ctl"><span>Speed</span>{''.join(f'<button class="btn ghost{" sel" if r == .5 else ""}" data-rate="{r}" aria-pressed="{str(r == .5).lower()}">{round(BPM * r)}</button>' for r in (.35, .5, .7, .85, 1))}</div>
<p class="msg" id="pHint" style="min-height:0"></p><p class="legend">The speed is quaver beats in a minute. 126 is the speed of “Listen”. It is our choice: the score gives no number.</p>
<h4>Three in a row</h4><p>Play it on your piano. Tap a circle each time it goes well. A slip? Start the row again.</p><div class="row dots"><button class="dot" aria-label="Good, 1"></button><button class="dot" aria-label="Good, 2"></button><button class="dot" aria-label="Good, 3"></button><button class="btn ghost" id="pReset">Start again</button></div><p class="msg" id="starmsg"></p>
<div class="parent"><b>For parents:</b> pick one piece, set the speed to 63, and press Play together. Three good tries earn a star (kept on this device).</div>'''
body = f'''<main><p class="kick">Piece analysis</p><h1>Für Elise</h1><p class="sub">Ludwig van Beethoven (1770-1827) · Bagatelle in A minor, WoO 59 · written around 1810, printed in 1867</p>
<div class="tmap" role="group" aria-label="The whole piece in eighteen small pieces">{tmap}</div>
<p>This is the whole piece. We’ll go through it piece by piece, then put it back together.</p>
<div class="row"><button class="btn" id="listenFirst">▶ Listen first ({fmt(total)})</button></div><p class="legend">Watch the numbers: the one that lights is the piece you hear.</p>
<h2 id="know">Know your piece</h2>{know}
<h2 id="rhythm">Rhythm: how to count it</h2><p>The piece is in {W('threeeight','3/8')}: three {W('beat','beats')} in every {W('bar','bar')}.</p><p>Slowly, count <b>1 + 2 + 3 +</b>. At speed, just feel <b>1 2 3</b>. (Say “and” for +.)</p>
<p class="legend"><span class="sw" style="background:#f6b9a6"></span>right hand <span class="sw" style="background:#9a9dc9"></span>left hand. Stripes: hold the note. Three clicks come first.</p>{rh}
<h2 id="pieces">Piece by piece</h2><p>Eighteen small pieces, in order. Tap a bar on the score to play from there.</p><p class="legend">In the picture under each score: <span class="sw" style="background:#f3a58e"></span>right hand <span class="sw" style="background:#9a9dc9"></span>left hand. Higher notes sit higher. Longer notes are longer. On the score, the notes you hear turn orange. On a phone, long pictures slide sideways.</p>{pieces}
<h2 id="whole">The whole piece</h2><p>Here it is in the order you hear it. The score has 103 bars. With the repeats you hear bars 1-7 and bars 9-21 twice.</p>
<div class="whole" tabindex="0" aria-label="Map of the whole piece"><div class="wgrid">{W2}</div></div>
<p class="legend">Row 1: the parts. Row 2: the pieces (tap one to hear from there). Row 3: the key. Small numbers: bar numbers in the score. On a phone, the map slides sideways.</p>
<div class="row"><button class="btn" id="playWhole">▶ Play the whole piece ({fmt(total)})</button><span class="home" id="home" aria-live="polite"></span></div>
<p class="legend">Now playing: <b id="followT"></b></p><div class="score" id="follow"></div>
<p class="bigline">What the whole shows: the music goes away twice, once to a bright place and once to a dark one. The first time, E and D♯ lead it home. The second time, a long run down leads it home.</p>
<section id="practise"><h2>Practise it</h2>{prac}</section>
<h2 id="words">Every word</h2><div class="cards">{cards}</div><h2 id="check">Check yourself</h2>{''.join(f'<details class="know"><summary>{E(a)}</summary><p>{E(b)}</p></details>' for a, b in CHECK)}
<details class="know"><summary>About the score and the sound</summary><p>We engraved the score ourselves. We compared every bar twice: once with the 1888 edition, and once, from the last bar back to the first, with the first edition of 1867. Bars are numbered as in modern scholarly editions: both endings of bar 8 are called 8, and both endings of bar 22 are called 22. The pedal marks are the ones printed in the old editions; a few bars have none, although the same music has them elsewhere. Our sound uses the pedal in those bars too. The sound plays this same score with sampled piano notes.</p></details>
<div class="src"><b>Sources</b><ul>{''.join(f'<li>{x}</li>' for x in SOURCES)}</ul><p>© 2026 Piano Butler. All rights reserved.</p></div></main><div id="sheet" role="dialog" aria-live="polite" aria-label="What this word means" hidden><button class="btn ghost" id="sheetX" aria-label="Close">✕</button><div id="sheetC"></div></div>'''
for t in set(re.findall(r'data-t="(\w+)"', body)): assert t in T, t
defs = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + ''.join(f'<path id="{k}" d="{d}"/>' for d, k in sym.items()) + '</defs></svg>'
head = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{TITLE} | Piano Butler</title><meta name="description" content="{DESC}"><link rel="canonical" href="https://thepianobutler.com/analysis/{SLUG}.html"><meta property="og:title" content="{TITLE}"><meta property="og:description" content="{DESC}"><meta property="og:type" content="article"><meta property="og:site_name" content="Piano Butler">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){{try{{p=p||{{}};p.page='{SLUG}';p.held=true;gtag('event',n,p)}}catch(e){{}}}}</script><style>{open('page.css').read().replace('repeat(55,1fr)', f'repeat({NH},1fr)')}</style></head><body>'''
out = head + defs + body + '<script>var D=' + json.dumps(D, separators=(',', ':'), ensure_ascii=False).replace('</', '<\\/') + ';</script><script>' + open('page.js').read() + '</script></body></html>\n'
vis = re.sub(r'<script.*?</script>|<style.*?</style>', '', out, flags=re.S)
for bad in ('TODO', 'Director', 'her yes', 'pending', 'AMEB', 'ABRSM', 'Trinity', ' exam', 'Grade', 'Series 19', '&amp;amp;'): assert bad not in vis, bad
os.makedirs(SITE + '/analysis', exist_ok=True); open(f'{SITE}/analysis/{SLUG}.html', 'w').write(out); print(len(out), 'heard bars', NH, 'total', fmt(total), 'bars of 38-58, 82-102 equal to 1-21:', same, 'glyphs', len(sym))
