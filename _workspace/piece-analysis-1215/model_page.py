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
from terms import T
from scores import MOZART
E = html.escape
SLUG = M.SLUG; MD = f'{SITE}/analysis/media/{SLUG}/model'; os.makedirs(MD, exist_ok=True)
CSS0 = re.search(r"CSS = r'''(.*?)'''", open(os.path.join(HERE, 'make_pages.py')).read(), re.S).group(1)
NOTES = json.load(open(os.path.join(HERE, 'rondo', 'notes.json')))

# ---------- the cards: plain line first ----------
KID = {  # plain words for the cards from terms.py (her 23:31: a 7-year-old must follow); the fuller line stays under it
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
}
PIECEX = {'upbeat': (0, 1), 'staccato': (1, 5), 'slur': (M.bb(2, 2), M.bb(4)), 'phrase': (0, M.bb(4, 2)),
          'repeat': (M.bb(6), M.bb(8, 2)), 'legato': (M.bb(8, 2), M.bb(10, 2)), 'sharp': (M.bb(8, 2), M.bb(9, 2)),
          'rondo': (M.bb(20, 2), M.bb(22, 2)), 'sf': (M.bb(34), M.bb(36)), 'sfp': (M.bb(44), M.bb(45)), 'cresc': (M.bb(50), M.bb(52)),
          'fermata': (M.bb(51), M.bb(53)), 'pocof': (M.bb(52, 2), M.bb(54, 2)), 'coda': (M.bb(60, 2), M.bb(64)),
          'semiquaver': (M.bb(2, 2), M.bb(4)), 'dyn': (0, M.bb(4, 2)), 'hairpin': (M.bb(46), M.bb(47)), 'clefchange': (M.bb(12, 2), M.bb(14, 2))}
WHERE = {'upbeat': 'Before bar 1', 'staccato': 'The chords in bars 1-2', 'slur': 'Bars 2-4', 'phrase': 'Bars 1-4, then 5-8',
         'repeat': 'Bar 8', 'legato': 'Bar 8 (left hand) and bar 60', 'sharp': 'F♯ in bar 8', 'rondo': 'The tune comes back in bar 20',
         'sf': 'Bar 35', 'sfp': 'Bar 44', 'cresc': 'Bar 51', 'fermata': 'Bar 52', 'pocof': 'Bar 52', 'coda': 'From bar 60',
         'semiquaver': 'The runs in bars 2-4', 'dyn': 'mf before bar 1, p in bar 2, f in bar 4', 'hairpin': 'Bar 46', 'clefchange': 'Bars 12-14, left hand'}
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
    s = re.sub(r'#(M[0-9]+b?|P[0-9]+)', r'source list \1', s)
    return s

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
MAXW = 560
def rows_for(pid, s, e):
    segs = [g for g in SEGS if g[4] > s and g[3] < e]
    rows = []
    for g in segs:
        if rows and rows[-1][-1][0] == g[0] and g[2] - rows[-1][0][1] <= MAXW: rows[-1].append(g)
        else: rows.append([g])
    out = []
    for n, r in enumerate(rows):
        sy = MOZART['systems'][r[0][0]]; im = SC[sy['page']]
        first = r[0][1] == sy['xs'][0]
        X0 = 40 if first else r[0][1] - 4; X1 = min(im.width, r[-1][2] + 5)
        Y0 = max(0, sy['y0'] - 52); Y1 = min(im.height, sy['y1'] + 44)
        crop = im.crop((X0, Y0, X1, Y1)); fn = f'{pid}-{n + 1}.webp'
        crop.save(f'{MD}/{fn}', 'WEBP', quality=82)
        out.append({'src': f'media/{SLUG}/model/{fn}', 'w': crop.width, 'h': crop.height,
                    'bars': [[g[3], g[4], round(g[1] - X0), round(g[2] - X0), g[5]] for g in r]})
    return out

