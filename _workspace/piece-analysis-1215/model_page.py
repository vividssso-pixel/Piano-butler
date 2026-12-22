#!/usr/bin/env python3
"""THE MODEL piece analysis page (nightly run 16 Dec 2026; Director's note 16 Dec 00:37; recipe: MODEL.md).
Writes analysis/mozart-rondo-sonata-c-major-k545.html, HELD (robots noindex, nofollow; no sitemap line; no link), and
its media in analysis/media/<slug>/model/: one score excerpt per row of each piece (cut from the 1878 scan),
the storybook clips (model_audio.py). The Bach and Chopin pages stay with make_pages.py.
Usage: model_page.py <site dir>"""
import sys, os, json, html, re
from PIL import Image
SITE = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import model_mozart as M
import cite as C
SRCUSED = []
from terms import T
from scores import MOZART
sys.path.insert(0, os.path.join(HERE, 'onepage'))
import topmap as TM
from signs import unfold
E = html.escape
SLUG = M.SLUG; MD = f'{SITE}/analysis/media/{SLUG}/model'; os.makedirs(MD, exist_ok=True)
CSS0 = re.search(r"CSS = r'''(.*?)'''", open(os.path.join(HERE, 'make_pages.py')).read(), re.S).group(1)
NOTES = json.load(open(os.path.join(HERE, 'rondo', 'notes.json')))

# ---------- the cards: plain line first ----------
KID = {  # plain words for the cards from terms.py (her 23:31: a 7-year-old must follow); the fuller line stays under it
 'upbeat': 'Notes that come before the first full bar, like a run-up.',
 'staccato': 'A dot over or under a note: play it short and light.',
 'slur': 'A curved line over notes: play them smoothly, joined together.',
 'phrase': 'A group of bars that belong together, like a sentence in words.',
 'semiquaver': 'A fast note: four of them fit in one beat.',
 'dyn': 'Letters for loud and soft. p is soft, mf is half loud, f is loud.',
 'repeat': 'Two dots by a thick line: go back and play it again.',
 'legato': 'Smooth: each note joined to the next.',
 'sharp': '♯ makes a note a little higher: play the very next piano key up, often a black one. ♮ takes it back.',
 'clefchange': 'A new clef in the middle of a line: the hand has moved higher or lower.',
 'rondo': 'A form where one theme keeps coming back, with other sections in between.',
 'sf': 'One note played suddenly strong.',
 'sfp': 'One strong note, then soft straight away.',
 'hairpin': 'A long wedge: opening means get louder, closing means get softer.',
 'cresc': 'Get louder, little by little.',
 'fermata': 'A pause sign: hold on, wait a little, then go on.',
 'pocof': 'A little loud.',
 'coda': 'The last section of a piece.',
 'sonata': 'A piece in several parts, for one or two players.',
 'movement': 'One of the parts of a sonata. Each part is a piece of its own.',
 'classical': 'The period of Haydn and Mozart: clear melodies, balanced phrases.',
 'mozartlist': 'The notebook where Mozart wrote down each new piece and its date.',
 'allegretto': 'Fairly fast: a little slower than allegro.',
 'allegro': 'Fast and lively.',
 'symphony': 'A big piece for a whole orchestra, in several parts.',
}
PIECEX = {'upbeat': (0, 1), 'staccato': (1, 5), 'slur': (M.bb(2, 2), M.bb(4, 2)), 'phrase': (0, M.bb(4, 2)),
          'repeat': (M.bb(6), M.bb(8, 2)), 'legato': (M.bb(8, 2), M.bb(10, 2)), 'sharp': (M.bb(8, 2), M.bb(9, 2)),
          'rondo': (M.bb(20, 2), M.bb(22, 2)), 'sf': (M.bb(34), M.bb(36)), 'sfp': (M.bb(44), M.bb(45)), 'cresc': (M.bb(50), M.bb(52)),
          'fermata': (M.bb(51), M.bb(53)), 'pocof': (M.bb(52, 2), M.bb(54, 2)), 'coda': (M.bb(60, 2), M.bb(64)),
          'semiquaver': (M.bb(2, 2), M.bb(4)), 'dyn': (0, M.bb(5)), 'hairpin': (M.bb(46), M.bb(47)), 'clefchange': (M.bb(12, 2), M.bb(14, 2))}
