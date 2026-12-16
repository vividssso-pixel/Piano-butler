#!/usr/bin/env python3
"""Clair de lune on THE MODEL (nightly rooms run 16 Dec 2026; recipe MODEL.md; module model_debussy.py).
Writes analysis/debussy-clair-de-lune.html, HELD (robots noindex, nofollow; no sitemap line; no link from any page),
and its media in analysis/media/debussy-clair-de-lune/model/: one score tile per bar cut from OUR engraving
(debussy/tools/engrave.py renders the score data's clair.ly with LilyPond and logs every bar line and note column),
plus the storybook clips (debussy_audio.py). The Mozart generator (model_page.py, model.js) is not used or changed:
the shared CSS is read from model_page.py's text, so the two pages look the same.
Differences from the Mozart model, because of this piece: 9/8 (three dotted-crotchet beats a bar), our engraving
instead of a scan, the sustain pedal (notes ring until the pedal lifts: pedal.json) and the rubato clock (tempo.json:
score beat -> seconds) in every Listen, card, the whole and the clips; the moving line follows the note columns of the
engraving; and the rhythm layer (four grids).
Usage: debussy_page.py <site dir> [engraving dir]"""
import sys, os, json, html, re, subprocess
from PIL import Image
SITE = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import model_debussy as M
import cite as C
SRCUSED = []
E = html.escape
SLUG = M.SLUG; MD = f'{SITE}/analysis/media/{SLUG}/model'; os.makedirs(MD, exist_ok=True)
if __name__ == '__main__':
    for _f in os.listdir(MD):
        if _f.endswith('.webp'): os.remove(os.path.join(MD, _f))   # tiles are rebuilt each time
ENG = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'debussy', 'eng-' + os.path.basename(M.DATA.rstrip('/')))   # the engraving of that data set
SRC_LY = os.path.join(M.DATA, 'clair-fromont-breaks.ly')
if not os.path.exists(SRC_LY): SRC_LY = os.path.join(M.DATA, 'clair.ly')
if not os.path.exists(os.path.join(ENG, 'systems.json')) or os.environ.get('PB_REENGRAVE'):
    subprocess.run([sys.executable, os.path.join(HERE, 'debussy', 'tools', 'engrave.py'), SRC_LY, ENG], check=True)
SYS = json.load(open(os.path.join(ENG, 'systems.json')))
CSS0 = re.search(r"CSS = r'''(.*?)'''", open(os.path.join(HERE, 'make_pages.py')).read(), re.S).group(1)
CSSM = re.search(r"CSS = CSS0 \+ r'''(.*?)'''", open(os.path.join(HERE, 'model_page.py')).read(), re.S).group(1)
NOTES = M.J('notes.json')
NOTES = [[round(n[0], 4), round(n[1], 4), int(n[2]), round(float(n[3]), 3), int(n[4])] for n in NOTES]
# Rolled chords (her 16 Dec 20:57, bars 25-26): every chord with a wavy line in our engraving (tools/arpeggios.ly logs
# them from LilyPond) sounds rolled, bottom to top, quickly: note k of the chord starts ROLL_STEP * k beats late
# (n[5]); the picture and the practice keys light in the same order. The written beat n[0] stays (names, bars, grids).
ROLL_STEP = 0.04            # beats: about 57 ms a note at 42 beats a minute
sys.path.insert(0, os.path.join(HERE, 'tools'))
from rolls_of import rolls_of
ROLLS = rolls_of(os.path.join(M.DATA, 'clair.ly'), 0.375)
for (rb, _), ms in ROLLS:
    for k, m in enumerate(ms):
        hit = [n for n in NOTES if abs(n[0] - rb) < 1e-3 and n[2] == m]
        assert hit, ('rolled note not in notes.json', rb, m)
        if k: hit[0][4:] = [hit[0][4], round(ROLL_STEP * k, 4)]
END = M.END

