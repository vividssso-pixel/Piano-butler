#!/usr/bin/env python3
"""THE MODEL piece analysis page (nightly run 16 Dec 2026; Director's note 16 Dec 00:37; recipe: MODEL.md).
Writes analysis/mozart-rondo-sonata-c-major-k545.html, HELD (robots noindex, nofollow; no sitemap line; no link), and
its media in analysis/media/<slug>/model/: one score excerpt per row of each piece (cut from the 1878 scan),
the storybook clips (model_audio.py). The Bach and Chopin pages stay with make_pages.py.
Usage: model_page.py <site dir>"""
import sys, os, json, html, re, importlib
from PIL import Image
SITE = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
MODNAME = sys.argv[2] if len(sys.argv) > 2 else os.environ.get('PB_MODEL', 'model_mozart')   # 16 Dec: the piece is a parameter
M = importlib.import_module(MODNAME)
from terms import T
from scores import SCORES
MOZART = SCORES[M.SLUG]   # the edition's geometry (name kept from the first piece)
BPB = getattr(M, 'BPB', 2); PICK = getattr(M, 'PICK', 1)   # crotchet beats a bar; beats before bar 1
E = html.escape
SLUG = M.SLUG; MD = f'{SITE}/analysis/media/{SLUG}/model'; os.makedirs(MD, exist_ok=True)
CSS0 = re.search(r"CSS = r'''(.*?)'''", open(os.path.join(HERE, 'make_pages.py')).read(), re.S).group(1)
NOTES = json.load(open(os.path.join(HERE, getattr(M, 'NOTES_FILE', 'rondo/notes.json'))))

# ---------- the cards: plain line first ----------
KID_MOZ = {  # plain words for the cards from terms.py (her 23:31: a 7-year-old must follow); the fuller line stays under it
 'upbeat': 'Notes that come before the first full bar, like a run-up.',
 'staccato': 'A dot over or under a note: play it short and light.',
 'slur': 'A curved line over notes: play them smoothly, joined together.',
 'phrase': 'A musical sentence: a few bars that belong together.',
 'semiquaver': 'A fast note: four of them fit in one beat.',
 'dyn': 'Letters for loud and soft. p is soft, mf is half loud, f is loud.',
 'repeat': 'Two dots by a thick line: go back and play it again.',
 'legato': 'Smooth: each note joined to the next.',
 'sharp': '♯ makes a note a little higher: play the very next piano key up, often a black one. ♮ takes it back.',
 'clefchange': 'A new clef in the middle of a line: the hand has moved higher or lower.',
 'rondo': 'A piece where one tune keeps coming back, with other music in between.',
 'sf': 'One note played suddenly strong.',
 'sfp': 'One strong note, then soft straight away.',
 'hairpin': 'A long wedge: opening means get louder, closing means get softer.',
 'cresc': 'Get louder, little by little.',
 'fermata': 'A pause sign: hold on, wait a little, then go on.',
 'pocof': 'A little loud.',
 'coda': 'The ending part of a piece.',
 'sonata': 'A piece in several parts, for one or two players.',
 'movement': 'One of the parts of a sonata. Each part is a piece of its own.',
 'classical': 'The time of Mozart, about 1750 to 1820: clear tunes, tidy phrases.',
 'mozartlist': 'The notebook where Mozart wrote down each new piece and its date.',
 'allegretto': 'Fairly fast: a little slower than allegro.',
 'allegro': 'Fast and lively.',
 'symphony': 'A big piece for a whole orchestra, in several parts.',
}
PIECEX_MOZ = {'upbeat': (0, 1), 'staccato': (1, 5), 'slur': (M.bb(2, 2), M.bb(4, 2)), 'phrase': (0, M.bb(4, 2)),
          'repeat': (M.bb(6), M.bb(8, 2)), 'legato': (M.bb(8, 2), M.bb(10, 2)), 'sharp': (M.bb(8, 2), M.bb(9, 2)),
          'rondo': (M.bb(20, 2), M.bb(22, 2)), 'sf': (M.bb(34), M.bb(36)), 'sfp': (M.bb(44), M.bb(45)), 'cresc': (M.bb(50), M.bb(52)),
          'fermata': (M.bb(51), M.bb(53)), 'pocof': (M.bb(52, 2), M.bb(54, 2)), 'coda': (M.bb(60, 2), M.bb(64)),
          'semiquaver': (M.bb(2, 2), M.bb(4)), 'dyn': (0, M.bb(5)), 'hairpin': (M.bb(46), M.bb(47)), 'clefchange': (M.bb(12, 2), M.bb(14, 2))}