WHERE = {'upbeat': 'Before bar 1', 'staccato': 'The chords in bars 1-2', 'slur': 'Bars 2-4', 'phrase': 'Bars 1-4, then 5-8',
         'repeat': 'Bar 8', 'legato': 'Bar 8 (left hand) and bar 60', 'sharp': 'F♯ in bar 8', 'rondo': 'The theme returns in bar 20',
         'sf': 'Bar 35', 'sfp': 'Bar 44', 'cresc': 'Bar 51', 'fermata': 'Bar 52', 'pocof': 'Bar 52', 'coda': 'From bar 60',
         'semiquaver': 'The runs in bars 2-4', 'dyn': 'mf before bar 1, p in bar 2, f in bar 4', 'hairpin': 'Bar 46', 'clefchange': 'Bars 12-14, left hand'}
def card(k):
    if k in M.NEW_TERMS:
        n = M.NEW_TERMS[k]; c = {'name': n['name'], 'kid': n['kid'], 'what': n['what'], 'src': C.cite(n['src'], SRCUSED), 'where': n['where']}
        if n['piece']: c['bars'] = list(n['piece'])
        return c
    t = dict(T[k])
    if k == 'staccato': t.update(name='Staccato')
    if k == 'slur': t.update(name='Slur')
    if k == 'dyn': t.update(name='Dynamics: p · mf · f', what=t['what'].replace(' · pp pianissimo: very soft.', '.'))   # no pp in this piece
    c = {'name': t['name'], 'kid': KID.get(k, t['what']), 'what': t['what'], 'src': C.cite(t['src'], SRCUSED), 'other': t.get('other', ''),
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
    s = re.sub(r'\[\[(\d+)\|([^\]]+)\]\]', lambda m: f'<button type="button" class="barl" data-b="{m[1]}">{m[2]}</button>', s)   # a bar named in the text is a link (MODEL.md 13)
    s = re.sub(r'\*\*(\[[^\]]+\])\*\*', r'<b class="nm">\1</b>', s)                            # **[key|words]**: a thing is named
    s = re.sub(r'\[([a-z0-9]+)\|([^\]]+)\]', tm, s)
    s = C.cite(s, SRCUSED)
    return plain_src(s)

def plain_src(s):
    """The 1878 edition is named once, under Sources and with the score, not after every sentence (23 Dec 2026; as the answers, her 20:32)."""
    s = s.replace('our reading of the 1878 edition', 'our reading')
    s = re.sub(r' \((?:the 1878 edition)\)', '', s)
    return re.sub(r'(?:, |; )the 1878 edition\)', ')', s)
# ---------- score excerpts: rows of whole bars cut from the 1878 scan ----------
SC = [Image.open(os.path.join(HERE, 'score-pages', f'{p}.png')).convert('L') for p in MOZART['pages']]
def bar_segments(b):
    out = []; syss = [(i, s) for i, s in enumerate(MOZART['systems']) if b in s['bars']]
    for k, (i, s) in enumerate(syss):
        j = s['bars'].index(b); x0, x1 = s['xs'][j], s['xs'][j + 1]
        if b == 0: bs, be = 0, 1
        else:
            bs = M.bb(b); be = bs + 2
            if len(syss) == 2: bs, be = (bs, bs + 1) if k == 0 else (bs + 1, bs + 2)
        out.append((i, x0, x1, bs, be, b))
    return out
SEGS = [seg for b in range(0, 74) for seg in bar_segments(b)]
# A clef change printed at the very end of the bar before belongs to the next bar's notes: a strip that starts at that
# bar line starts at the clef (reviewer 16 Dec: phrase 10 began bar 36 with no bass clef). Scan x of the clef's left edge,
# measured on mozart-1.png (bar 35 ends at 714; the bass clef stands at 690-710, nothing else in that space).
LEADIN = {36: 686}
BEATX = json.load(open(os.path.join(HERE, 'rondo', 'beatx.json')))   # x of beat 2 in each bar of the scan (tools/beatx.py)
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
    top = valley(sy['page'], prev['y1'], sy['y0']) if prev else sy['y0'] - (46 if sy['page'] == 0 else 36)   # p. 180: keep 'Allegretto.', not 'RONDO.'; p. 181: not the page number (rows 62-77)
    bot = valley(sy['page'], sy['y1'], nxt['y0']) if nxt else sy['y1'] + (27 if sy['page'] == 0 else 20)   # above the plate line 'W. A. M. 545.' (rows 1432 / 1416)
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
    # A chunk starts and ends where its notes do (Director's note 16 Dec 15:03; her 13:53 "엇 다음것에 붙어있네"): a bar
    # cut at beat 2 is cut on the scan between the last note of beat 1 and the first of beat 2 (rondo/beatx.json,
    # tools/beatx.py), so nothing of the bar before or after shows.
    def cutx(b):
        # the emptiest scan column between beat 1's last notes and beat 2's first (staff lines only), so a clef change,
        # an accidental or a repeat sign stays with the beat it belongs to; a tie: the one nearest the middle
        v = BEATX[str(b)]
        if len(v) > 4: return v[4]   # a cut set by eye (tools/beatx.py OVERRIDE)
        sy = MOZART['systems'][v[0]]; px = SC[sy['page']].load(); lo, hi = v[2] + 7, v[1] - 7
        if hi <= lo: return int(round((v[1] + v[2]) / 2))
        ink = lambda x: sum(1 for y in range(sy['y0'] - 30, sy['y1'] + 30) if px[x, y] < 140)
        mid = (v[1] + v[2]) / 2
        return min(range(lo, hi + 1), key=lambda x: (ink(x), abs(x - mid)))
    segs2 = []
    for g in segs:
        si, x0, x1, bs, be, b = g
        if s > bs:
            assert s == M.bb(b, 2) and b in range(1, 74) and BEATX[str(b)][1], ('start inside bar', pid, b, s)
            x0, bs = cutx(b), s
        if e < be and e < M.END:   # the end of the piece keeps its last bar whole (the final rest)
            assert e == M.bb(b, 2) and BEATX[str(b)][1], ('end inside bar', pid, b, e)
            x1, be = cutx(b), e
        segs2.append((si, x0, x1, bs, be, b))
    segs = segs2
    for n, g in enumerate(segs):
        sy = MOZART['systems'][g[0]]; im = SC[sy['page']]
        first = g[1] == sy['xs'][0]
        nxt = segs[n + 1] if n + 1 < len(segs) else None
        cont = nxt is not None and nxt[0] == g[0] and nxt[1] == g[2]
        if first:   # start at the brace: the first column left of the first bar line that holds ink
            cols = im.crop((20, sy['y0'], g[1], sy['y1'])); cw, ch = cols.size; cp = cols.load()
            inkx = [x for x in range(cw) if sum(1 for y in range(ch) if cp[x, y] < 140) >= 3]
            X0 = 20 + inkx[0] - 4 if inkx else 40
        elif n == 0 and g[5] in LEADIN and g[3] == M.bb(g[5]): X0 = LEADIN[g[5]]   # bring the clef change printed at the end of the bar before
        else: X0 = g[1] - 1
        X1 = g[2] - 1 if cont else (g[2] if g[2] not in sy['xs'] else min(im.width, g[2] + 5))   # a cut inside a bar ends exactly there
        Y0, Y1 = YB[g[0]]
        crop = im.crop((X0, Y0, X1, Y1)); fn = f'{pid}-{n + 1}.webp'
        crop.save(f'{MD}/{fn}', 'WEBP', quality=82)
        # the beat box (her 19 Dec 14:52): where each beat of this tile stands, cut at the scan's own gap before beat 2 (cutx)
        xa, xb = g[1] - X0 + (CLEFW[g[0]] if first else 0), g[2] - X0; pts = [xa, xb]
        if g[4] - g[3] == 2: pts = [xa, (cutx(g[5]) - X0) if BEATX[str(g[5])][1] else (xa + xb) / 2, xb]
        assert pts == sorted(pts), (pid, g, pts)
        bt = [[g[3] + k, g[3] + k + 1] + [round(100 * pts[k] / crop.width, 2), round(100 * (pts[k + 1] - pts[k]) / crop.width, 2)] * 2 for k in range(len(pts) - 1)]
        out.append({'src': f'media/{SLUG}/model/{fn}', 'w': crop.width, 'h': crop.height, 'sys': g[0], 'bar': g[5], 'bt': bt,
                    'bars': [[g[3], g[4], round(g[1] - X0 + (CLEFW[g[0]] if first else 0)), round(g[2] - X0), g[5]]]})
    return out

# The pause sign (bar 52, beat 1: the rest under the fermata) is held: its beat lasts 1 + 2 beats (her 15 Dec: 'we wait').
HOLDS = [(M.bb(52), 2)]
def held(s, e): return sum(x for h, x in HOLDS if s <= h < e)

# ---------- page ----------
CSS = CSS0 + r'''
.sm{font-size:14.5px;color:var(--soft)}
.modes{display:inline-flex;border:1.5px solid var(--navy);border-radius:999px;overflow:hidden;margin:2px 0 14px}
.modes a,.modes span{font:700 14.5px Inter,system-ui,sans-serif;padding:8px 16px;min-height:40px;display:inline-flex;align-items:center;color:var(--navy);text-decoration:none}
.modes .on{background:var(--navy);color:#fff}
.topr{font-size:14.5px;margin:2px 0 4px}.topr a{color:var(--coral);font-weight:700}
.know{margin:0 0 6px}.know h3{font-size:17px;margin:18px 0 4px}
details.more{margin:4px 0 0}details.more>summary{font-size:14px;color:var(--soft);cursor:pointer;min-height:32px;padding:4px 0}
details.more>div{font-size:15px;font-weight:400;line-height:1.55;color:var(--soft);padding:2px 0 6px}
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
.exs .ex{cursor:pointer}
.sh .kid{font-size:18px;font-weight:600}.sh .snd{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}
'''
CSS = CSS.replace('{SCALE_WIDE}', str(SCALE_WIDE)).replace('{SCALE_PHONE}', str(SCALE_PHONE)) + TM.CSS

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
    secs = (p['e'] - p['s'] + held(p['s'], p['e'])) * 60 / M.TEMPO
    return (f'<article class="pc" id="{p["id"]}" data-s="{p["s"]}" data-e="{p["e"]}"><div class="hd band"><span class="no">{n} · {E(p["sec"])}</span><h3>{E(p["title"])}</h3><span class="br">{E(p["bars"])}</span></div>'
            f'<div class="exs" style="--sw:{sw:.3f}">{exs}</div>'
            f'<div class="ctl"><button type="button" class="play" aria-pressed="false" data-l="▶ Listen ({round(secs)} s)">▶ Listen ({round(secs)} s)</button><button type="button" class="slow" data-my="" aria-pressed="false">Slow</button></div>'
            f'<div class="rollw"><svg class="roll" style="--b:{p["e"] - p["s"]}" viewBox="0 0 640 150" role="img" aria-label="The notes of {E(p["bars"])} as bars: high notes higher, long notes longer. Coral: right hand. Navy: left hand."></svg></div>'
            f'<ul class="words">{words}</ul>'
            f'<details class="more"><summary>More detail</summary><div>{mark(p["more"])}</div></details>'
            f'<p class="topr"><a href="{SLUG}-practice.html#{p["id"]}">Practise this piece →</a></p></article>')

BARL = open(os.path.join(HERE, 'onepage', 'barlink.css')).read()     # bar links and named terms: the analysis page only

def build():
    pieces = ''.join(piece_html(i + 1, p) for i, p in enumerate(M.PIECES))
    count = ''.join('<p>' + mark(x) + '</p>' for x in M.COUNT_HOW)
    know = ''.join(f'<div class="know"><h3>{E(h)}</h3>{"".join("<p>" + mark(x) + "</p>" for x in lines)}<details class="more"><summary>More detail</summary><div>{mark(more)}</div></details></div>' for h, lines, more in M.KNOW)
    # map rows on the time you HEAR: the first A twice (the repeat), then the rest (score beat b >= 16 sits at b + 16)
    RL = M.REPEAT[1] - M.REPEAT[0]; W = M.END + RL
    def P(b): return b + RL if b >= M.REPEAT[1] else b
    sec_items = []
    for lab, s, e, k, nm in M.SECTIONS:
        c = {'B': 'B', 'C': 'C', 'Coda': 'C'}.get(lab, '')
        if s == 0: sec_items += [(0, RL, lab, c, nm), (RL, 2 * RL, lab, c, 'The theme again')]
        else: sec_items.append((P(s), P(e) if e < M.END else W, lab, c, nm))
    pc_items = []
    for i, p in enumerate(M.PIECES):
        b = 1 if p['s'] == 0 else int((p['s'] - 1) // 2) + 1; it = (i, p['title'], b, p['id'])
        if p['e'] <= M.REPEAT[1]: pc_items += [(p['s'], p['e']) + it, (p['s'] + RL, p['e'] + RL) + it]
        else: pc_items.append((P(p['s']), P(p['e']) if p['e'] < M.END else W) + it)
    pc_items.sort()
    # the order you hear = the signs: one repeat sign, after beat 1 of bar 8 (score beat 15 is the last one before it)
    heard = unfold(list(range(M.END)), rep_end={M.REPEAT[1] - 1}); assert [P(b) for b in range(M.REPEAT[1], M.END)] == list(range(2 * RL, W)) and heard == list(range(*M.REPEAT)) * 2 + list(range(M.REPEAT[1], M.END)) and len(heard) == W
    kspans = [(0, 2 * RL, 'C')] + [(P(s), P(e) if e < M.END else W, k) for s, e, k in M.KEYSPANS if s >= M.REPEAT[1]]
    moms = [(RL, 'the repeat', M.MOMENTS[0][2])] + [(P(b), l, w) for b, l, w in M.MOMENTS[1:]]; assert M.MOMENTS[0][1] == 'Repeat'
    blocks, mini = TM.blocks(sec_items, pc_items, [(s, e) + M.KEYS[k] for s, e, k in kspans], moms)
    clips = json.load(open(f'{MD}/clips.json'))
    csec = sum(c['s'] for c in clips)
    parts = ''.join(f'<li><button type="button" data-i="{i}">{i + 1}. {E({"The plan": "The form"}.get(c["t"], c["t"]))} · {c["s"] // 60}:{c["s"] % 60:02d}</button></li>' for i, c in enumerate(clips))
    inline = set(USED); miss = {k for p in M.PIECES for k in p['terms']} - inline; assert not miss, f'a word without a place in the text: {miss}'
    for k in ['sonata', 'movement', 'rondo', 'coda', 'classical', 'allegretto', 'key', 'major', 'minor', 'alberti', 'cadence', 'scale', 'chromatic', 'arpeggio']:
        if k not in USED: USED.append(k)
    cards = {k: card(k) for k in USED}
    allchips = ''.join(f'<button type="button" class="tm" data-t="{k}">{E(cards[k]["name"])}</button>' for k in sorted(USED, key=lambda k: cards[k]['name'].lower()))
    wt = lambda x: f'{round(x) // 60}:{round(x) % 60:02d}'
    whole_s = (M.END + (M.REPEAT[1] - M.REPEAT[0]) + held(0, M.END)) * 60 / M.TEMPO; wt = wt(whole_s)
    data = {'notes': NOTES, 'tempo': M.TEMPO, 'slow': M.SLOW, 'tmin': 30, 'tmax': round(M.TEMPO * 1.2), 'end': M.END, 'repeat': list(M.REPEAT),
            'pieces': [{'id': p['id'], 't': p['title'], 's': p['s'], 'e': p['e'], 'rows': p['rows'], 'sec': p['sec']} for p in M.PIECES],
            'pend': W, 'holds': [list(h) for h in HOLDS]}
    J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    js = TM.JS + open(os.path.join(HERE, 'model.js')).read() + open(os.path.join(HERE, 'onepage', 'barlink.js')).read()
    title = 'Mozart: Sonata in C K. 545 - 3rd movement: Rondo — analysis, piece by piece, with score and sound'
    desc = 'Mozart’s Rondo, the 3rd movement of the Sonata in C, K. 545, piece by piece: each part on the 1878 score, played and lit as you listen, explained in plain words, with the whole piece on one map.'
    qh = ''
    for area, items in QA:
        qh += f'<h3 class="qa">{E(area)}</h3>'
        for lv, q, a, src in items:
            C.cite(src, SRCUSED)   # listed once under Sources at the foot of the page, not after each answer (her 20:32)
            qh += f'<details><summary><span class="qq">{E(q)}</span></summary><p class="an">{E(a)}</p></details>'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><!-- HELD: not linked, not in the sitemap. --><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} | Piano Butler</title>
<meta name="description" content="{E(desc)}"><link rel="canonical" href="https://thepianobutler.com/analysis/{SLUG}.html">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="article"><meta property="og:site_name" content="Piano Butler">
<style>{TM.nocom(CSS + BARL + LSN + QA_CSS)}</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){{try{{gtag('event',n,p||{{}})}}catch(e){{}}}}</script>
</head><body data-piece="{SLUG}">
<header><a class="logo" href="/"><svg viewBox="0 0 40 24" width="34" height="20" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>Piano Butler</a><nav><a href="/">Find pieces</a><a href="/learn/index.html">Learn</a><a href="/practise.html">Practise</a><a href="/printables.html">Print</a></nav></header>
<main>
<div class="modes" role="navigation" aria-label="Mode"><span class="on" aria-current="page">Analysis</span><a href="{SLUG}-practice.html">Practice</a></div>
<div class="kick">Piece analysis · <button type="button" class="tm" data-t="classical">Classical</button></div>
<h1>Sonata in C, K. 545 - 3rd movement: Rondo</h1><p class="by">Wolfgang Amadeus Mozart (1756-1791)</p>
<div class="ctl lsn mus"><span class="tg">Music only</span><button type="button" class="play" id="wplay" aria-pressed="false" data-l="▶ Play the whole Rondo ({wt})">▶ Play the whole Rondo ({wt})</button></div>

