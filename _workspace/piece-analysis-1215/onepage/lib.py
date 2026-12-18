#!/usr/bin/env python3
"""One builder for the short pieces (burgmuller/, elise/, mozart-k2/): writes <site>/analysis/<slug>.html and <slug>-practice.html, both HELD.
Page order, the one map at the top, the beat square, the signs, pop-up words: MODEL.md section 9. Each folder's page.py only gives its words and numbers."""
import json, os, re, html
from signs import unfold
HERE = os.path.dirname(os.path.abspath(__file__)); E = html.escape
fmt = lambda s: f'{int(round(s)) // 60}:{int(round(s)) % 60:02d}'
nocom = lambda s: re.sub(r'/\*.*?\*/', '', s, flags=re.S)                 # no work notes in the page source
rd = lambda f: nocom(open(os.path.join(HERE, f)).read())
W = lambda k, t: f'<button class="w" data-t="{k}">{t}</button>'
BAD = ('TODO', 'Director', 'her yes', 'pending', 'AMEB', 'ABRSM', 'Trinity', ' exam', 'Grade', 'Series 19', '&amp;amp;')
LASTMAX = {}
def build(SITE, c):
    """c: dict, see the page.py files. Bars are keys of `order` (an ending's second bar may have its own key, e.g. 108)."""
    order, BL, label, pieces, joins = c['order'], c['bl'], c['label'], c['pieces'], c['joins']
    assert not re.search(r'D\.C\.|D\.S\.|Fine|Coda', open('score.py').read()), 'teach signs.py this sign first'
    signs = dict(rep_start=c['rep_start'], rep_end=c['rep_end'], volta=c['volta'])
    heard = unfold(order, **signs); assert heard == c['heard'], 'the typed order differs from the signs'
    # a small piece on its own: 1st and 2nd endings are both played; a plain repeat sign that goes back before the piece is left to the whole
    ends = [b for b in c['rep_end'] if any(order.index(x) > order.index(b) and c['volta'].get(x) == '2.' for x in order) and c['volta'].get(b) == '1.']
    for p in pieces: p['play'] = unfold(p['show'], rep_start=c['rep_start'], rep_end=ends, volta=c['volta'])
    notes = json.load(open('notes.json')); meta = json.load(open('eng/meta.json')); sym = {}; q = 60 / c['bpm']
    stretch = {str(k): v for k, v in c['stretch'].items()}
    secs = lambda bars: sum(sum(stretch.get(str(b), [1] * BL[b])[:BL[b]]) * q for b in bars)
    vb = lambda n: [float(x) for x in re.search(r'viewBox="([^"]+)"', open(f'eng/svg/{n}.svg').read())[1].split()]
    def line(name, bars, maxw):
        s = open(f'eng/svg/{name}.svg').read(); v = vb(name); s = re.sub(r'<style.*?</style>', '', s, flags=re.S)
        xs = sorted({float(m[1]) for m in re.finditer(r'<g class="bl">\s*((?:(?!<g class="(?:bl|nh|st)").)*?)</g>\s*</g>', s, re.S) for m in re.finditer(r'translate\(([-\d.]+), [-\d.]+\)">\s*<rect', m[1])})
        cl = []
        for x in xs:
            if cl and x - cl[-1][1] < 2.2: cl[-1][1] = x
            else: cl.append([x, x])
        n = len(bars); right = cl[-n:]; assert len(cl) in (n, n + 1), (name, cl, n)
        edges = [cl[0][1] + .4 if len(cl) == n + 1 else c['left0'](bars)] + [x[0] for x in right]
        Bx = [[b, round(100 * (edges[i] - v[0]) / v[2], 2), round(100 * (edges[i + 1] - edges[i]) / v[2], 2)] for i, b in enumerate(bars)]
        s = re.sub(r'<path ([^>]*?)d="([^"]+)" fill="currentColor"\s*/>', lambda m: m[0] if len(m[2]) < 60 else f'<use href="#{sym.setdefault(m[2], f"g{len(sym)}")}" {m[1].strip()} fill="currentColor"/>', s)
        s = re.sub(r'<g (?:id="h(\d+)" class="nh"|class="nh" id="h(\d+)")>', lambda m: f'<g class="nh" data-h="{m[1] or m[2]}">', s); assert 'id="h' not in s
        s = re.sub(r'width="[^"]+mm" height="[^"]+mm" ', 'aria-hidden="true" ', s, count=1).replace('xmlns:xlink="http://www.w3.org/1999/xlink" version="1.2" ', '')
        s = re.sub(r'(scale\([^)]*\))|\.(\d{3})\d+', lambda m: m[1] or '.' + m[2], s); s = re.sub(r' ry="0.000"| x="0.000"', '', s); s = re.sub(r'\s*\n\s*', '', s)
        return dict(svg=s, w=min(100, round(100 * v[2] / maxw, 1)), bars=Bx)
    allw = {k: sorted({vb(n)[2] for p in pieces for n, _ in meta[f"{p['id']}-{k}"]}) for k in 'wn'}; MX = {k: v[-1] for k, v in allw.items()}
    LASTMAX.update(MX); mxw = c.get('maxw', lambda p, k: MX[k])
    L = [dict(wide=[line(n, b, mxw(p, 'w') or allw['w'][-2] * 1.02) for n, b in meta[p['id'] + '-w']], narrow=[line(n, b, MX['n']) for n, b in meta[p['id'] + '-n']]) for p in pieces]
    pieceOf = {b: i for i, p in enumerate(pieces) for b in p['show']}
    lab = lambda b: label[b] or '1'
    J, jl, N = [], {}, len(pieces)
    for i, p in enumerate(pieces):
        J.append([p['play'], str(i + 1), f'Piece {i+1}: {p["t"]} ({p["span"]})', i, p['sec']])
        if i < N - 1:
            jb = joins[i]; J.append([jb, f'{i+1}+{i+2}', f'Join {i+1} and {i+2}: bars {" and ".join(lab(b) for b in jb) if len(jb) < 3 else lab(jb[0]) + "-" + lab(jb[-1])}', f'j{i}', p['sec']]); jl[f'j{i}'] = [line(f'j{i}', jb, 46)]
    for k, bs in c.get('pics', {}).items(): jl['c-' + k] = [line('c-' + k, bs, 46)]
    D = dict(ev=c['ev'], page=c['slug'], notes=notes, bpm=c['bpm'], slow=.6, rates=c['rates'], bar=c['bar'], cstart={str(k): v for k, v in c.get('cstart', {}).items()}, len={str(b): BL[b] for b in order}, label={str(b): label[b] for b in order}, stretch=stretch,
             order=order, next={str(a): b for a, b in zip(order, order[1:])} | {str(k): v for k, v in c.get('next', {}).items()}, show=[p['show'] for p in pieces], play=[p['play'] for p in pieces], titles=[p['t'] for p in pieces], pieceOf=pieceOf, heard=heard, home={str(k): v for k, v in c['home'].items()}, phrases=J)
    SN, SC = c['names'], c['cls']
    # ---- the one map: a block for each part, in the order you hear it
    spans, i, NH = [], 0, len(heard)
    while i < NH:
        j = i
        while j + 1 < NH and pieceOf[heard[j + 1]] == pieceOf[heard[i]] and order.index(heard[j + 1]) > order.index(heard[j]): j += 1
        spans.append((i, j + 1, pieceOf[heard[i]])); i = j + 1
    assert c['parts'][0][0] == 0 and c['parts'][-1][1] == NH and all(a[1] == b[0] for a, b in zip(c['parts'], c['parts'][1:]))
    M = mini = ''
    for a, z, s, t in c['parts']:
        g = lambda x, y: f'grid-column:{max(a, x) - a + 1}/{min(z, y) - a + 1}'; inn = lambda R: [r for r in R if r[0] < z and r[1] > a]; ps = inn(spans)
        M += f'<div class="mp" style="flex:{z - a} 1 {max(86, 58 * len(ps))}px"><div class="mg" style="grid-template-columns:repeat({z - a},1fr)"><div class="ws {SC[s]}" data-s="{a}" data-e="{z}" data-n="{E(t)}" style="{g(a, z)}">{t}</div>'
        M += ''.join(f'<button class="wp" data-p="{p}" data-s="{x}" data-e="{y}" style="{g(x, y)}" aria-label="Piece {p+1}: {E(pieces[p]["t"])}">{p+1}</button>' for x, y, p in ps)
        M += ''.join(f'<div class="wk {k}" data-s="{x}" data-e="{y}" style="{g(x, y)}">{n}</div>' for x, y, k, n in inn(c['keys']))
        if c.get('dyn'): M += ''.join(f'<div class="wm" style="{g(x, y)}">{n}</div>' for x, y, n in inn(c['dyn']))
        M += ''.join(f'<div class="wb" style="{g(x, y)}">{lab(heard[max(a, x)])}</div>' for x, y, _ in ps) + '</div></div>'
        mini += f'<i data-s="{a}" data-e="{z}" style="flex:{z - a}"></i>'
    total = secs(heard); T = c['T']
    # ---- pieces
    body = ''
    for i, p in enumerate(pieces):
        body += f'''<section class="piece" id="piece{i+1}" data-p="{i}"><h3><span class="pn {SC[p['sec']]}">{i+1}</span> {E(p['t'])} <small>{p['span']} · {SN[p['sec']]}</small></h3>
<p>{E(p['line'])}</p><div class="score"></div><div class="row"><button class="btn listen">▶ Listen ({secs(p['play']):.0f} s)</button><button class="btn ghost slow">Slow</button><b class="time" aria-live="polite"></b></div><div class="beat"></div>
<div class="roll"></div><div class="words">{''.join(f'<p>{w}</p>' for w in p['words'])}</div><details><summary>More detail</summary><p>{p['more']}</p></details>
<p class="links"><a href="#rhythm">↑ Rhythm: how to count it</a> · <a href="{c['slug']}-practice.html#{i+1}">Practise this →</a></p></section>'''
    know = ''.join(f'<div class="know"><h4>{i+1}. {t}</h4>{"".join(f"<p>{x}</p>" for x in ps)}<details><summary>More detail</summary><p>{E(m)}</p></details></div>' for i, (t, ps, m) in enumerate(c['KNOW']))
    B = lambda a, z: order[order.index(a):order.index(z) + 1]
    def hb(h): return ','.join(str(b) for b in unfold(B(*h), **signs))
    cards = ''.join(f'<div class="card" id="t-{k}"><h4>{n}</h4><p>{E(p) if "&" not in p else p}</p><p class="where"><b>In this piece:</b> {E(w)}</p>' + (f'<button class="btn ghost hear" data-b="{hb(h)}">▶ Hear it in the piece</button>' if h else '') + '</div>' for k, (n, p, w, h) in T.items())
    def grid(bar, title, say, text):
        n = len(say); R = [[''] * n, [''] * n]; U = c['bar']
        for x in notes:
            if x[0] != bar or x[7] == 3: continue
            k0 = round(x[1] * n / U); k1 = max(k0 + 1, round((x[1] + x[2]) * n / U)); cc = 'l' if x[4] else 'r'
            for k in range(k0, min(n, k1)): R[x[4]][k] = cc if k == k0 else cc + ' hold'
        st = f'style="grid-template-columns:34px repeat({n},1fr)"'
        h = f'<div class="gr" {st}><span></span>' + ''.join(f'<div class="gc c {"big" if x.isdigit() else ""}" data-c="{k}">{x}</div>' for k, x in enumerate(say)) + '</div>'
        for nm, r in zip(('right', 'left'), R): h += f'<div class="gr" {st}><span>{nm}</span>' + ''.join(f'<div class="gc {cc}" data-c="{k}"></div>' for k, cc in enumerate(r)) + '</div>'
        return f'<div class="grid" data-bar="{bar}" data-n="{n}"><h4>{title} <small style="font-weight:500;color:var(--soft)">· bar {bar}</small></h4>{text}{h}<div class="row"><button class="btn gplay" data-r="{c["grid_slow"]}">▶ Slow</button><button class="btn ghost gplay" data-r="1">▶ At speed</button></div></div>'
    sw = lambda x: f'<span class="sw" style="background:{x}"></span>'
    chips = lambda on: f'<div class="modes" role="navigation" aria-label="Mode">' + (f'<span class="on" aria-current="page">Analysis</span><a href="{c["slug"]}-practice.html">Practice</a>' if on else f'<a id="toA" href="{c["slug"]}.html">Analysis</a><span class="on" aria-current="page">Practice</span>') + '</div>'
    ana = f'''<main>{chips(1)}<p class="kick">Piece analysis</p><h1>{c['h1']}</h1><p class="sub">{c['sub']}</p>
<section id="map" aria-label="Map of the whole piece, in the order you hear it"><div class="mwrap">{M}</div><div class="row"><button class="btn" id="listenFirst">▶ Listen to the whole piece ({fmt(total)})</button><div class="beat bw"></div></div><p class="legend"><b id="followT"></b> <span class="home" id="home" aria-live="polite"></span></p></section><div id="folHome"></div><div id="follow" hidden><div class="score" id="folS"></div></div>
<p>This is the whole piece. {c['maptext']} Tap a number to go to that piece. While it plays, a tap jumps there.</p>
<h2 id="know">Know your piece</h2>{know}
<h2 id="rhythm">Rhythm: how to count it</h2>{c['rhythm']}
<p class="legend">{sw('#f6b9a6')}right hand {sw('#9a9dc9')}left hand. Stripes: hold the note. One bar of clicks comes first.</p>{''.join(grid(*g) for g in c['grids'])}
<h2 id="pieces">Piece by piece</h2><p>{c['count']} small pieces, in order. Tap a bar on the score to play from there. Tap a word with dots under it to see what it means.</p><p class="legend">The orange square under each score moves with the beat. Count with it. In the picture: {sw('#f3a58e')}right hand {sw('#9a9dc9')}left hand. Higher notes sit higher. Longer notes are longer.{c.get('slide', '')}</p>{body}
<h2 id="whole">What the whole shows</h2><p class="bigline">{c['big']}</p><div class="row"><button class="btn" id="playWhole">▶ Play the whole piece ({fmt(total)})</button><a class="btn ghost" href="{c['slug']}-practice.html">Practise it →</a></div>
<h2 id="check">Check yourself</h2>{''.join(f'<details class="know"><summary>{E(a)}</summary><p>{E(b)}</p></details>' for a, b in c['CHECK'])}
<details class="know" id="words"><summary>Every word on this page</summary><div class="cards">{cards}</div></details>
<details class="know"><summary>About the score and the sound</summary><p>{c['about']}</p></details>
<div class="src"><b>Sources</b><ul>{''.join(f'<li>{x}</li>' for x in c['SOURCES'])}</ul><p>© 2026 Piano Butler. All rights reserved.</p></div></main>
<div id="nowbar" hidden><div class="mini">{mini}</div><p id="nowT"></p><div class="beat bw"></div><button id="nowX">■ Stop</button></div><div id="sheet" role="dialog" aria-live="polite" aria-label="What this word means" hidden><button class="btn ghost" id="sheetX" aria-label="Close">✕</button><div id="sheetC"></div></div>'''
    tabs, runs = '', []
    for i, p in enumerate(pieces):
        if runs and runs[-1][0] == p['sec']: runs[-1][1].append(i)
        else: runs.append([p['sec'], [i]])
    for s, ps in runs: tabs += f'<div class="tabrow"><b class="tl {SC[s]}">{SN[s]}</b>' + ''.join(f'<button class="btn ghost ptab{" join" if "+" in x[1] else ""}">{x[1]}</button>' for x in J if int(x[1].split('+')[0]) - 1 in ps) + '</div>'
    rates = ''.join(f'<button class="btn ghost{" sel" if i == 1 else ""}" data-rate="{r}" aria-pressed="{str(i == 1).lower()}">{round(c["bpm"] * r)}</button>' for i, r in enumerate(c['rates']))
    prac = f'''<main>{chips(0)}<p class="kick">Practice</p><h1>{c['h1']}</h1><p class="sub">{c['ptext']}</p>
<section id="practise"><div class="ptabs">{tabs}</div><h3 id="pTitle"></h3><div class="score" id="pScore"></div>
<div class="row"><button class="btn" id="pPlay">▶ Play</button><div class="beat"></div><b class="time" aria-live="polite"></b></div>
<div class="tgs" role="group" aria-label="Show and hear the beat"><button data-tg="beat">Beat</button><button data-tg="click">Click</button><button data-tg="words">Count</button><button data-tg="count">Count-in</button><button id="pLoop" aria-pressed="false">Loop</button></div>
<div class="row ctl"><span>Hands</span><button class="btn ghost sel" data-hand="b" aria-pressed="true">Both</button><button class="btn ghost" data-hand="0" aria-pressed="false">Right</button><button class="btn ghost" data-hand="1" aria-pressed="false">Left</button></div>
<div class="row ctl"><span>Speed</span>{rates}</div><p class="msg" id="pHint" style="min-height:0"></p>
<div class="kb" id="kb" role="img" aria-label="Piano keys: they light as the notes sound"></div><p class="legend">The C in a ring is middle C.</p><div class="roll" id="pRoll"></div>
<p class="legend"><b>Beat</b>: an orange square moves with the beat; the first beat is the biggest. <b>Click</b>: you hear it. <b>Count</b>: the words 1 + 2 + (say “and” for +). <b>Count-in</b>: one bar before you start. {c['speedtext']}</p>
<h4>Three in a row</h4><p>Play it on your piano. Tap a circle each time it goes well. A slip? Start the row again.</p><div class="row dots"><button class="dot" aria-label="Good, 1"></button><button class="dot" aria-label="Good, 2"></button><button class="dot" aria-label="Good, 3"></button><button class="btn ghost" id="pReset">Start again</button></div><p class="msg" id="starmsg"></p>
<div class="parent"><b>For parents:</b> pick one piece, set the speed to {round(c['bpm'] * c['rates'][1])}, and press Play together. Three good tries earn a star (kept on this device).</div></section>
<div class="src"><p>© 2026 Piano Butler. All rights reserved.</p></div></main>'''
    used = set(re.findall(r'data-t="(\w+)"', ana)); assert used <= set(T), used - set(T); assert used == set(T), f'a word without a place in the text: {set(T) - used}'
    css = rd('page.css') + rd('beat.css')
    for kind, bd in (('', ana), ('-practice', prac)):
        nm = c['slug'] + kind; t = c['title'] if not kind else c['ptitle']; d = c['desc'] if not kind else c['pdesc']
        dd = dict(D, lines=L, joins={k: v for k, v in jl.items() if (k[0] == 'j') == bool(kind)})
        defs = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + ''.join(f'<path id="{k}" d="{x}"/>' for x, k in sym.items()) + '</defs></svg>'
        head = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t} | Piano Butler</title><meta name="description" content="{d}"><link rel="canonical" href="https://thepianobutler.com/analysis/{nm}.html"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:type" content="article"><meta property="og:site_name" content="Piano Butler">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){{try{{p=p||{{}};p.page='{nm}';p.held=true;gtag('event',n,p)}}catch(e){{}}}}</script><style>{css}</style></head><body>'''
        out = head + defs + bd + '<script>var D=' + json.dumps(dd, separators=(',', ':'), ensure_ascii=False).replace('</', '<\\/') + ';</script><script>' + rd('beat.js') + '</script><script>' + rd('engine.js') + '</script></body></html>\n'
        vis = re.sub(r'<script.*?</script>|<style.*?</style>', '', out, flags=re.S)
        for bad in BAD: assert bad not in vis, bad
        os.makedirs(SITE + '/analysis', exist_ok=True); open(f'{SITE}/analysis/{nm}.html', 'w').write(out); print(nm, len(out), 'heard', NH, fmt(total))
    json.dump(dict(heard=[label[b] or 'pickup' for b in heard], pieces=[[label[b] or 'pickup' for b in p['play']] for p in pieces]), open('order.json', 'w'))