WHERE_MOZ = {'upbeat': 'Before bar 1', 'staccato': 'The chords in bars 1-2', 'slur': 'Bars 2-4', 'phrase': 'Bars 1-4, then 5-8',
         'repeat': 'Bar 8', 'legato': 'Bar 8 (left hand) and bar 60', 'sharp': 'F♯ in bar 8', 'rondo': 'The tune comes back in bar 20',
         'sf': 'Bar 35', 'sfp': 'Bar 44', 'cresc': 'Bar 51', 'fermata': 'Bar 52', 'pocof': 'Bar 52', 'coda': 'From bar 60',
         'semiquaver': 'The runs in bars 2-4', 'dyn': 'mf before bar 1, p in bar 2, f in bar 4', 'hairpin': 'Bar 46', 'clefchange': 'Bars 12-14, left hand'}
KID = dict(KID_MOZ); KID.update(getattr(M, 'KID', {}))
PIECEX = getattr(M, 'CARD_BARS', PIECEX_MOZ if MODNAME == 'model_mozart' else {})
WHERE = getattr(M, 'CARD_WHERE', WHERE_MOZ if MODNAME == 'model_mozart' else {})
def card(k):
    if k in M.NEW_TERMS:
        n = M.NEW_TERMS[k]; c = {'name': n['name'], 'kid': n['kid'], 'what': n['what'], 'src': n['src'], 'where': n['where']}
        if n['piece']: c['bars'] = list(n['piece'])
        return c
    t = T[k]; c = {'name': t['name'], 'kid': KID.get(k, t['what']), 'what': t['what'], 'src': t['src'], 'other': t.get('other', ''),
                   'facts': t.get('facts', [])}
    if k in WHERE: c['where'] = WHERE[k]
    if k in PIECEX: c['bars'] = list(PIECEX[k])
    elif t.get('sound') and not isinstance(t['sound'], dict): c['snd'] = t['sound']
    return c

# ---------- markup ----------
USED = []
def mark(s):
    def tm(m):
        k, txt = m.group(1), m.group(2)
        if k not in T and k not in M.NEW_TERMS: raise SystemExit(f'unknown term {k}')
        if k not in USED: USED.append(k)
        return f'<button type="button" class="tm" data-t="{k}">{txt}</button>'
    s = re.sub(r'\[([a-z0-9]+)\|([^\]]+)\]', tm, s)
    s = re.sub(r'#([MBCP][0-9]+b?)', r'source list \1', s)
    return s

# ---------- score excerpts: rows of whole bars cut from the 1878 scan ----------
SC = [Image.open(os.path.join(HERE, 'score-pages', f'{p}.png')).convert('L') for p in MOZART['pages']]
def bar_segments(b):
    out = []; syss = [(i, s) for i, s in enumerate(MOZART['systems']) if b in s['bars']]
    for k, (i, s) in enumerate(syss):
        j = s['bars'].index(b); x0, x1 = s['xs'][j], s['xs'][j + 1]
        if b == 0: bs, be = 0, PICK
        else:
            bs = M.bb(b); be = bs + BPB
            if len(syss) == 2: bs, be = (bs, bs + BPB / 2) if k == 0 else (bs + BPB / 2, bs + BPB)
        out.append((i, x0, x1, bs, be, b))
    return out