<h2 class="band" id="listen">Listen first</h2>
<section class="box listen" aria-label="Listen first">
<span class="tg">Talk, with music</span>
<button type="button" class="big" id="go" aria-pressed="false">▶ Listen first ({csec // 60}:{csec % 60:02d})</button>
<p class="sm">The Butler and Clara play the theme and talk you through it, in three short parts.</p>
<ol class="parts" id="parts">{parts}</ol>
<div class="cap" id="cap" aria-live="polite"><div class="who" id="who"></div><div class="txt" id="txt"></div><div class="prog"><i></i></div></div>
</section>

<h2 class="band" id="know">Know your piece</h2>
{know}

<h2 class="band" id="pieces">Piece by piece</h2>
<p>Fourteen sections, in order. Press ▶ to hear one: its bars light up on the score, and the picture below moves with the sound. The orange box on the score stands on the beat you hear: count with it. Tap a bar on the score to play from there. Tap a word with dots under it to see what it means.</p>
<p class="lg">In the picture:<i style="background:#e4572e"></i>right hand<i style="background:#26296b"></i>left hand. Higher notes sit higher. Longer notes are longer bars.</p>
<div class="count"><b>How to count</b>{count}</div>
{TM.TEMPO}
{pieces}

<h2 class="band" id="whole">What the whole shows</h2>
<div class="bar">The theme keeps returning in C major, the home key. Each time, the music has just been in another key: G major, then A minor. Those episodes make each return sound settled.</div>
<div class="ctl"><button type="button" class="play" id="wplay2" aria-pressed="false" data-l="▶ Play the whole piece ({wt})">▶ Play the whole piece ({wt})</button></div>{TM.FW()}
<p class="topr"><a href="{SLUG}-practice.html">Now practise it, phrase by phrase →</a></p>

<h2 class="band" id="top">The whole piece</h2>
<section class="box" id="map" aria-label="Map of the whole piece, in the order you hear it"><div class="mwrap">{blocks}</div>
{TM.FW("p1")}</section>
<p>This is the whole piece, in the order you hear it. The theme comes first, twice. The colours in the thin row are keys; the small yellow parts are D minor. The little numbers are bars. Tap a letter or a number: that part plays here, with its score in a small window. While the whole piece plays, a tap jumps there.</p>

<section class="words" id="terms"><h2 class="band">Every word on this page</h2><p>Tap a word to see what it means.</p><div class="chips">{allchips}</div></section>

<h2 class="band" id="ask">Do you know this piece?</h2>
<p>Questions for you. Try to answer out loud first, then open one to check.</p>
<div class="qs">{qh}</div>

<details class="more pnl"><summary>The whole score, and how the sound was made</summary><div>
<p>The score is the public-domain 1878 edition: Mozarts Werke, Serie 20 (Breitkopf &amp; Härtel), pp. 180-181, from the scan at IMSLP (#56442, PDF scanned by PL-LZu; Public Domain).</p>
<p><a href="media/{SLUG}/score-{SLUG}.pdf">Download the score (PDF)</a> · <a href="media/{SLUG}/score-{SLUG}-notes.pdf">With our bar numbers (PDF)</a></p>
<p>The sound: we typed every note of that edition ourselves, bar by bar, and checked it against the scan. The page plays those notes with our piano samples. Tempo: {M.TEMPO} beats a minute (the score asks only for Allegretto). The Butler and Clara are computer voices.</p>
</div></details>
<details class="srcd" id="sources"><summary>Sources</summary><ol class="srcs">{''.join(f'<li>{x}</li>' for x in dict.fromkeys(C.SRC[c][1] for c in SRCUSED if C.SRC[c][1]))}</ol><p>Bar numbers, notes and signs are read from the 1878 edition. Every fact on this page comes from these; what could not be confirmed is left out.</p></details>
</main>
{TM.NOWBAR(mini)}
<div class="sh" id="sh" role="dialog" aria-modal="true" aria-labelledby="shh"><div class="pn"><button type="button" class="x" id="shx" aria-label="Close">×</button><div id="shc"></div></div></div>
<script type="application/json" id="data">{J(data)}</script>
<script type="application/json" id="cards">{J(cards)}</script>
<script type="application/json" id="clips">{J(clips)}</script>
<script>{TM.nocom(js)}</script>
</body></html>'''

# the two kinds of listening, told apart (her 21 Dec 19:04): the music alone is a filled navy button, the talk an outlined one; no red at the top
LSN = """
.tg{display:block;font:700 11.5px/1 Inter,system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#6d6f9c}
.mus{flex-direction:column;align-items:flex-start;gap:7px;margin:14px 0 4px}
.mus .play{background:var(--navy)}
.mus .play[aria-pressed=true]{background:#fff;color:var(--navy);box-shadow:inset 0 0 0 1.5px var(--navy)}
.listen .tg{margin:0 0 9px}
.listen .big{background:#fff;color:var(--navy);box-shadow:inset 0 0 0 1.5px var(--navy)}
.listen .big[aria-pressed=true]{background:var(--navy);color:#fff}
.listen .parts button[aria-current=true]{color:var(--navy)}
"""

# "Do you know this piece?" (her 21 Dec 19:14, 19:18): the eight areas of general knowledge, a question to you,
# a model answer a child can say in one or two sentences, and the Level from which it is asked.
QA = [
 ('Signs and words', [
  ('½', 'What does Allegretto ask you to do?', 'Play fairly fast: a little slower than Allegro.', 'WH; M6'),
  ('½', 'In bar 52 there is a pause sign over a rest. What do you do there?', 'Wait in silence a little longer, then go on.', 'SG; M9'),
 ]),
 ('Keys', [
  ('½', 'What key are you playing in?', 'C major. The key signature has no sharps or flats, and the piece ends on C.', 'M6; M9'),
  ('2', 'Where does the music go to a new key?', 'At bar 8 it goes to G major: look for F♯. At bar 28 it goes to A minor: look for G♯ soon after.', 'M6; M9'),
 ]),
 ('The form', [
  ('5', 'Can you say the form with letters?', 'A B A C A, then a coda. A is the theme.', 'M6; FT'),
  ('5', 'What are B and C called?', 'Episodes: the sections between the returns of the theme. B is in G major, C in A minor.', 'FT; M6'),
  ('5', 'Where does the coda start?', 'In bar 60. The coda ends the whole piece.', 'M10; FO'),
 ]),
 ('When it was written', [
  ('5', 'Which period does this music come from?', 'The Classical period, about 1750 to 1820.', 'PE'),
  ('5', 'When and where did Mozart write it?', 'In Vienna, in June 1788.', 'KV'),
 ]),
 ('How it sounds Classical', [
  ('5', 'What makes it sound Classical?', 'A clear melody with a light accompaniment, in balanced four-bar phrases.', 'PE; M8'),
  ('5', 'Can you find an Alberti bass?', 'In the left hand from bar 8: C G E G. A broken chord: low, high, middle, high.', 'M9; FT'),
 ]),
 ('The composer', [
  ('7', 'Who was Mozart?', 'Wolfgang Amadeus Mozart, born in Salzburg in 1756, died in Vienna in 1791. A composer, and a pianist, violinist, organist and conductor too.', 'MB'),
  ('7', 'What else did he write that summer?', 'Three symphonies. One of them is nicknamed the Jupiter Symphony.', 'KVS'),
  ('7', 'Which composer did Mozart learn from?', 'Joseph Haydn. Mozart dedicated six string quartets to him.', 'KVQ'),
 ]),
 ('This movement in the sonata', [
  ('7', 'Where does this Rondo come in the sonata?', 'Last of three. First a fast Allegro in C major, then an Andante, at a walking pace, in G major and 3/4.', 'KV; M10; WH'),
 ]),
]

QA_CSS = """
.tm{text-decoration:none;background:#ebebf4;color:var(--navy);font-weight:600;border-radius:6px;padding:0 5px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.tm:hover{background:#dcdcec}
details.more.pnl{margin:18px 0;background:#ebebf4;border-radius:10px;padding:2px 16px}
.words .chips{gap:8px;margin:10px 0 4px}.words .tm{font-size:16px;line-height:1.2;padding:8px 14px;background:#fff;border:1.5px solid var(--navy);border-radius:999px;cursor:pointer}
.srcd{margin:36px 0 10px;font-size:12px;color:var(--soft)}.srcd>summary{font-size:12px;color:var(--soft);cursor:pointer;min-height:28px;padding:4px 0}
.srcd .srcs,.srcd .srcs li,.srcd p{font-size:12px;line-height:1.45;color:var(--soft)}.srcd .srcs{padding-left:18px;margin:4px 0}
details.more.pnl>summary{font-size:16px;color:var(--navy);min-height:44px;padding:10px 0}
details.more.pnl>div{color:var(--navy)}
.qa{font:700 13px/1.2 Inter,system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#6d6f9c;margin:22px 0 4px}
.qs summary{display:flex;justify-content:space-between;align-items:baseline;gap:12px}
.qs .qq{flex:1;text-align:left}
.qs .an{margin:0 0 12px;font-size:16px}
"""

if __name__ == '__main__':
    import site_header; h = site_header.finish(build())
    open(f'{SITE}/analysis/{SLUG}.html', 'w').write(h)
    print('wrote', len(h), 'bytes;', len(USED), 'cards')