# ---------- page ----------
CSS = CSS0 + r'''
.sm{font-size:14.5px;color:var(--soft)}
.know{margin:0 0 6px}.know h3{font-size:17px;margin:18px 0 4px}
details.more{margin:4px 0 0}details.more>summary{font-size:14px;color:var(--soft);cursor:pointer;min-height:32px;padding:4px 0}
details.more>div{font-size:15px;color:var(--soft);padding:2px 0 6px}
.pc{border-top:1px solid var(--line);padding:22px 0 8px;margin:0}
.pc .hd{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}.pc .no{font-weight:800;color:var(--coral);font-size:14px}
.pc h3{font-family:PF;font-size:21px;margin:0}.pc .br{font-size:14px;color:var(--soft)}
.exs{display:flex;flex-wrap:wrap;gap:6px 10px;margin:10px 0 8px}
.ex{position:relative;max-width:100%;background:#fff;border:1px solid var(--line);border-radius:8px;overflow:hidden}
.ex img{display:block;width:100%;height:auto}
.ex .lt{position:absolute;top:0;bottom:0;background:rgba(228,87,46,.16);border-left:2px solid rgba(228,87,46,.55);display:none}
.ex .ph{position:absolute;top:4%;bottom:4%;width:3px;background:var(--coral);border-radius:2px;display:none}
.ctl{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:6px 0}
.play{font:700 16px Inter,system-ui,sans-serif;border:0;border-radius:12px;background:var(--coral);color:#fff;min-height:46px;padding:0 18px;cursor:pointer}
.play[aria-pressed=true]{background:var(--navy)}
.slow{font:600 14.5px Inter,system-ui,sans-serif;border:1.5px solid var(--navy);background:#fff;color:var(--navy);border-radius:999px;min-height:40px;padding:0 14px;cursor:pointer}
.slow[aria-pressed=true]{background:var(--navy);color:#fff}
.roll{display:block;width:100%;height:auto;margin:6px 0 2px;background:#fff;border:1px solid var(--line);border-radius:8px}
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
.mrow.ruler{height:18px}.mrow.ruler span{position:absolute;font-size:11px;color:var(--soft);transform:translateX(-50%)}
.maph{position:relative}.maph .ph{position:absolute;top:0;bottom:0;width:3px;background:var(--coral);border-radius:2px;display:none;pointer-events:none}
.keyl{font-size:13.5px;color:var(--soft);display:flex;flex-wrap:wrap;gap:4px 12px;margin:4px 0 8px}.keyl i{display:inline-block;width:18px;height:12px;border-radius:3px;margin-right:5px;vertical-align:middle;border:1px solid var(--line)}
.maph{margin:0 -4px}@media(max-width:520px){.map{padding:12px 8px}.mrow{gap:1px}.mrow.sec button{font-size:14px;padding:0;text-overflow:clip}.mrow.pcs button{font-size:10.5px;letter-spacing:-.3px;text-overflow:clip}.mrow.mom span{font-size:10.5px}}
.now{font-weight:700;min-height:1.6em;margin:6px 0}
.sh .kid{font-size:18px;font-weight:600}.sh .snd{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}
'''

def piece_html(n, p):
    rows = rows_for(p['id'], p['s'], p['e']); p['rows'] = rows
    exs = ''.join(f'<div class="ex" data-r="{i}" style="width:{r["w"]}px"><img src="{r["src"]}" width="{r["w"]}" height="{r["h"]}" alt="The score, {E(p["bars"])}, row {i + 1}" loading="lazy"><div class="lt"></div><div class="ph"></div></div>' for i, r in enumerate(rows))
    words = ''.join(f'<li>{mark(w)}</li>' for w in p['words'])
    chips = ''.join(f'<button type="button" class="chip" data-t="{k}">{E(card(k)["name"])}</button>' for k in p['terms'])
    for k in p['terms']:
        if k not in USED: USED.append(k)
    secs = (p['e'] - p['s']) * 60 / M.TEMPO
    return (f'<article class="pc" id="{p["id"]}" data-s="{p["s"]}" data-e="{p["e"]}"><div class="hd"><span class="no">{n} · {E(p["sec"])}</span><h3>{E(p["title"])}</h3><span class="br">{E(p["bars"])}</span></div>'
            f'<div class="exs">{exs}</div>'
            f'<div class="ctl"><button type="button" class="play" aria-pressed="false" data-l="▶ Listen ({round(secs)} s)">▶ Listen ({round(secs)} s)</button><button type="button" class="slow" aria-pressed="false">Slow</button></div>'
            f'<svg class="roll" viewBox="0 0 640 150" role="img" aria-label="The notes of {E(p["bars"])} as bars: high notes higher, long notes longer. Coral: right hand. Navy: left hand."></svg>'
            f'<ul class="words">{words}</ul>'
            f'<details class="more"><summary>More detail</summary><div>{mark(p["more"])}</div></details>'
            f'<div class="chips">{chips}</div></article>')