# ---------- the tempo clock (score beat -> seconds) ----------
def mk_clock(tm):
    pts = sorted(tm['map'])
    def sec(b):
        if b <= pts[0][0]: return pts[0][1] + (b - pts[0][0]) * 60 / tm['base_bpm']
        for (a, x), (c, y) in zip(pts, pts[1:]):
            if a <= b <= c: return x + (y - x) * (b - a) / (c - a)
        return pts[-1][1] + (b - pts[-1][0]) * 60 / tm['base_bpm']
    return sec
RUB = mk_clock(M.TEMPO)
STE = mk_clock(M.STEADY or {'base_bpm': M.BASE, 'map': [[0, 0], [END, END * 60 / M.BASE]]})
def dur(s, e, clock=RUB, rate=1): return (clock(e) - clock(s)) / rate
def mmss(x): x = round(x); return f'{x // 60}:{x % 60:02d}'

# ---------- score tiles: one per bar, cut at our engraving's own bar lines ----------
HALF = 2   # the engraving is rendered at 406 dpi; tiles are saved at half that (203 dpi), shown at --s (2x on retina)
SCALE_WIDE, SCALE_PHONE, LINE_W = 0.8, 0.45, 680
PHONE_W = 330   # px: the narrowest column the strip must fit (a 360-px phone, less the page and strip padding)
_IM = {}
def sysim(i):
    if i not in _IM: _IM[i] = Image.open(os.path.join(ENG, SYS[i]['png'])).convert('L')
    return _IM[i]
def bar_loc(b):
    for i, s in enumerate(SYS):
        if b in s['bars']:
            j = s['bars'].index(b); return i, j
    raise KeyError(b)
_SB = {}
def staff_band(si):
    """[top %, bottom %] of the tile taken by the staves (top line of the upper staff to the bottom line of the lower,
    a little margin): the moving line stays there, clear of the pedal bracket and its label (review 16 Dec)"""
    if si not in _SB:
        im = sysim(si); px = im.load(); W_, H_ = im.size; xs = range(int(W_ * .3), int(W_ * .95), 4)
        rows = [y for y in range(H_) if sum(1 for x in xs if px[x, y] < 128) > len(xs) * .6]
        lines = []
        for y in rows:
            if lines and y - lines[-1][-1] <= 2: lines[-1].append(y)
            else: lines.append([y])
        cy = [sum(l) / len(l) for l in lines]
        staves = []   # five lines, evenly spaced = one staff (the pedal bracket's long line is not one of them)
        i = 0
        while i + 4 < len(cy):
            g = cy[i:i + 5]; d = [g[k + 1] - g[k] for k in range(4)]
            if max(d) - min(d) <= 3 and min(d) > 6: staves.append(g); i += 5
            else: i += 1
        if staves:
            t, b = staves[0][0], staves[-1][-1]; m = (b - t) * .08
            _SB[si] = [round(max(0, t - m) / H_ * 100, 1), round(max(0, H_ - b - m) / H_ * 100, 1)]
        else: _SB[si] = [4, 4]
    return _SB[si]
_LI = {}
def left_ink(si):
    """the first column of the system that holds ink (the brace): a system's first tile starts there"""
    if si not in _LI:
        im = sysim(si); px = im.load()
        _LI[si] = next(x for x in range(im.width) if sum(1 for y in range(0, im.height, 2) if px[x, y] < 140) >= 3)
    return _LI[si]
def cut_x(si, beat):
    """x (engraving px) between the last notes before `beat` and the first notes at it: the emptiest column of the
    staves between them, so an accidental or a clef stays with the beat it belongs to."""
    s = SYS[si]; cols = s['cols']
    before = [c for c in cols if c[0] < beat - 1e-6]; at = [c for c in cols if c[0] >= beat - 1e-6]
    lo = max(c[2] for c in before) + 4 if before else s['x0']; hi = min(c[1] for c in at[:1]) - 4 if at else lo + 40
    # accidentals / clefs sit left of the note head: keep a margin, then pick the emptiest column
    im = sysim(si); px = im.load()
    if hi - lo < 6: return (lo + hi) / 2
    best = min(range(int(lo), int(hi) + 1), key=lambda x: (sum(1 for y in range(0, im.height, 2) if px[x, y] < 140), abs(x - (lo + hi) / 2)))
    return best
