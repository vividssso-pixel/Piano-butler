#!/usr/bin/env python3
"""One builder for the short pieces (burgmuller/, elise/, mozart-k2/): writes <site>/analysis/<slug>.html and <slug>-practice.html, both HELD.
Page order, the one map at the top, the beat square, the signs, pop-up words: MODEL.md section 9. Each folder's page.py only gives its words and numbers."""
import json, os, re, html
from signs import unfold
from beats import edges
import marks as MK
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'royal')); import royal as RY; import topline as TL
HERE = os.path.dirname(os.path.abspath(__file__)); E = html.escape
fmt = lambda s: f'{int(round(s)) // 60}:{int(round(s)) % 60:02d}'
nocom = lambda s: re.sub(r'/\*.*?\*/', '', s, flags=re.S)                 # no work notes in the page source
rd = lambda f: nocom(open(os.path.join(HERE, f)).read())
W = lambda k, t: f'<button class="w" data-t="{k}">{t}</button>'
BAD = ('TODO', 'Director', 'her yes', 'pending', 'AMEB', 'ABRSM', 'Trinity', ' exam', 'Grade', 'Series 19', '&amp;amp;')
LASTMAX = {}
SHOP = {'bach-sinfonia-13-a-minor-bwv-799': 'bach-bwv799', 'beethoven-fur-elise': 'beethoven-fur-elise', 'burgmuller-arabesque-op100-2': 'burgmuller-arabesque', 'debussy-la-fille-aux-cheveux-de-lin': 'debussy-flaxen-hair',
        'mozart-minuet-f-major-k2': 'mozart-k2', 'mozart-rondo-d-major-k485': 'mozart-k485', 'mozart-sonata-c-major-k545-first-movement': 'mozart-k545-1', 'satie-gymnopedie-1': 'satie-gymnopedie-1'}
OPEN = ()   # the free pieces (Rondo K. 545, Clair de lune) are of the older frame and carry no lock
def look(slug, n):
    """the head lines of every piece page: the calmer look and the lock with its price (her 1 Jan 2027: up to 8 small pieces A$8, 9 to 18 A$12, 19 or more A$15; the shop's own prices are in migration Q;
    free to a visitor, her 2 Jan 2027 21:02: two pieces as a whole (OPEN), of the others the story only)"""
    free = 'all' if slug in OPEN else '0'
    return f'<link rel="stylesheet" href="/lib/pb-piece.css?v=1231"><script src="/lib/pb-piece.js?v=1231"></script><script src="/lib/pb-lock.js?v=0102b" data-id="piece/{SHOP[slug]}" data-price="A${8 if n <= 8 else 12 if n <= 18 else 15}" data-free="{free}"></script>'