def build():
    pieces = ''.join(piece_html(i + 1, p) for i, p in enumerate(M.PIECES))
    know = ''.join(f'<div class="know"><h3>{E(h)}</h3>{"".join("<p>" + mark(x) + "</p>" for x in lines)}<details class="more"><summary>More detail</summary><div>{mark(more)}</div></details></div>' for h, lines, more in M.KNOW)
    # map rows on the time you HEAR: the first A twice (the repeat), then the rest (score beat b >= 16 sits at b + 16)
    RL = M.REPEAT[1] - M.REPEAT[0]; W = M.END + RL
    def P(b): return b + RL if b >= M.REPEAT[1] else b
    def pct(a, b): return f'flex:{b - a} 1 0'
    sec_items = []
    for lab, s, e, k, nm in M.SECTIONS:
        if s == 0: sec_items += [(lab, 0, RL, k, nm, 'p1'), (lab, RL, 2 * RL, k, nm + ' (the repeat)', 'p1')]
        else: sec_items.append((lab, P(s), P(e) if e < M.END else W, k, nm, next(p['id'] for p in M.PIECES if p['s'] >= s)))
    secs = ''.join(f'<button type="button" data-s="{s}" data-e="{e}" data-go="{go}" style="{pct(s, e)};background:{M.KEYS[k][1]}" title="{E(nm)}" aria-label="{E(lab)}: {E(nm)}">{E(lab)}</button>' for lab, s, e, k, nm, go in sec_items)
    pc_items = []
    for i, p in enumerate(M.PIECES):
        if p['e'] <= M.REPEAT[1]: pc_items += [(i, p['s'], p['e']), (i, p['s'] + RL, p['e'] + RL)]
        else: pc_items.append((i, P(p['s']), P(p['e']) if p['e'] < M.END else W))
    pc_items.sort(key=lambda x: x[1])
    pcs = ''.join(f'<button type="button" data-s="{s}" data-e="{e}" data-i="{i}" data-go="{M.PIECES[i]["id"]}" style="{pct(s, e)}" aria-label="Piece {i + 1}: {E(M.PIECES[i]["title"])}">{i + 1}</button>' for i, s, e in pc_items)
    kspans = [(0, 2 * RL, 'C')] + [(P(s), P(e) if e < M.END else W, k) for s, e, k in M.KEYSPANS if s >= M.REPEAT[1]]
    keys = ''.join(f'<div style="{pct(s, e)};background:{M.KEYS[k][1]}" title="{E(M.KEYS[k][0])}"></div>' for s, e, k in kspans)
    moms = ''.join(f'<span style="left:{(RL if b == M.REPEAT[1] else P(b)) / W * 100:.2f}%" title="{E(w)}">{E(l)}</span>' for b, l, w in M.MOMENTS)
    ruler = ''.join(f'<span style="left:{P(M.bb(b)) / W * 100:.2f}%">{b}</span>' for b in (1, 20, 40, 60, 73))
    keyl = ''.join(f'<span><i style="background:{c}"></i>{E(n)}</span>' for n, c in M.KEYS.values())
    clips = json.load(open(f'{MD}/clips.json'))
    csec = sum(c['s'] for c in clips)
    parts = ''.join(f'<li><button type="button" data-i="{i}">{i + 1}. {E(c["t"])} · {c["s"] // 60}:{c["s"] % 60:02d}</button></li>' for i, c in enumerate(clips))
    for k in ['sonata', 'movement', 'rondo', 'coda', 'classical', 'mozartlist', 'allegretto', 'key', 'major', 'minor', 'alberti', 'cadence', 'scale', 'chromatic', 'arpeggio']:
        if k not in USED: USED.append(k)
    cards = {k: card(k) for k in USED}
    allchips = ''.join(f'<button type="button" class="chip" data-t="{k}">{E(cards[k]["name"])}</button>' for k in sorted(USED, key=lambda k: cards[k]['name'].lower()))
    whole_s = (M.END + (M.REPEAT[1] - M.REPEAT[0])) * 60 / M.TEMPO
    data = {'notes': NOTES, 'tempo': M.TEMPO, 'slow': M.SLOW, 'end': M.END, 'repeat': list(M.REPEAT),
            'pieces': [{'id': p['id'], 't': p['title'], 's': p['s'], 'e': p['e'], 'rows': p['rows'], 'sec': p['sec']} for p in M.PIECES],
            'sections': [{'l': l, 's': s, 'e': e, 'n': nm} for l, s, e, k, nm, go in sec_items], 'pend': W}
    J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    js = open(os.path.join(HERE, 'model.js')).read()
    title = 'Mozart: Rondo from Sonata in C K. 545 — analysis, piece by piece, with score and sound'
    desc = 'Mozart’s Rondo from the Sonata in C, K. 545, piece by piece: each part on the 1878 score, played and lit as you listen, explained in plain words, then the whole piece on one map.'
    qs = [('What is a rondo? Show it in this piece.', ['One tune keeps coming home, with other music in between.', 'Here: A, B, A, C, A, then the coda. The tune is A.']),
          ('Where does the music visit other keys?', ['B visits G major (bars 8-20).', 'C visits A minor (bars 28-52), passing through D minor.']),
          ('Mozart called it a sonata “for beginners”. Is it easy?', ['Those are his own words, in his list of works (June 1788).', 'The notes lie well under the hands. The hard part is evenness: steady fast notes, light dots, a quiet left hand.'])]
    qh = ''.join(f'<details><summary>{E(q)}</summary><ul>{"".join("<li>" + E(x) + "</li>" for x in a)}</ul></details>' for q, a in qs)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><!-- HELD: THE MODEL piece analysis (16 Dec 2026, Director's note 16 Dec 00:37): not linked, not in the sitemap --><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} | Piano Butler</title>
<meta name="description" content="{E(desc)}"><link rel="canonical" href="https://thepianobutler.com/analysis/{SLUG}.html">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="article"><meta property="og:site_name" content="Piano Butler">
<style>{CSS}</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){{try{{gtag('event',n,p||{{}})}}catch(e){{}}}}</script>
</head><body data-piece="{SLUG}">
<header><a class="logo" href="/"><svg viewBox="0 0 40 24" width="34" height="20" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>Piano Butler</a><nav><a href="/">Find pieces</a><a href="/learn/index.html">Learn</a><a href="/practise.html">Practise</a><a href="/printables.html">Print</a></nav></header>
<main>
<div class="kick">Piece analysis · <button type="button" class="tm" data-t="classical">Classical</button></div>
<h1>Rondo from the Sonata in C, K. 545</h1><p class="by">Wolfgang Amadeus Mozart (1756-1791)</p>
<p class="lead">A tune that keeps running home. First we take it apart, piece by piece. Then we put it back together.</p>