NBARS = max(b for sy in MOZART['systems'] for b in sy['bars'])
SEGS = [seg for b in range(0 if PICK else 1, NBARS + 1) for seg in bar_segments(b)]
def valley(page, ya, yb):
    """The emptiest row between two systems (fewest dark pixels; the middle one of a tie): cut there, so a slur arching
    up from the system below or a 'legato' under the system above stays with its own system."""
    im = SC[page]; px = im.load(); best = None
    for y in range(ya + 6, yb - 6):
        n = sum(1 for x in range(100, im.width - 100, 2) if px[x, y] < 140)
        if best is None or n < best[0]: best = (n, [y])
        elif n == best[0]: best[1].append(y)
    ys = best[1]; runs = [[ys[0]]]
    for y in ys[1:]:
        if y == runs[-1][-1] + 1: runs[-1].append(y)
        else: runs.append([y])
    r = max(runs, key=len); return r[len(r) // 2]
def sys_band(si):
    """The scan rows that belong to system si: never past halfway to the next system on the page (its slurs, its
    'legato'), the page's title / page number / plate line kept out by tighter pads at the page's top and foot."""
    S = MOZART['systems']; sy = S[si]
    prev = S[si - 1] if si and S[si - 1]['page'] == sy['page'] else None
    nxt = S[si + 1] if si + 1 < len(S) and S[si + 1]['page'] == sy['page'] else None
    PT, PB = getattr(M, 'PADS', ((36, 20), (36, 20)))[min(sy['page'], 1)]
    top = valley(sy['page'], prev['y1'], sy['y0']) if prev else sy['y0'] - PT   # p. 180: keep 'Allegretto.', not 'RONDO.'; p. 181: not the page number (rows 62-77)
    bot = valley(sy['page'], sy['y1'], nxt['y0']) if nxt else sy['y1'] + PB   # above the plate line 'W. A. M. 545.' (rows 1432 / 1416)
    return max(0, max(top, sy['y0'] - 52)), min(SC[sy['page']].height, min(bot, sy['y1'] + 44))
# One strip per piece (her 16 Dec 10:42, Director's note 10:44): one tile per bar, cut at the bar lines, every tile at
# the SAME scale (so every staff is the same height), in bar order with no gaps or repeats; a line break only where the
# edition's own system breaks; on a phone the tiles wrap at bar lines, never shrink.
SCALE_WIDE, SCALE_PHONE = 0.9, 0.76   # display px per scan px (1228-px pages); CSS --s, see .exs. Wide: at most 0.9,
LINE_W = 680                           # less when the piece's longest system line would not fit the 680-px column
# At the start of a system the bar line is followed by the clefs (and, in system 1, the 2/4): the light and the moving
# line start after them, where the first note is (scan px, measured on score-pages: 2/4 ends at x 224, clefs about 45 px).
CLEFW = {i: (65 if i == 0 else 45) for i in range(len(MOZART['systems']))}
def rows_for(pid, s, e):
    segs = [g for g in SEGS if g[4] > s and g[3] < e]
    # trim blank scan above and below each system, the same for all its tiles in this piece (tiles stay level)
    YB = {}
    for si in sorted({g[0] for g in segs}):
        sy = MOZART['systems'][si]; im = SC[sy['page']]
        xs = [g for g in segs if g[0] == si]; xa = 40 if xs[0][1] == sy['xs'][0] else xs[0][1]; xb = xs[-1][2] + 5
        Y0, Y1 = sys_band(si)
        band = im.crop((xa, Y0, xb, Y1)); W_, H_ = band.size; px = band.load()
        ink = [y for y in range(H_) if sum(1 for x in range(W_) if px[x, y] < 140) >= 4]   # rows with real ink, not specks
        YB[si] = (max(Y0, Y0 + ink[0] - 6), min(Y1, Y0 + ink[-1] + 7)) if ink else (Y0, Y1)   # never past the band
    out = []
    for n, g in enumerate(segs):
        sy = MOZART['systems'][g[0]]; im = SC[sy['page']]
        first = g[1] == sy['xs'][0]
        nxt = segs[n + 1] if n + 1 < len(segs) else None
        cont = nxt is not None and nxt[0] == g[0] and nxt[1] == g[2]
        if first:   # start at the brace: the first column left of the first bar line that holds ink
            cols = im.crop((20, sy['y0'], g[1], sy['y1'])); cw, ch = cols.size; cp = cols.load()
            inkx = [x for x in range(cw) if sum(1 for y in range(ch) if cp[x, y] < 140) >= 3]
            X0 = 20 + inkx[0] - 4 if inkx else 40
        else: X0 = g[1] - 1
        X1 = g[2] - 1 if cont else min(im.width, g[2] + 5)
        Y0, Y1 = YB[g[0]]
        crop = im.crop((X0, Y0, X1, Y1)); fn = f'{pid}-{n + 1}.webp'
        crop.save(f'{MD}/{fn}', 'WEBP', quality=82)
        out.append({'src': f'media/{SLUG}/model/{fn}', 'w': crop.width, 'h': crop.height, 'sys': g[0], 'bar': g[5],
                    'bars': [[g[3], g[4], round(g[1] - X0 + (CLEFW[g[0]] if first else 0)), round(g[2] - X0), g[5]]]})
    return out

# The pause sign (bar 52, beat 1: the rest under the fermata) is held: its beat lasts 1 + 2 beats (her 15 Dec: 'we wait').
HOLDS = list(getattr(M, 'HOLDS', []))
def held(s, e): return sum(x for h, x in HOLDS if s <= h < e)

# ---------- page ----------
CSS = CSS0 + r'''
.sm{font-size:14.5px;color:var(--soft)}
.modes{display:inline-flex;border:1.5px solid var(--navy);border-radius:999px;overflow:hidden;margin:2px 0 14px}
.modes a,.modes span{font:700 14.5px Inter,system-ui,sans-serif;padding:8px 16px;min-height:40px;display:inline-flex;align-items:center;color:var(--navy);text-decoration:none}
.modes .on{background:var(--navy);color:#fff}
.modes{position:sticky;top:8px;z-index:5;background:#fff}
.topr{font-size:14.5px;margin:2px 0 4px}.topr a{color:var(--coral);font-weight:700}
.know{margin:0 0 6px}.know h3{font-size:17px;margin:18px 0 4px}
details.more{margin:4px 0 0}details.more>summary{font-size:14px;color:var(--soft);cursor:pointer;min-height:32px;padding:4px 0}
details.more>div{font-size:15px;color:var(--soft);padding:2px 0 6px}
.pc{border-top:1px solid var(--line);padding:22px 0 8px;margin:0}
.pc .hd{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}.pc .no{font-weight:800;color:var(--coral);font-size:14px}
.pc h3{font-family:PF;font-size:21px;margin:0}.pc .br{font-size:14px;color:var(--soft)}
.exs{--s:var(--sw,{SCALE_WIDE});display:flex;flex-wrap:wrap;align-items:flex-start;row-gap:10px;margin:10px 0 8px;padding:8px 8px;background:#fff;border:1px solid var(--line);border-radius:8px}
@media(max-width:520px){.exs{--s:{SCALE_PHONE};padding:8px 4px}}
.exs .sb{flex-basis:100%;height:0}
.ex{position:relative;flex:none;width:calc(var(--w) * var(--s) * 1px);max-width:100%;background:#fff;overflow:hidden}
.ex img{display:block;width:100%;height:auto}
.ex .lt{position:absolute;top:0;bottom:0;background:rgba(228,87,46,.16);border-left:2px solid rgba(228,87,46,.55);display:none}
.ex .ph{position:absolute;top:4%;bottom:4%;width:3px;background:var(--coral);border-radius:2px;display:none}
.ctl{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:6px 0}
.play{font:700 16px Inter,system-ui,sans-serif;border:0;border-radius:12px;background:var(--coral);color:#fff;min-height:46px;padding:0 18px;cursor:pointer}
.play[aria-pressed=true]{background:var(--navy)}
.slow{font:600 14.5px Inter,system-ui,sans-serif;border:1.5px solid var(--navy);background:#fff;color:var(--navy);border-radius:999px;min-height:40px;padding:0 14px;cursor:pointer}
.slow[aria-pressed=true]{background:var(--navy);color:#fff}
.roll{display:block;width:100%;height:auto;margin:6px 0 2px;background:#fff;border:1px solid var(--line);border-radius:8px}
.rollw{overflow-x:auto}@media(max-width:520px){.roll{min-width:calc(var(--b) * 24px)}}
.lg{font-size:13px;color:var(--soft);margin:0 0 8px}.lg i{display:inline-block;width:14px;height:8px;border-radius:3px;margin:0 4px 0 8px;vertical-align:middle}
.words{margin:6px 0 0;padding:0;list-style:none}.words li{margin:0 0 6px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}
.chip{font:600 14px Inter,system-ui,sans-serif;border:1px solid var(--line);background:#fff;color:var(--navy);border-radius:999px;padding:6px 12px;min-height:36px;cursor:pointer}
.map{margin:10px 0 6px}.mrow{display:flex;gap:2px;margin:0 0 3px;position:relative}
.mrow button,.mrow div{border:0;border-radius:6px;min-height:40px;padding:2px 4px;font:700 14px Inter,system-ui,sans-serif;color:var(--navy);cursor:pointer;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
.mrow.sec button{min-height:48px;font-size:16px}
.mrow.pcs button{background:#fff;border:1px solid var(--line);font-size:12.5px;min-height:34px;padding:0}
.mrow button.on{outline:3px solid var(--coral);outline-offset:-3px}
.mrow.keys div{min-height:18px;padding:0;cursor:default;border-radius:3px}
.mrow.mom{height:30px}.mrow.mom span{position:absolute;top:0;transform:translateX(-50%);font-size:11.5px;font-weight:700;color:var(--coral);white-space:nowrap}
.mrow.mom span:before{content:'';display:block;width:2px;height:10px;background:var(--coral);margin:0 auto 1px}
.mrow.ruler{height:18px}.mrow.ruler span{position:absolute;font-size:11px;color:var(--soft);transform:translateX(-50%)}.mrow.ruler span:first-child{transform:none}.mrow.ruler span:last-child{transform:translateX(-100%)}
.maph{position:relative}.maph .ph{position:absolute;top:0;bottom:0;width:3px;background:var(--coral);border-radius:2px;display:none;pointer-events:none}
.keyl{font-size:13.5px;color:var(--soft);display:flex;flex-wrap:wrap;gap:4px 12px;margin:4px 0 8px}.keyl i{display:inline-block;width:18px;height:12px;border-radius:3px;margin-right:5px;vertical-align:middle;border:1px solid var(--line)}
.maph{margin:0 -4px}@media(max-width:520px){.map{padding:12px 8px}.mrow{gap:1px}.mrow.sec button{font-size:14px;padding:0;text-overflow:clip}.mrow.pcs button{font-size:10.5px;letter-spacing:-.3px;text-overflow:clip}.mrow.mom span{font-size:10.5px}}
.now{font-weight:700;min-height:1.6em;margin:6px 0}
.sh .kid{font-size:18px;font-weight:600}
.glance{margin:6px 0 18px}.glance .gl{margin:0 0 4px}.map0{margin:6px 0 4px}.map0 .mrow.sec button{min-height:40px}.sh .snd{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}
'''
CSS = CSS.replace('{SCALE_WIDE}', str(SCALE_WIDE)).replace('{SCALE_PHONE}', str(SCALE_PHONE))

def piece_html(n, p):
    rows = rows_for(p['id'], p['s'], p['e']); p['rows'] = rows
    lines = {}
    for r in rows: lines[r['sys']] = lines.get(r['sys'], 0) + r['w']
    sw = min(SCALE_WIDE, LINE_W / max(lines.values()))
    exs = ''
    for i, r in enumerate(rows):
        if i and r['sys'] != rows[i - 1]['sys']: exs += '<span class="sb" aria-hidden="true"></span>'
        lab = 'the upbeat' if r['bar'] == 0 else f'bar {r["bar"]}'
        exs += f'<div class="ex" data-r="{i}" style="--w:{r["w"]}"><img src="{r["src"]}" width="{r["w"]}" height="{r["h"]}" alt="The score, {lab}" loading="lazy"><div class="lt"></div><div class="ph"></div></div>'
    words = ''.join(f'<li>{mark(w)}</li>' for w in p['words'])
    chips = ''.join(f'<button type="button" class="chip" data-t="{k}">{E(card(k)["name"])}</button>' for k in p['terms'])
    for k in p['terms']:
        if k not in USED: USED.append(k)
    secs = (p['e'] - p['s'] + held(p['s'], p['e'])) * 60 / M.TEMPO
    return (f'<article class="pc" id="{p["id"]}" data-s="{p["s"]}" data-e="{p["e"]}"><div class="hd"><span class="no">{n} · {E(p["sec"])}</span><h3>{E(p["title"])}</h3><span class="br">{E(p["bars"])}</span></div>'
            f'<div class="exs" style="--sw:{sw:.3f}">{exs}</div>'
            f'<div class="ctl"><button type="button" class="play" aria-pressed="false" data-l="▶ Listen ({round(secs)} s)">▶ Listen ({round(secs)} s)</button><button type="button" class="slow" aria-pressed="false">Slow</button></div>'
            f'<div class="rollw"><svg class="roll" style="--b:{p["e"] - p["s"]}" viewBox="0 0 640 150" role="img" aria-label="The notes of {E(p["bars"])} as bars: high notes higher, long notes longer. Coral: right hand. Navy: left hand."></svg></div>'
            f'<ul class="words">{words}</ul>'
            f'<details class="more"><summary>More detail</summary><div>{mark(p["more"])}</div></details>'
            f'<div class="chips">{chips}</div>' + (f'<p class="topr"><a href="{SLUG}-practice.html#{p["id"]}">Practise this piece →</a></p>' if getattr(M, 'PRACTICE', True) else '') + '</article>')

def heard():
    """The order you HEAR the score in: a list of (s, e) score-beat segments (repeats unfolded), and their offsets."""
    H = list(getattr(M, 'HEARD', [(0, M.END)])); off = []; x = 0
    for s, e in H: off.append(x); x += e - s
    return H, off, x
def spans(s, e):
    """Every heard occurrence of score beats s-e: (heard start, heard end, occurrence index)."""
    H, off, W = heard(); out = []
    for i, (a, b) in enumerate(H):
        lo, hi = max(s, a), min(e, b)
        if hi > lo: out.append((off[i] + lo - a, off[i] + hi - a, i))
    return out
def first_at(b):
    H, off, W = heard()
    for i, (a, z) in enumerate(H):
        if a <= b <= z: return off[i] + b - a
    return 0
def fmt(sec): sec = round(sec); return f'{sec // 60}:{sec % 60:02d}'

def compact_map(sec_items, pc_items):
    """Her 16 Dec 13:51 / Director 13:52: the whole at a glance, at the top: sections and piece boxes only."""
    def pct(a, b): return f'flex:{b - a} 1 0'
    secs = ''.join(f'<button type="button" data-s="{s}" data-e="{e}" data-go="{go}" style="{pct(s, e)};background:{M.KEYS[k][1]}" title="{E(nm)}" aria-label="{E(lab)}: {E(nm)}">{E(lab)}</button>' for lab, s, e, k, nm, go in sec_items)
    pcs = ''.join(f'<button type="button" data-s="{s}" data-e="{e}" data-i="{i}" data-go="{M.PIECES[i]["id"]}" style="{pct(s, e)}" aria-label="Piece {i + 1}: {E(M.PIECES[i]["title"])}">{i + 1}</button>' for i, s, e in pc_items)
    return f'<div class="box map map0" id="map0"><div class="maph"><div class="mrow sec">{secs}</div><div class="mrow pcs">{pcs}</div><div class="ph"></div></div></div>'

def build():
    P = M.PAGE
    pieces = ''.join(piece_html(i + 1, p) for i, p in enumerate(M.PIECES))
    know = ''.join(f'<div class="know"><h3>{E(h)}</h3>{"".join("<p>" + mark(x) + "</p>" for x in lines)}<details class="more"><summary>More detail</summary><div>{mark(more)}</div></details></div>' for h, lines, more in M.KNOW)
    H, OFF, W = heard()
    def pct(a, b): return f'flex:{b - a} 1 0'
    seen = {}
    sec_items = []
    for lab, s, e, k, nm in M.SECTIONS:
        go = next(p['id'] for p in M.PIECES if p['s'] >= s)
        for hs, he, i in spans(s, e):
            again = (s, e) in seen; seen[(s, e)] = 1
            sec_items.append((lab, hs, he, k, nm + (' (the repeat)' if again else ''), go))
    sec_items.sort(key=lambda x: x[1])   # reviewer 16 Dec: buttons and D.sections in heard order
    pc_items = sorted([(i, hs, he) for i, p in enumerate(M.PIECES) for hs, he, _ in spans(p['s'], p['e'])], key=lambda x: x[1])
    secs = ''.join(f'<button type="button" data-s="{s}" data-e="{e}" data-go="{go}" style="{pct(s, e)};background:{M.KEYS[k][1]}" title="{E(nm)}" aria-label="{E(lab)}: {E(nm)}">{E(lab)}</button>' for lab, s, e, k, nm, go in sec_items)
    pcs = ''.join(f'<button type="button" data-s="{s}" data-e="{e}" data-i="{i}" data-go="{M.PIECES[i]["id"]}" style="{pct(s, e)}" aria-label="Piece {i + 1}: {E(M.PIECES[i]["title"])}">{i + 1}</button>' for i, s, e in pc_items)
    kspans = sorted([(hs, he, k) for s, e, k in M.KEYSPANS for hs, he, _ in spans(s, e)])
    merged = []
    for s, e, k in kspans:
        if merged and merged[-1][2] == k and abs(merged[-1][1] - s) < 1e-9: merged[-1] = (merged[-1][0], e, k)
        else: merged.append((s, e, k))
    keys = ''.join(f'<div style="{pct(s, e)};background:{M.KEYS[k][1]}" title="{E(M.KEYS[k][0])}"></div>' for s, e, k in merged)
    mpos = [(first_at(m[0]), m[1], m[2]) for m in M.MOMENTS] + [(hs, m[1], m[2]) for m in M.MOMENTS if len(m) > 3 and m[3] == 'all' for hs, he, i in spans(m[0], m[0] + 0.01)[1:]]
    moms = ''.join(f'<span style="left:{x / W * 100:.2f}%" title="{E(w)}">{E(l)}</span>' for x, l, w in sorted(mpos))
    rl = sorted([(hs, b) for b in M.RULER for hs, he, _ in spans(M.bb(b), M.bb(b) + 0.01)] + [(first_at(M.bb(b)), b) for b in getattr(M, 'RULER_END', [])])
    ruler = ''.join(f'<span style="left:{x / W * 100:.2f}%">{b}</span>' for x, b in rl)
    keyl = ''.join(f'<span><i style="background:{c}"></i>{E(n)}</span>' for n, c in M.KEYS.values())
    clips = json.load(open(f'{MD}/clips.json'))
    csec = sum(c['s'] for c in clips)
    parts = ''.join(f'<li><button type="button" data-i="{i}">{i + 1}. {E(c["t"])} · {c["s"] // 60}:{c["s"] % 60:02d}</button></li>' for i, c in enumerate(clips))
    for k in P['always_cards']:
        if k not in USED: USED.append(k)
    cards = {k: card(k) for k in USED}
    allchips = ''.join(f'<button type="button" class="chip" data-t="{k}">{E(cards[k]["name"])}</button>' for k in sorted(USED, key=lambda k: cards[k]['name'].lower()))
    whole_s = (W + sum(held(a, b) for a, b in H)) * 60 / M.TEMPO
    data = {'notes': NOTES, 'tempo': M.TEMPO, 'slow': M.SLOW, 'end': M.END, 'heard': [list(h) for h in H], 'bpb': BPB, 'pick': PICK,
            'home': P.get('home', ''), 'rollcap': getattr(M, 'ROLL_WRITTEN', False),
            'pieces': [{'id': p['id'], 't': p['title'], 's': p['s'], 'e': p['e'], 'rows': p['rows'], 'sec': p['sec']} for p in M.PIECES],
            'sections': [{'l': l, 's': s, 'e': e, 'n': nm} for l, s, e, k, nm, go in sec_items], 'pend': W, 'holds': [list(h) for h in HOLDS]}
    J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    js = open(os.path.join(HERE, 'model.js')).read()
    qh = ''.join(f'<details><summary>{E(q)}</summary><ul>{"".join("<li>" + E(x) + "</li>" for x in a)}</ul></details>' for q, a in P['qs'])
    modes = f'<div class="modes" role="navigation" aria-label="Mode"><span class="on" aria-current="page">Analysis</span><a href="{SLUG}-practice.html">Practice</a></div>' if getattr(M, 'PRACTICE', True) else ''
    wl = f'{P["whole_btn"]} ({fmt(whole_s)})'
    top = (f'<section class="glance" aria-label="The whole piece at a glance"><p class="gl">{E(P.get("glance", "This is the whole piece. We’ll go through it piece by piece, then put it back together."))}</p>'
           f'{compact_map(sec_items, pc_items)}'
           f'<div class="ctl"><button type="button" class="play" id="wplay0" aria-pressed="false" data-l="▶ Listen to the whole piece first ({fmt(whole_s)})">▶ Listen to the whole piece first ({fmt(whole_s)})</button></div>'
           f'<p class="now" id="now0" aria-live="polite"></p></section>')
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><!-- HELD: {E(P["held_note"])}: not linked, not in the sitemap --><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(P["title"])} | Piano Butler</title>
<meta name="description" content="{E(P["desc"])}"><link rel="canonical" href="https://thepianobutler.com/analysis/{SLUG}.html">
<meta property="og:title" content="{E(P["title"])}"><meta property="og:description" content="{E(P["desc"])}"><meta property="og:type" content="article"><meta property="og:site_name" content="Piano Butler">
<style>{CSS}</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){{try{{gtag('event',n,p||{{}})}}catch(e){{}}}}</script>
</head><body data-piece="{SLUG}">
<header><a class="logo" href="/"><svg viewBox="0 0 40 24" width="34" height="20" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>Piano Butler</a><nav><a href="/">Find pieces</a><a href="/learn/index.html">Learn</a><a href="/practise.html">Practise</a><a href="/printables.html">Print</a></nav></header>
<main>
{modes}
<div class="kick">Piece analysis · <button type="button" class="tm" data-t="{P["period_term"]}">{E(P["period"])}</button></div>
<h1>{E(P["h1"])}</h1><p class="by">{E(P["by"])}</p>
<p class="lead">{E(P["lead"])}</p>
{top}