def anchors(si, bs, be, xa, xb):
    """[beat, x] points for the moving line: the bar's start, every note column inside, the bar's end."""
    pts = [[bs, xa]] + [[c[0], (c[1] + c[2]) / 2] for c in SYS[si]['cols'] if bs + 1e-6 < c[0] < be - 1e-6] + [[be, xb]]
    out = []
    for p in pts:
        if out and p[1] <= out[-1][1]: continue
        out.append(p)
    return out
CACHE = {}
def rows_for(pid, s, e):
    """One tile per bar from beat s to e (a bar cut at a beat where s or e falls inside it)."""
    b0, b1 = int(s // 3) + 1, int((e - 1e-6) // 3) + 1
    out = []
    for b in range(b0, b1 + 1):
        si, j = bar_loc(b); sy = SYS[si]
        bs, be = max(s, M.bb(b)), min(e, M.bb(b + 1))
        first = j == 0
        xa = sy['bx'][j]; xb = sy['bx'][j + 1]
        X0 = (left_ink(si) - 6 if first else xa - 3)
        X1 = xb + 4
        if bs > M.bb(b): X0 = cut_x(si, bs)
        if be < M.bb(b + 1): X1 = cut_x(si, be)
        lstart = (sy['x0'] if first and bs == M.bb(b) else (xa + 8 if bs == M.bb(b) else X0 + 4))
        lend = (xb - 6 if be == M.bb(b + 1) else X1 - 4)
        key = (si, round(X0), round(X1))
        im = sysim(si).crop((int(X0), 0, int(X1), sy['h']))
        im = im.resize((max(1, im.width // HALF), max(1, im.height // HALF)), Image.LANCZOS)
        fn = f'{pid}-{b}.webp'
        if key not in CACHE:
            im.save(f'{MD}/{fn}', 'WEBP', quality=86); CACHE[key] = fn
        fn = CACHE[key]
        an = [[round(p[0], 4), round((p[1] - X0) / HALF, 1)] for p in anchors(si, bs, be, lstart, lend)]
        out.append({'src': f'media/{SLUG}/model/{fn}', 'w': im.width, 'h': im.height, 'sys': si, 'bar': b, 'ys': staff_band(si),
                    'bars': [[bs, be, round((lstart - X0) / HALF), round((lend - X0) / HALF), b, an]]})
    return out
def strip_html(rows, cls='exs'):
    lines = {}
    for r in rows: lines[r['sys']] = lines.get(r['sys'], 0) + r['w']
    sw = min(SCALE_WIDE, LINE_W / max(lines.values()))
    sp = min(SCALE_PHONE, PHONE_W / max(r['w'] for r in rows))   # a phone: the widest tile still fits the column
    h = ''
    for i, r in enumerate(rows):
        if i and r['sys'] != rows[i - 1]['sys']: h += '<span class="sb" aria-hidden="true"></span>'
        h += f'<div class="ex" data-r="{i}" style="--w:{r["w"]}"><img src="{r["src"]}" width="{r["w"]}" height="{r["h"]}" alt="The score, bar {r["bar"]}" loading="lazy"><div class="lt"></div><div class="ph"></div></div>'
    return f'<div class="{cls}" style="--sw:{sw:.3f};--sp:{sp:.3f}">{h}</div>'

# ---------- cards ----------
def card(k):
    n = M.NEW_TERMS[k]; c = {'name': n['name'], 'kid': n['kid'], 'what': n['what'], 'src': C.cite(n['src'], SRCUSED), 'where': n['where']}
    if n.get('other'): c['other'] = n['other']
    if n['piece']: c['bars'] = list(n['piece'])
    return c
USED = []
def mark(s):
    def tm(m):
        k, txt = m.group(1), m.group(2)
        if k not in M.NEW_TERMS: raise SystemExit(f'unknown term {k}')
        if k not in USED: USED.append(k)
        return f'<button type="button" class="tm" data-t="{k}">{txt}</button>'
    s = re.sub(r'\[([a-z0-9]+)\|([^\]]+)\]', tm, s)
    s = C.cite(s, SRCUSED)
    return s

CSS = CSS0 + CSSM.replace('{SCALE_WIDE}', str(SCALE_WIDE)).replace('{SCALE_PHONE}', str(SCALE_PHONE)) + r'''
.goal{font-weight:700;margin:8px 0 2px}
.rz{border-top:1px solid var(--line);padding:18px 0 6px}.rz h3{font-family:PF;font-size:20px;margin:0}.rz .no{font-weight:800;color:var(--coral);font-size:14px}
.grid{display:block;width:100%;height:auto;margin:8px 0 2px;background:#fff;border:1px solid var(--line);border-radius:8px}
.gridw{overflow-x:auto}@media(max-width:520px){.grid{min-width:calc(var(--c) * 1px)}}
.cnt{display:flex;flex-wrap:wrap;gap:2px 0;margin:4px 0 6px;font:700 15px Inter,system-ui,sans-serif;color:var(--soft)}
.cnt span{display:inline-block;min-width:1.6em;text-align:center;padding:2px 0;border-radius:6px}.cnt span.bb{color:var(--navy)}
.cnt span.on{background:var(--coral);color:#fff}.cnt .bl{width:10px}
.exs{--s:var(--sw,0.8)}@media(max-width:520px){.exs{--s:var(--sp,0.45)}}
.modes{position:static}   /* review 16 Dec: the sticky switch covered score and text */
@media(max-width:520px){.mrow.sec button{font-size:11px!important;letter-spacing:-.4px;padding:0!important}.mrow.pcs button{min-width:15px;font-size:9.5px!important;letter-spacing:-.6px!important}}
.todo{font-size:14px;color:#a33;border:1px dashed #e4572e;border-radius:8px;padding:6px 10px;margin:6px 0}
.spd{display:inline-flex;border:1.5px solid var(--navy);border-radius:999px;overflow:hidden}
.spd button{font:600 14.5px Inter,system-ui,sans-serif;border:0;background:#fff;color:var(--navy);min-height:42px;padding:0 13px;cursor:pointer}
.spd button[aria-pressed=true]{background:var(--navy);color:#fff}
@media(max-width:520px){.spd button{padding:0 9px;font-size:13.5px}}
'''

def piece_html(n, p):
    rows = rows_for(p['id'], p['s'], p['e']); p['rows'] = rows
    words = ''.join(f'<li>{mark(w)}</li>' for w in p['words'])
    chips = ''.join(f'<button type="button" class="chip" data-t="{k}">{E(card(k)["name"])}</button>' for k in p['terms'])
    for k in p['terms']:
        if k not in USED: USED.append(k)
    secs = dur(p['s'], p['e'])
    return (f'<article class="pc" id="{p["id"]}" data-s="{p["s"]}" data-e="{p["e"]}"><div class="hd"><span class="no">{n} · {E(p["sec"])}</span><h3>{E(p["title"])}</h3><span class="br">{E(p["bars"])}</span></div>'
            f'<p class="goal">{E(p["goal"])}</p>'
            + strip_html(rows) +
            f'<div class="ctl"><button type="button" class="play" aria-pressed="false" data-l="▶ Listen ({round(secs)} s)">▶ Listen ({round(secs)} s)</button><button type="button" class="slow" aria-pressed="false">Slow</button></div>'
            f'<div class="rollw"><svg class="roll" style="--b:{p["e"] - p["s"]}" viewBox="0 0 640 150" role="img" aria-label="The notes of {E(p["bars"])} as bars: high notes higher, long notes longer. Coral: right hand. Navy: left hand."></svg></div>'
            f'<ul class="words">{words}</ul>'
            f'<details class="more"><summary>More detail</summary><div>{mark(p["more"])}</div></details>'
            f'<div class="chips">{chips}</div><p class="topr"><a class="rlink" href="#rhythm">↑ Rhythm: how to count it</a> · <a href="{SLUG}-practice.html#{p["id"]}">Practise this piece →</a></p></article>')

def rhythm_html(i, r):
    s, e = r['span']; rows = rows_for('r' + str(i + 1), s, e); r['rows'] = rows
    words = ''.join(f'<li>{mark(w)}</li>' for w in r['words'])
    for k in r['terms']:
        if k not in USED: USED.append(k)
    chips = ''.join(f'<button type="button" class="chip" data-t="{k}">{E(card(k)["name"])}</button>' for k in r['terms'])
    b0, b1 = int(s // 3) + 1, int((e - 1e-6) // 3) + 1
    lab = f'bar {b0}' if b0 == b1 else f'bars {b0}-{b1}'
    cnt = f'<p class="sm">{E(M.COUNT_NOTE)} The word to say lights up.</p>'
    return (f'<div class="rz" id="{r["id"]}" data-s="{s}" data-e="{e}"><span class="no">Rhythm {i + 1} · {E(lab)}</span><h3>{E(r["title"])}</h3>'
            f'<p class="goal">{E(r["goal"])}</p><ul class="words">{words}</ul>'
            + strip_html(rows) +
            f'<div class="gridw"><svg class="grid" role="img" aria-label="The rhythm grid of {E(lab)}: three big beats a bar, each split into small cells; the notes as blocks, right hand coral on top, left hand navy below."></svg></div>{cnt}'
            f'<div class="ctl"><button type="button" class="play" aria-pressed="false" data-l="▶ Play">▶ Play</button>'
            f'<span class="spd" role="group" aria-label="Speed"><button type="button" data-v="slow" aria-pressed="false">Slow</button><button type="button" data-v="steady" aria-pressed="true">As written</button><button type="button" data-v="rubato" aria-pressed="false">With rubato</button></span></div>'
            f'<div class="chips">{chips}</div></div>')

def build():
    rhythm = ''.join(rhythm_html(i, r) for i, r in enumerate(M.RHYTHM_PARTS))
    pieces = ''.join(piece_html(i + 1, p) for i, p in enumerate(M.PIECES))
    know = ''.join(f'<div class="know"><h3>{E(h)}</h3>{"".join("<p>" + mark(x) + "</p>" for x in lines)}<details class="more"><summary>More detail</summary><div>{mark(more)}</div></details></div>' for h, lines, more in M.KNOW)
    W = END
    def pct(a, b): return f'flex:{b - a} 1 0'
    sec_items = [(lab, s, e, k, nm, next(p['id'] for p in M.PIECES if p['s'] >= s)) for lab, s, e, k, nm in M.SECTIONS]
    secs = ''.join(f'<button type="button" data-s="{s}" data-e="{e}" data-go="{go}" style="{pct(s, e)};background:{M.KEYS[k][1]}" title="{E(nm)}" aria-label="{E(lab)}: {E(nm)}">{E(lab)}</button>' for lab, s, e, k, nm, go in sec_items)
    pcs = ''.join(f'<button type="button" data-s="{p["s"]}" data-e="{p["e"]}" data-i="{i}" data-go="{p["id"]}" style="{pct(p["s"], p["e"])}" aria-label="Piece {i + 1}: {E(p["title"])}">{i + 1}</button>' for i, p in enumerate(M.PIECES))
    keys = ''.join(f'<div style="{pct(s, e)};background:{M.KEYS[k][1]}" title="{E(M.KEYS[k][0])}"></div>' for s, e, k in M.KEYSPANS)
    moms = ''.join(f'<span style="left:{b / W * 100:.2f}%" title="{E(w)}">{E(l)}</span>' for b, l, w in M.MOMENTS)
    ruler = ''.join(f'<span style="left:{M.bb(b) / W * 100:.2f}%">{b}</span>' for b in (1, 15, 27, 43, 51, 66, 72))
    keyl = ''.join(f'<span><i style="background:{c}"></i>{E(n)}</span>' for n, c in M.KEYS.values())
    cp = f'{MD}/clips.json'
    clips = json.load(open(cp)) if os.path.exists(cp) else []
    csec = sum(c['s'] for c in clips)
    parts = ''.join(f'<li><button type="button" data-i="{i}">{i + 1}. {E(c["t"])} · {c["s"] // 60}:{c["s"] % 60:02d}</button></li>' for i, c in enumerate(clips))
    for k in M.ALWAYS:
        if k not in USED: USED.append(k)
    cards = {k: card(k) for k in USED}
    allchips = ''.join(f'<button type="button" class="chip" data-t="{k}">{E(cards[k]["name"])}</button>' for k in sorted(USED, key=lambda k: cards[k]['name'].lower()))
    whole_s = dur(0, END)
    data = {'notes': NOTES, 'end': END, 'slow': M.SLOW, 'bpb': 3,
            'rub': sorted(M.TEMPO['map']), 'base': M.BASE, 'steady': sorted((M.STEADY or {'map': [[0, 0], [END, END * 60 / M.BASE]]})['map']),
            'pedal': M.PEDAL or [],
            'pieces': [{'id': p['id'], 't': p['title'], 's': p['s'], 'e': p['e'], 'rows': p['rows'], 'sec': p['sec']} for p in M.PIECES],
            'rhythm': [{'id': r['id'], 's': r['span'][0], 'e': r['span'][1], 'cells': r['cells'], 'rows': r['rows']} for r in M.RHYTHM_PARTS],
            'count': M.COUNT,
            'sections': [{'l': l, 's': s, 'e': e, 'n': nm} for l, s, e, k, nm, go in sec_items], 'pend': W}
    J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    if 'D8' not in SRCUSED: SRCUSED.append('D8')
    js = open(os.path.join(HERE, 'debussy.js')).read()
    qh = ''.join(f'<details><summary>{E(q)}</summary><ul>{"".join("<li>" + E(x) + "</li>" for x in a)}</ul></details>' for q, a in M.QS)
    if M.PROVISIONAL: raise SystemExit('the score data set is missing: no page is built from the provisional data')
    listen = (f'''<section class="box listen" aria-label="Listen first">
<button type="button" class="big" id="go" aria-pressed="false">▶ Listen first ({csec // 60}:{csec % 60:02d})</button>
<p class="sm">The Butler and Clara play the music and talk you through it, in {len(clips)} short parts.</p>
<ol class="parts" id="parts">{parts}</ol>
<div class="cap" id="cap" aria-live="polite"><div class="who" id="who"></div><div class="txt" id="txt"></div><div class="prog"><i></i></div></div>
</section>''' if clips else '<!-- Listen first: clips not built yet -->')
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><!-- HELD: not linked, not in the sitemap. --><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(M.TITLE)} | Piano Butler</title>
<meta name="description" content="{E(M.DESC)}"><link rel="canonical" href="https://thepianobutler.com/analysis/{SLUG}.html">
<meta property="og:title" content="{E(M.TITLE)}"><meta property="og:description" content="{E(M.DESC)}"><meta property="og:type" content="article"><meta property="og:site_name" content="Piano Butler">
<style>{CSS}</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){{try{{gtag('event',n,p||{{}})}}catch(e){{}}}}</script>
</head><body data-piece="{SLUG}">
<header><a class="logo" href="/"><svg viewBox="0 0 40 24" width="34" height="20" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>Piano Butler</a><nav><a href="/">Find pieces</a><a href="/learn/index.html">Learn</a><a href="/practise.html">Practise</a><a href="/printables.html">Print</a></nav></header>
<main>
<div class="modes" role="navigation" aria-label="Mode"><span class="on" aria-current="page">Analysis</span><a href="{SLUG}-practice.html">Practice</a></div>
<div class="kick">Piece analysis</div>
<h1>Clair de lune</h1><p class="by">{E(M.BYLINE)}</p>
<div class="box map tmap" id="tmap" aria-label="The whole piece at a glance"><div class="maph"><div class="mrow sec">{secs}</div><div class="mrow pcs">{pcs}</div></div>
<p>This is the whole piece. We’ll go through it piece by piece, then put it back together.</p></div>

{listen}

<h2 id="know">Know your piece</h2>
{know}

<h2 id="rhythm">Rhythm: how to count it</h2>
<p>The whole piece is in 9/8. The score can look hard, but the rhythm is simpler than it looks. Four short steps: press ▶ and watch the grid. Try all three speeds.</p>
<p class="bar"><span class="lb">How to count</span>Slowly, count every small beat: 1 2 3 4 5 6 7 8 9. At speed, count the three big beats: 1 + a 2 + a 3 + a (say “and” for +).</p>
<p class="lg">In the grid:<i style="background:#e4572e"></i>right hand<i style="background:#26296b"></i>left hand. Each bar has three big beats. Each big beat is split into small cells.</p>
{rhythm}

<h2 id="pieces">Piece by piece</h2>
<p>{len(M.PIECES)} small pieces, in order. Press ▶ to hear one: its bars light up on the score, and the picture below moves with the sound. Tap a bar on the score to play from there.</p>
<p class="lg">In the picture:<i style="background:#e4572e"></i>right hand<i style="background:#26296b"></i>left hand. Higher notes sit higher. Longer notes are longer bars.</p>
{pieces}

<h2 id="whole">The whole piece</h2>
<p>Now put the pieces back together. Press ▶ and watch the map: the part you hear lights up.</p>
<div class="ctl"><button type="button" class="play" id="wplay" aria-pressed="false" data-l="▶ Play the whole piece ({mmss(whole_s)})">▶ Play the whole piece ({mmss(whole_s)})</button></div>
<div class="box map" id="map"><div class="maph">
<div class="mrow sec">{secs}</div>
<div class="mrow pcs">{pcs}</div>
<div class="mrow keys">{keys}</div>
<div class="mrow mom">{moms}</div>
<div class="mrow ruler">{ruler}</div>
<div class="ph"></div>
</div></div>
<p class="keyl"><span>Colours are keys:</span>{keyl}</p>
<p class="sm">The map runs in the order you hear it, left to right. The boxes 1 to {len(M.PIECES)} are the pieces above. The small numbers along the bottom are bar numbers: the piece has 72 bars, with no repeats. Tap a part or a box to go to its piece. While the whole piece plays, a tap jumps the sound there. The parts A, A′, B, C and their names are our reading of the music.</p>
<p class="now" id="now" aria-live="polite"></p>
<div class="bar"><span class="lb">What the whole shows</span>{E(M.WHOLE_LINE)}</div>

<h2 id="practise">Practise it</h2>
<p>Now play it yourself, phrase by phrase: each phrase lit on the score, one hand or both, slowly or at speed, with a steady count.</p>
<p class="topr"><a href="{SLUG}-practice.html">Open practice mode →</a></p>

<h2 id="terms">Every word on this page</h2>
<p class="sm">Tap a word for its card: what it means, where it is in the piece, and its sound.</p>
<div class="chips">{allchips}</div>

<h2>Check yourself</h2>
<div class="qs">{qh}</div>

<details class="more"><summary>The score, and how the sound was made</summary><div>
<p>The score on this page is our own engraving. Every note comes from the first edition (E. Fromont, Paris, 1905, plate E. 1404 F.; public domain): we started from a public-domain encoding of it (Mutopia), checked and corrected it bar by bar against a scan of that edition and a second public-domain source, and engraved it with LilyPond. Each bar is cut at its own bar lines.</p>
<p>The sound: the page plays those notes with our piano samples. The sustain pedal and the small stretches of time (rubato) are our suggestion: the 1905 edition prints no pedal marks and no metronome number. Base speed: {M.BASE:g} big beats a minute. The Butler and Clara are computer voices.</p>
</div></details>
{C.sources_html(SRCUSED, card_srcs=[c.get('src','') for c in cards.values()])}
<p class="note">Every fact on this page comes from the sources above; what could not be confirmed is left out.</p>
</main>
<div class="sh" id="sh" role="dialog" aria-modal="true" aria-labelledby="shh"><div class="pn"><button type="button" class="x" id="shx" aria-label="Close">×</button><div id="shc"></div></div></div>
<script type="application/json" id="data">{J(data)}</script>
<script type="application/json" id="cards">{J(cards)}</script>
<script type="application/json" id="clips">{J(clips)}</script>
<script>{js}</script>
</body></html>'''

if __name__ == '__main__':
    h = build()
    open(f'{SITE}/analysis/{SLUG}.html', 'w').write(h)
    print('wrote', len(h), 'bytes;', len(USED), 'cards;', len(os.listdir(MD)), 'media files')