<section class="box listen" aria-label="Listen first">
<button type="button" class="big" id="go" aria-pressed="false">▶ Listen first ({csec // 60}:{csec % 60:02d})</button>
<p class="sm">The Butler and Clara play the tune and talk you through it, in three short parts.</p>
<ol class="parts" id="parts">{parts}</ol>
<div class="cap" id="cap" aria-live="polite"><div class="who" id="who"></div><div class="txt" id="txt"></div><div class="prog"><i></i></div></div>
</section>

<h2 id="know">Know your piece</h2>
{know}

<h2 id="pieces">Piece by piece</h2>
<p>Fourteen small pieces, in order. Press ▶ to hear one: its bars light up on the score, and the picture below moves with the sound.</p>
<p class="lg">In the picture:<i style="background:#e4572e"></i>right hand<i style="background:#26296b"></i>left hand. Higher notes sit higher. Longer notes are longer bars.</p>
{pieces}

<h2 id="whole">The whole piece</h2>
<p>Now put the pieces back together. Press ▶ and watch the map: the part you hear lights up.</p>
<div class="ctl"><button type="button" class="play" id="wplay" aria-pressed="false" data-l="▶ Play the whole Rondo ({round(whole_s) // 60}:{round(whole_s) % 60:02d})">▶ Play the whole Rondo ({round(whole_s) // 60}:{round(whole_s) % 60:02d})</button></div>
<div class="box map" id="map"><div class="maph">
<div class="mrow sec">{secs}</div>
<div class="mrow pcs">{pcs}</div>
<div class="mrow keys">{keys}</div>
<div class="mrow mom">{moms}</div>
<div class="mrow ruler">{ruler}</div>
<div class="ph"></div>
</div></div>
<p class="keyl"><span>Colours are keys:</span>{keyl}</p>
<p class="sm">The map runs in the order you hear it: A is played twice (the repeat). Numbers under it are bar numbers. Tap a part or a number to go to its piece.</p>
<p class="now" id="now" aria-live="polite"></p>
<div class="bar"><span class="lb">What the whole shows</span>The tune keeps coming home to C major. Each time, it has just been away: to G major, then to A minor. Those visits are what make coming home feel like home.</div>

<h2 id="terms">Every word on this page</h2>
<p class="sm">Tap a word for its card: what it means, where it is in the piece, and its sound.</p>
<div class="chips">{allchips}</div>

<h2>Check yourself</h2>
<div class="qs">{qh}</div>

<details class="more"><summary>The whole score, and how the sound was made</summary><div>
<p>The score is the public-domain 1878 edition: Mozarts Werke, Serie 20 (Breitkopf &amp; Härtel), pp. 180-181, from the scan at IMSLP (#56442, PDF scanned by PL-LZu; Public Domain).</p>
<p><a href="media/{SLUG}/score-{SLUG}.pdf">Download the score (PDF)</a> · <a href="media/{SLUG}/score-{SLUG}-notes.pdf">With our bar numbers (PDF)</a></p>
<p>The sound: we typed every note of that edition ourselves, bar by bar, and checked it against the scan. The page plays those notes with our piano samples. Tempo: {M.TEMPO} beats a minute (the score asks only for Allegretto). The Butler and Clara are computer voices.</p>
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