<section class="box listen" aria-label="Listen first">
<button type="button" class="big" id="go" aria-pressed="false">▶ Listen with the Butler and Clara ({csec // 60}:{csec % 60:02d})</button>
<p class="sm">{E(P["listen_sub"])}</p>
<ol class="parts" id="parts">{parts}</ol>
<div class="cap" id="cap" aria-live="polite"><div class="who" id="who"></div><div class="txt" id="txt"></div><div class="prog"><i></i></div></div>
</section>

<h2 id="know">Know your piece</h2>
{know}

<h2 id="pieces">Piece by piece</h2>
<p>{E(P["pieces_intro"])}</p>
<p class="lg">In the picture:<i style="background:#e4572e"></i>right hand<i style="background:#26296b"></i>left hand. Higher notes sit higher. Longer notes are longer bars.</p>
{pieces}

<h2 id="whole">The whole piece</h2>
<p>Now put the pieces back together. Press ▶ and watch the map: the part you hear lights up.</p>
<div class="ctl"><button type="button" class="play" id="wplay" aria-pressed="false" data-l="{wl}">{wl}</button></div>
<div class="box map" id="map"><div class="maph">
<div class="mrow sec">{secs}</div>
<div class="mrow pcs">{pcs}</div>
<div class="mrow keys">{keys}</div>
<div class="mrow mom">{moms}</div>
<div class="mrow ruler">{ruler}</div>
<div class="ph"></div>
</div></div>
<p class="keyl"><span>Colours are keys:</span>{keyl}</p>
<p class="sm">{E(P["map_note"])}</p>
<p class="now" id="now" aria-live="polite"></p>
<div class="bar"><span class="lb">What the whole shows</span>{E(P["whole_shows"])}</div>

<h2 id="terms">Every word on this page</h2>
<p class="sm">Tap a word for its card: what it means, where it is in the piece, and its sound.</p>
<div class="chips">{allchips}</div>

<h2>Check yourself</h2>
<div class="qs">{qh}</div>

<details class="more"><summary>The whole score, and how the sound was made</summary><div>
{P["credit_html"]}
</div></details>
<p class="note">Facts are checked against the sources listed for this page; nothing is guessed.</p>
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
    print('wrote', len(h), 'bytes;', len(USED), 'cards')