def build(SITE, c):
    """c: dict, see the page.py files. Bars are keys of `order` (an ending's second bar may have its own key, e.g. 108).
    A phrase may start before the bar line: `tail` = {bar: the key of its end part}; both parts stand in `order`, with their own length in `bl`, and the
    end part's `cstart` says where its counting starts (elise/score.py CUT)."""
    order, BL, label, pieces, joins = c['order'], c['bl'], c['label'], c['pieces'], c['joins']
    assert not re.search(r'D\.C\.|D\.S\.|Fine|Coda', open('score.py').read()), 'teach signs.py this sign first'
    tail = c.get('tail', {}); head = {t: b for b, t in tail.items()}; say = {b: label[head.get(b, b)] for b in order}
    cs = c.get('cstart', {}); assert all(cs.get(t, 0) == BL[b] for b, t in tail.items())
    segs = lambda b: [0] + [k - cs.get(b, 0) for k in range(int(cs.get(b, 0)) + 1, 99) if k < cs.get(b, 0) + BL[b]]        # where a count begins in this bar
    signs = dict(rep_start=c['rep_start'], rep_end=c['rep_end'], volta=c['volta'])
    heard = unfold(order, **signs); assert heard == c['heard'], 'the typed order differs from the signs'
    # a small piece on its own: 1st and 2nd endings are both played; a plain repeat sign that goes back before the piece is left to the whole
    ends = [b for b in c['rep_end'] if any(order.index(x) > order.index(b) and c['volta'].get(x) == '2.' for x in order) and c['volta'].get(b) == '1.']
    for p in pieces:      # the second time goes back to the upbeat only when the bar with the repeat sign leaves room for it
        sh = p['show']; back = [sh[1]] if sh[0] in head and any(b in ends and BL[b] + BL[sh[0]] != c['bar'] for b in sh) else []
        p['play'] = unfold(sh, rep_start=[*c['rep_start'], *back], rep_end=ends, volta=c['volta'])
    notes = json.load(open('notes.json')); meta = json.load(open('eng/meta.json')); sym = {}; q = 60 / c['bpm']
    stretch = {str(k): v for k, v in c['stretch'].items()}
    secs = lambda bars: sum(sum((z - a) * f for a, z, f in zip(segs(b), segs(b)[1:] + [BL[b]], stretch.get(str(b), [1] * 99))) * q for b in bars)
    vb = lambda n: [float(x) for x in re.search(r'viewBox="([^"]+)"', open(f'eng/svg/{n}.svg').read())[1].split()]
    def line(name, bars, maxw):
        s = open(f'eng/svg/{name}.svg').read(); v = vb(name); s = re.sub(r'<style.*?</style>', '', s, flags=re.S)
        xs = sorted({float(m[1]) for m in re.finditer(r'<g class="bl">\s*((?:(?!<g class="(?:bl|nh|st)").)*?)</g>\s*</g>', s, re.S) for m in re.finditer(r'translate\(([-\d.]+), [-\d.]+\)">\s*<rect', m[1])})
        cl = []
        for x in xs:
            if cl and x - cl[-1][1] < 2.2: cl[-1][1] = x
            else: cl.append([x, x])
        its = []                           # what is printed: a bar whose two parts stand side by side is one bar with one bar line
        for b in bars: its[-1].append(b) if b in head and its and its[-1][-1] == head[b] else its.append([b])
        open_ = its[-1][-1] in tail        # the line stops inside a bar: no bar line, the staff just ends
        n = len(its) - open_; right = cl[-n:] if n else []; assert len(cl) in (n, n + 1), (name, cl, n)
        ends_ = [x[0] for x in right] + ([max(float(m[1]) for m in re.finditer(r'<g class="st">.*?x2="([-\d.]+)"', s, re.S)) - .3] if open_ else [])
        edges_ = [cl[0][1] + .4 if len(cl) == n + 1 else c['left0'](bars)] + ends_; Bx = []
        hx = {int(m[1] or m[2]): float(m[3]) for m in re.finditer(r'<g (?:id="h(\d+)" class="nh"|class="nh" id="h(\d+)")>\s*<g transform="translate\(([-\d.]+),', s)}
        for i, it in enumerate(its):      # the beat box: where each beat of the bar stands on this line (beats.py)
            co = {}; off = [0, BL[it[0]]][:len(it)]; P = lambda x: round(100 * (x - v[0]) / v[2], 2)
            for x in notes:
                if x[0] not in it or x[8] not in hx: continue
                k = round(c['col'][x[8]] if x[8] in c.get('col', {}) else x[1] if x[7] != 3 else -(-x[1] // 1) if x[1] > -.6 else 0, 4) + off[it.index(x[0])]; h = hx[x[8]]; l = h - (1.1 if x[9][1:] else 0); o = co.setdefault(k, [l, h + 1.3]); o[0] = min(o[0], l); o[1] = max(o[1], h + 1.3)
            want = [f + k for b, f in zip(it, off) for k in segs(b)]
            ed = edges([(k, *y) for k, y in co.items()], want, edges_[i], edges_[i + 1], 1.1, off[-1] + BL[it[-1]])
            for b, f in zip(it, off):
                m = want.index(f); e = ed[m:m + len(segs(b)) + 1]; x0 = edges_[i] if b == it[0] else e[0]; x1 = edges_[i + 1] if b == it[-1] else e[-1]
                Bx.append([b, P(x0), round(100 * (x1 - x0) / v[2], 2), [P(x) for x in e]])
        s = re.sub(r'<path ([^>]*?)d="([^"]+)" fill="currentColor"\s*/>', lambda m: m[0] if len(m[2]) < 60 else f'<use href="#{sym.setdefault(m[2], f"g{len(sym)}")}" {m[1].strip()} fill="currentColor"/>', s)
        s = re.sub(r'<g (?:id="h(\d+)" class="nh"|class="nh" id="h(\d+)")>', lambda m: f'<g class="nh" data-h="{m[1] or m[2]}">', s); assert 'id="h' not in s
        s = re.sub(r'width="[^"]+mm" height="[^"]+mm" ', 'aria-hidden="true" ', s, count=1).replace('xmlns:xlink="http://www.w3.org/1999/xlink" version="1.2" ', '')
        s = re.sub(r'(scale\([^)]*\))|\.(\d{3})\d+', lambda m: m[1] or '.' + m[2], s); s = re.sub(r' ry="0.000"| x="0.000"', '', s); s = re.sub(r'\s*\n\s*', '', s)
        return dict(svg=s, w=min(100, round(100 * v[2] / maxw, 1)), bars=Bx)
    import score as SCORE; mk = lambda key, bars: MK.of(SCORE, [open(f'eng/svg/{n}.svg').read() for n, _ in meta[key]], bars)      # the printed words and their meaning (marks.py)
    allw = {k: sorted({vb(n)[2] for p in pieces for n, _ in meta[f"{p['id']}-{k}"]}) for k in 'wn'}; MX = {k: v[-1] for k, v in allw.items()}
    LASTMAX.update(MX); mxw = c.get('maxw', lambda p, k: MX[k])
    L = [dict(wide=[line(n, b, mxw(p, 'w') or allw['w'][-2] * 1.02) for n, b in meta[p['id'] + '-w']], narrow=[line(n, b, c['maxw'](p, 'n') if 'maxw' in c else MX['n']) for n, b in meta[p['id'] + '-n']]) for p in pieces]
    pieceOf = {b: i for i, p in enumerate(pieces) for b in p['show']}
    lab = lambda b: say[b] or '1'
    J, jl, N = [], {}, len(pieces)
    for i, p in enumerate(pieces):
        J.append([p['play'], str(i + 1), f'Piece {i+1}: {p["t"]} ({p["span"]})', i, p['sec']])
        if i < N - 1:
            jb = joins[i]; jw = [b for b in jb if b not in head]; J.append([jb, f'{i+1}+{i+2}', f'Join {i+1} and {i+2}: bars {" and ".join(map(lab, jw)) if len(jw) < 3 else lab(jw[0]) + "-" + lab(jw[-1])}', f'j{i}', p['sec']]); jl[f'j{i}'] = [line(n, b, c.get('maxj', 46)) for n, b in meta[f'j{i}']]
    for k, bs in c.get('pics', {}).items(): jl['c-' + k] = [line('c-' + k, bs, 46)]
    D = dict(ev=c['ev'], page=c['slug'], notes=notes, bpm=c['bpm'], slow=c['rates'][1], tmin=c.get('tmin', min(30, round(c['bpm'] * .3))), tmax=round(c['bpm'] * 1.2), bar=c['bar'], cstart={str(k): v for k, v in c.get('cstart', {}).items()}, len={str(b): BL[b] for b in order}, label={str(b): label[b] for b in order}, say={str(t): say[t] for t in head}, stretch=stretch,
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
        M += f'<div class="mp" style="flex:{z - a} 1 {max(86, 58 * len(ps))}px"><div class="mg" style="grid-template-columns:repeat({z - a},1fr)"><button class="ws {SC[s]}" data-s="{a}" data-e="{z}" data-n="{E(t)}" style="{g(a, z)}" aria-label="Play {E(t)}">{t}</button>'
        M += ''.join(f'<button class="wp" data-p="{p}" data-s="{x}" data-e="{y}" style="{g(x, y)}" aria-label="Play piece {p+1}: {E(pieces[p]["t"])}">{p+1}</button>' for x, y, p in ps)
        M += ''.join(f'<div class="wk {k}" data-s="{x}" data-e="{y}" style="{g(x, y)}">{n}</div>' for x, y, k, n in [(max(a, x), min(z, y), k, n) for x, y, k, n in inn(c['keys'])])
        if c.get('dyn'): M += ''.join(f'<div class="wm" style="{g(x, y)}">{n}</div>' for x, y, n in inn(c['dyn']))
        M += ''.join(f'<div class="wb" style="{g(x, y)}">{lab(heard[max(a, x) + (heard[max(a, x)] in head)])}</div>' for x, y, _ in ps) + '</div></div>'
        mini += f'<i data-s="{a}" data-e="{z}" style="flex:{z - a}"></i>'
    total = secs(heard); T = c['T']
    # ---- pieces
    body = ''; rbox, rdata = RY.make(SITE, c['slug'], c['royal'], label, {n[8]: n[2] * q for n in notes}) if c.get('royal') else ({}, [])
    if c.get('topline'): talk, rbox = TL.talks(c.get('royal', []), rbox, label)      # the talks stand under the title, a small link at their bars
    for i, p in enumerate(pieces):
        body += f'''<section class="piece" id="piece{i+1}" data-p="{i}"><h3 class="band"><span class="pn {SC[p['sec']]}">{i+1}</span> {E(p['t'])} <small>{p['span']} · {SN[p['sec']]}</small></h3>
<p>{E(p['line'])}</p><div class="score"></div>{mk(p['id'] + '-w', p['show'])}<div class="row"><button class="btn listen">▶ Listen ({secs(p['play']):.0f} s)</button><button class="btn ghost slow" data-my="">Slow</button><b class="time" aria-live="polite"></b></div>{rbox.get(i, "")}
<div class="roll"></div><div class="words">{''.join(f'<p>{w}</p>' for w in p['words'])}</div><details><summary>More detail</summary><p>{p['more']}</p></details>
<p class="links"><a href="{c['slug']}-practice.html#{i+1}">Practise this →</a></p></section>'''
    know = ''.join(f'<div class="know"><h4>{i+1}. {t}</h4>{"".join(f"<p>{x}</p>" for x in ps)}<details><summary>More detail</summary><p>{E(m)}</p></details></div>' for i, (t, ps, m) in enumerate(c['KNOW']))
    B = lambda a, z: order[order.index(a):order.index(z) + 1]
    def hb(h): return ','.join(str(b) for b in unfold(B(h[0], tail.get(h[1], h[1]) if h[1] not in c['volta'] else h[1]), **signs))
    cards = ''.join(f'<div class="card" id="t-{k}"><h4>{n}</h4><p>{E(p) if "&" not in p else p}</p><p class="where"><b>In this piece:</b> {E(w)}</p>' + (f'<button class="btn ghost hear" data-b="{hb(h)}">▶ Hear it in the piece</button>' if h else '') + '</div>' for k, (n, p, w, h) in T.items())
    sw = lambda x: f'<span class="sw" style="background:{x}"></span>'
    chips = lambda on: f'<div class="modes" role="navigation" aria-label="Mode">' + (f'<span class="on" aria-current="page">Analysis</span><a href="{c["slug"]}-practice.html">Practice</a>' if on else f'<a id="toA" href="{c["slug"]}.html">Analysis</a><span class="on" aria-current="page">Practice</span>') + '</div>'
    fw = lambda link: '<div class="fw" hidden><div class="fwh"><p class="fwT" aria-live="polite"></p><button class="fwX">■ Stop</button></div><div class="score"></div>' + ('<a class="fwl" href="#piece1">Read about this piece ↓</a>' if link else '') + '</div>'
    band = lambda t, i='', k='': f'<h2 class="band {k}" id="{i}"><span>{t}</span></h2>'
    ana = f'''<main>{chips(1)}<p class="kick">Piece analysis</p><h1>{c['h1']}</h1><p class="sub">{c['sub']}</p>
{band('The whole piece', 'top')}<section id="map" aria-label="Map of the whole piece, in the order you hear it"><div class="mwrap">{M}</div>{band('Listen', 'listen', 'co')}<div class="row"><button class="btn" id="listenFirst">▶ Listen to the whole piece ({fmt(total)})</button></div>{fw(1)}</section>
<p class="mapt">This is the whole piece. {c['maptext']} Tap a letter or a number: that part plays here, with its score in a small window. While the whole piece plays, a tap jumps there.</p>
{band('Know your piece', 'know')}{know}
{band('Piece by piece', 'pieces')}<p>{c['count']} small pieces, in order. Tap a bar on the score to play from there. Tap a word with dots under it to see what it means.</p><p class="legend">The orange box on the score stands on the beat you hear. Count with it: the first beat of a bar is stronger. In the picture: {sw('#f3a58e')}right hand {sw('#9a9dc9')}left hand. Higher notes sit higher. Longer notes are longer.{c.get('slide', '')}</p><div class="count"><b>How to count</b>{''.join(f'<p>{x}</p>' for x in c['count_how'])}</div><div class="tempo"></div><p class="legend">Set your own speed, or tap the beat. It changes every “Slow” button on this page; “Listen” stays at speed. The mark on the slider is “At speed”.</p>{body}
{band('What the whole shows', 'whole')}<p class="bigline">{c['big']}</p><div class="row"><button class="btn" id="playWhole">▶ Play the whole piece ({fmt(total)})</button><a class="btn ghost" href="{c['slug']}-practice.html">Practise it →</a></div>{fw(0)}
{band('Check yourself', 'check')}{''.join(f'<details class="know"><summary>{E(a)}</summary><p>{E(b)}</p></details>' for a, b in c['CHECK'])}
<details class="know" id="words"><summary>Every word on this page</summary><div class="cards">{cards}</div></details>
<details class="know"><summary>About the score and the sound</summary><p>{c['about']}</p></details>
<div class="src"><b>Sources</b><ul>{''.join(f'<li>{x}</li>' for x in c['SOURCES'])}</ul><p>© 2026 Piano Butler. All rights reserved.</p></div></main>
<div id="nowbar" hidden><div class="mini">{mini}</div><p id="nowT"></p><button id="nowX">■ Stop</button></div><a id="upMap" href="#map" hidden>↑ Map</a><div id="sheet" role="dialog" aria-live="polite" aria-label="What this word means" hidden><button class="btn ghost" id="sheetX" aria-label="Close">✕</button><div id="sheetC"></div></div>'''
    if c.get('topline'):      # the lighter top, a trial on one page (topline.py)
        a, z = ana.index(band('The whole piece', 'top')), ana.index(band('Know your piece', 'know')); ana = ana[:a] + talk + TL.line(c, spans, NH, fmt(total), SC) + ana[z:]
        a, z = ana.index('<div class="row"><button class="btn" id="playWhole">'), ana.index(band('Check yourself', 'check')); ana = ana[:a] + TL.whole(c, M, fmt(total)) + '\n' + ana[z:]
        a, z = ana.index('<div id="nowbar"'), ana.index('<div id="sheet"'); ana = ana[:a] + TL.WIN + ana[z:]
    def bar_link(m):      # [[21|bar 21]]: a link that jumps to that bar (barlink.js)
        assert int(m[1]) in order, m[0]; return f'<button class="barl" data-b="{m[1]}">{m[2]}</button>'
    ana = re.sub(r'\[\[(\d+)\|([^\]]+)\]\]', bar_link, ana); assert '[[' not in ana
    named = re.findall(r'<b class="nm"><button class="w" data-t="(\w+)"', ana); assert len(named) == len(set(named)) and all(ana.count(f'data-t="{k}"') == 1 for k in named), 'a named term stands once'
    tabs, runs = '', []
    for i, p in enumerate(pieces):
        if runs and runs[-1][0] == p['sec']: runs[-1][1].append(i)
        else: runs.append([p['sec'], [i]])
    for s, ps in runs: tabs += f'<div class="tabrow"><b class="tl {SC[s]}">{SN[s]}</b>' + ''.join(f'<button class="btn ghost ptab{" join" if "+" in x[1] else ""}">{x[1]}</button>' for x in J if int(x[1].split('+')[0]) - 1 in ps) + '</div>'
    prac = f'''<main>{chips(0)}<p class="kick">Practice</p><h1>{c['h1']}</h1><p class="sub">{c['ptext']}</p>
<section id="practise"><p class="legend">Tap a number: it plays here. Each number is a small piece of a few bars, not one bar.</p><div class="pmap"><div class="ptabs">{tabs}</div>{fw(0)}</div><div class="phd"><h3 id="pTitle"></h3><b class="time" aria-live="polite"></b></div>
<div class="pblk"><div class="score" id="pScore"></div><div id="pMarks"></div><div class="kb" id="kb" role="img" aria-label="Piano keys: they light as the notes sound"></div><div class="roll" id="pRoll"></div></div>
<div class="cbar" role="group" aria-label="Play and practise"><button class="btn cp" id="pPlay">▶ Play</button>
<div class="cg tgw"><button class="cmore" aria-expanded="false" aria-label="More: beat, click, count, count-in, loop">⋯</button><div class="tgs" role="group" aria-label="Show and hear the beat"><button data-tg="beat">Beat</button><button data-tg="click">Click</button><button data-tg="words">Count</button><button data-tg="count">Count-in</button><button id="pLoop" aria-pressed="false">Loop</button></div></div>
<div class="cg hd" role="group" aria-label="Hands"><button class="sel" data-hand="b" aria-pressed="true">Both</button><button data-hand="0" aria-pressed="false">Right</button><button data-hand="1" aria-pressed="false">Left</button></div>
<div class="tempo cg"></div></div><p class="msg" id="pHint" style="min-height:0"></p>
<p class="legend"><b>Beat</b>: an orange box on the score stands on the beat you hear; the first beat is stronger. <b>Click</b>: you hear it. <b>Count</b>: the words 1 + 2 + under the box (say “and” for +). <b>Count-in</b>: one bar before each start. <b>Speed</b>: − and + change it by one (hold to run); <b>Tap</b> sets it to the beat you tap; the mark on the slider is “At speed”. {c['speedtext']} On a phone, the ⋯ button holds Beat, Click, Count, Count-in and Loop.</p>
<h4>Three in a row</h4><p>Play it on your piano. Tap a circle each time it goes well. A slip? Start the row again.</p><div class="row dots"><button class="dot" aria-label="Good, 1"></button><button class="dot" aria-label="Good, 2"></button><button class="dot" aria-label="Good, 3"></button><button class="btn ghost" id="pReset">Start again</button></div><p class="msg" id="starmsg"></p>
<div class="parent"><b>Where to start:</b> pick one piece and press Slow. Listen once, then play along on your piano. Three good tries in a row earn you a star (kept on this device).</div></section>
<div class="src"><p>© 2026 Piano Butler. All rights reserved.</p></div></main>'''
    used = set(re.findall(r'data-t="(\w+)"', ana)); assert used <= set(T), used - set(T); assert used == set(T), f'a word without a place in the text: {set(T) - used}'
    css = rd('page.css') + rd('beat.css')
    for kind, bd in (('', ana), ('-practice', prac)):
        bodyc = ' class="cmid"' if c.get('count_at') == 'mid' else ''   # the count word between the staves (MODEL.md 15)
        nm = c['slug'] + kind; t = c['title'] if not kind else c['ptitle']; d = c['desc'] if not kind else c['pdesc']
        dd = dict(D, lines=L, joins={k: v for k, v in jl.items() if (k[0] == 'j') == bool(kind)})
        ry = bool(rdata) and not kind
        if ry: dd['royal'] = rdata
        if kind: dd['marks'] = [mk(x[3] if isinstance(x[3], str) else pieces[x[3]]['id'] + '-w', joins[int(x[3][1:])] if isinstance(x[3], str) else pieces[x[3]]['show']) for x in J]
        tl = c.get('topline') and not kind; eng = TL.adapt(rd('engine.js')) if tl else rd('engine.js')
        defs = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + ''.join(f'<path id="{k}" d="{x}"/>' for x, k in sym.items()) + '</defs></svg>'
        OPEN = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'open.json')))      # pages she has opened (her kit writes the slug here, so a rebuild keeps them open)
        ROBOTS, HELD = ('index, follow', 'false') if c['slug'] in OPEN else ('noindex, nofollow', 'true')
        head = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="{ROBOTS}"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t} | Piano Butler</title><meta name="description" content="{d}"><link rel="canonical" href="https://thepianobutler.com/analysis/{nm}.html"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:type" content="article"><meta property="og:site_name" content="Piano Butler">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){{try{{p=p||{{}};p.page='{nm}';p.held={HELD};gtag('event',n,p)}}catch(e){{}}}}</script><style>{css}{RY.css() if ry else ''}{rd('barlink.css') if not kind else ''}{rd('topline.css') if tl else ''}{rd('practice.css') if kind else ''}</style>{look(c['slug'], len(pieces))}</head><body{bodyc}>'''
        out = head + defs + bd + '<script>var D=' + json.dumps(dd, separators=(',', ':'), ensure_ascii=False).replace('</', '<\\/') + ';</script><script>' + rd('beat.js') + rd('tempo.js') + '</script><script>' + eng + (rd('topline.js') if tl else RY.js() if ry else '') + (rd('barlink.js') if not kind else '') + (rd('practice.js') if kind else '') + '</script></body></html>\n'
        vis = re.sub(r'<script.*?</script>|<style.*?</style>', '', out, flags=re.S)
        for bad in BAD: assert bad not in vis, bad
        os.makedirs(SITE + '/analysis', exist_ok=True); open(f'{SITE}/analysis/{nm}.html', 'w').write(out); print(nm, len(out), 'heard', NH, fmt(total))
    json.dump(dict(heard=[label[b] or 'pickup' for b in heard], pieces=[[label[b] or 'pickup' for b in p['play']] for p in pieces]), open('order.json', 'w'))
