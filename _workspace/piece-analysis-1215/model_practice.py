#!/usr/bin/env python3
"""PRACTICE MODE of the model piece analysis (16 Dec 2026; her 11:3x "그런 기능이 붙으면 ... 음이름도 보여주는 기능 등 다각도로",
her picks: note names + keyboard, one hand at a time + speed steps, joins, practice log + the route; names C D E;
"분석모드 연습모드 이렇게 가져갈 수 있겠다"). The 'Practice Puzzle' idea of Aug 2026 (_workspace/lesson-tools/puzzle.html:
pieces, seams, not yet / got it / comfortable, the trail) built on the analysis data: the chunks are PHRASES
(model_mozart.PHRASES, Director's note 16 Dec 15:03), the joins are cut at their edges, every bar and note comes from the same files (scores.py, rondo/notes.json).
Writes analysis/<slug>-practice.html, HELD (noindex, nofollow; no sitemap line; linked only from the held analysis page).
Usage: model_practice.py <site dir>   (run model_page.py first: it writes the piece tiles this page shares)"""
import sys, os, json, html, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import model_page as MP          # reads sys.argv[1] as the site dir
import model_mozart as M
E = html.escape
SITE = MP.SITE; SLUG = M.SLUG
SPELL = json.load(open(os.path.join(HERE, 'rondo', 'flats.json')))   # [bar, pitch class, name] spelled with a flat in the 1878 edition

def bar_label(s, e):
    a, z = MP_bar(s), MP_bar(e - 0.001)
    if a == z: return 'the upbeat' if a == 0 else f'bar {a}'
    return f'the upbeat to bar {z}' if a == 0 else f'bars {a}-{z}'
def MP_bar(b): return 0 if b < 1 else int((b - 1) // 2) + 1

SECOF = {p['id']: p['sec'] for p in M.PIECES}
ITEMS = []   # the practice chunks are PHRASES (Director's note 16 Dec 15:03), not the analysis's pieces
for i, p in enumerate(M.PHRASES):
    ITEMS.append({'id': p['id'], 'kind': 'piece', 'n': i + 1, 'sec': SECOF[p['piece']], 'piece': p['piece'], 't': p['title'],
                  'bars': bar_label(p['s'], p['e']), 's': p['s'], 'e': p['e'], 'rows': MP.rows_for('ph-' + p['id'], p['s'], p['e'])})   # own tile files: an analysis piece may hold two phrases
JOINS = []
for i in range(len(M.PHRASES) - 1):
    a, b = M.PHRASES[i], M.PHRASES[i + 1]
    s, e = max(a['s'], a['e'] - 2), min(b['e'], b['s'] + 2)      # one bar's worth each side of the join
    jid = f'j{i + 1}'
    JOINS.append({'id': jid, 'kind': 'join', 'n': i + 1, 'from': a['id'], 'to': b['id'], 'piece': a['piece'], 't': f'From phrase {i + 1} into phrase {i + 2}',
                  'bars': bar_label(s, e), 's': s, 'e': e, 'rows': MP.rows_for('ph-' + jid, s, e),
                  'note': 'the second time through: go straight on' if a['e'] == M.REPEAT[1] else ''})

CSS = MP.CSS + r'''
.route{display:flex;align-items:center;overflow-x:auto;padding:6px 4px 8px;margin:8px -4px 6px;scrollbar-width:thin}
.route button{font:700 14px Inter,system-ui,sans-serif;cursor:pointer;color:var(--navy)}
.route .nd{width:42px;height:42px;border-radius:50%;border:2px solid #c9c8dc;background:#fff;flex:none}
.route .jn{width:24px;height:42px;border:0;background:none;padding:0;position:relative;flex:none}
.route .jn:before{content:'';position:absolute;left:2px;right:2px;top:19px;height:4px;border-radius:2px;background:#dcdbe8}
.route .l1{background:#fbe0d8!important;border-color:#e4572e!important}.route .jn.l1,.route .jn.l2,.route .jn.l3{background:none!important}
.route .jn.l1:before{background:#f2a58f}.route .jn.l2:before{background:#e4572e}.route .jn.l3:before{background:#26296b}
.route .nd.l2{background:#e4572e!important;border-color:#e4572e!important;color:#fff}.route .nd.l3{background:#26296b!important;border-color:#26296b!important;color:#fff}
.route .sel{outline:3px solid var(--coral);outline-offset:2px}.route .jn.sel{outline:none}.route .jn.sel:before{top:15px;height:12px;outline:3px solid var(--coral);outline-offset:1px}
.rkey{font-size:13px;color:var(--soft);display:flex;flex-wrap:wrap;gap:4px 14px;margin:0 0 12px}.rkey i{display:inline-block;width:14px;height:14px;border-radius:50%;margin-right:5px;vertical-align:-2px;border:2px solid #c9c8dc}
.panel{border-top:1px solid var(--line);padding:16px 0 4px}
.panel .no{font-weight:800;color:var(--coral);font-size:14px}.panel h2{margin:2px 0 0;font-size:24px}.panel .br{font-size:14px;color:var(--soft)}
.kb{display:block;width:100%;height:auto;margin:6px 0 2px}
.row{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin:10px 0}
.seg{display:inline-flex;border:1.5px solid var(--navy);border-radius:999px;overflow:hidden}
.seg button{font:600 14px Inter,system-ui,sans-serif;border:0;background:#fff;color:var(--navy);min-height:40px;padding:0 13px;cursor:pointer}
.seg button[aria-pressed=true]{background:var(--navy);color:#fff}
.lab{font-size:13px;color:var(--soft);font-weight:600}
.tog{font:600 14px Inter,system-ui,sans-serif;border:1.5px solid var(--navy);background:#fff;color:var(--navy);border-radius:999px;min-height:40px;padding:0 14px;cursor:pointer}
.tog[aria-pressed=true]{background:var(--navy);color:#fff}
.three{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:12px 0}
.three p{margin:0 0 8px}.dots{display:inline-flex;gap:6px;margin-left:6px;vertical-align:middle}.dots i{width:16px;height:16px;border-radius:50%;border:2px solid var(--coral);display:inline-block}.dots i.on{background:var(--coral)}
.ok{font:700 15px Inter,system-ui,sans-serif;border:0;border-radius:12px;background:var(--navy);color:#fff;min-height:44px;padding:0 16px;cursor:pointer}
.no2{font:600 15px Inter,system-ui,sans-serif;border:1.5px solid var(--navy);border-radius:12px;background:#fff;color:var(--navy);min-height:44px;padding:0 14px;cursor:pointer}
.msg{font-weight:700;color:var(--coral);min-height:1.4em;margin:8px 0 0}
.log{display:flex;flex-wrap:wrap;gap:8px}.log button{font:600 15px Inter,system-ui,sans-serif;border:1.5px solid var(--line);background:#fff;color:var(--navy);border-radius:12px;min-height:44px;padding:0 14px;cursor:pointer}
.log button[aria-pressed=true]{border-color:var(--navy);background:var(--navy);color:#fff}
.since{font-size:13.5px;color:var(--soft);margin:6px 0 0;min-height:1.3em}
.nav2{display:flex;justify-content:space-between;gap:10px;margin:18px 0 8px}.nav2 button{font:600 14.5px Inter,system-ui,sans-serif;border:1.5px solid var(--navy);background:#fff;color:var(--navy);border-radius:999px;min-height:42px;padding:0 16px;cursor:pointer}
.nav2 button:disabled{opacity:.35;cursor:default}
.roll text{font:700 10px Inter,system-ui,sans-serif;pointer-events:none}
.grp{display:inline-flex;align-items:center;gap:8px}.kbw{overflow-x:auto;scrollbar-width:thin}.kb{max-width:none}
.log button[data-v="1"][aria-pressed=true]{background:#fbe0d8;border-color:#e4572e;color:var(--navy)}.log button[data-v="2"][aria-pressed=true]{background:#e4572e;border-color:#e4572e;color:#fff}
@media(max-width:520px){.seg button{padding:0 10px}}
'''

def build():
    J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    data = {'notes': MP.NOTES, 'tempo': M.TEMPO, 'tmin': 30, 'tmax': round(M.TEMPO * 1.2), 'holds': [list(h) for h in MP.HOLDS], 'flats': SPELL,
            'items': ITEMS + JOINS, 'order': [x for p, j in zip(ITEMS, JOINS + [None]) for x in ([p['id'], j['id']] if j else [p['id']])]}
    eng = open(os.path.join(HERE, 'model.js')).read()
    eng = eng[eng.index('/* ---------- sound ---------- */'):eng.index('function play(')]
    js = MP.TM.JS + open(os.path.join(HERE, 'practice.js')).read().replace('/*ENGINE*/', eng)
    title = 'Practise Mozart’s Rondo from K. 545, phrase by phrase'
    route = ''
    for i, p in enumerate(ITEMS):
        route += f'<button type="button" class="nd" data-go="{p["id"]}" aria-label="Phrase {i + 1}: {E(p["t"])}">{i + 1}</button>'
        if i < len(JOINS):
            route += f'<button type="button" class="jn" data-go="{JOINS[i]["id"]}" aria-label="The join from phrase {i + 1} into phrase {i + 2}"></button>'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><!-- HELD: not linked, not in the sitemap. --><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} | Piano Butler</title>
<meta name="description" content="Mozart’s Rondo, K. 545, in eighteen phrases and the joins between them: hear each one with its bars lit, one hand or both, slower or at speed, with the note names and the keys, and keep track of how each one is going.">
<link rel="canonical" href="https://thepianobutler.com/analysis/{SLUG}-practice.html">
<style>{MP.TM.nocom(CSS)}{MP.TM.rd('practice.css')}</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){{try{{gtag('event',n,p||{{}})}}catch(e){{}}}}</script>
</head><body data-piece="{SLUG}">
<header><a class="logo" href="/"><svg viewBox="0 0 40 24" width="34" height="20" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>Piano Butler</a><nav><a href="/">Find pieces</a><a href="/learn/index.html">Learn</a><a href="/practise.html">Practise</a><a href="/printables.html">Print</a></nav></header>
<main>
<div class="modes" role="navigation" aria-label="Mode"><a href="{SLUG}.html" id="toA">Analysis</a><span class="on" aria-current="page">Practice</span></div>
<h1>Practise the Rondo, phrase by phrase</h1><p class="by">Wolfgang Amadeus Mozart (1756-1791), Sonata in C, K. 545, 3rd movement</p>
<p class="lead">Eighteen phrases, and the joins between them. Learn one, then the join, then the next. Tap a bar on the score to play from there.</p>
<p class="lg">Tap a number: it plays here.</p>
<div class="pmap"><div class="route" id="route">{route}</div>{MP.TM.FW()}</div>
<p class="rkey"><span><i></i>not started</span><span><i style="background:#fbe0d8;border-color:#e4572e"></i>not yet</span><span><i style="background:#e4572e;border-color:#e4572e"></i>got it</span><span><i style="background:#26296b;border-color:#26296b"></i>comfortable</span></p>

<section class="panel" id="panel" aria-live="polite">
<div class="no" id="kno"></div><h2 id="ktitle"></h2><div class="br" id="kbars"></div>
<div class="pblk"><div class="exs" id="exs"></div>
<div class="kbw"><svg class="kb" id="kb" role="img" aria-label="The piano keys: the keys being played light up."></svg></div>
<div class="rollw"><svg class="roll" id="roll" role="img" aria-label="The notes as bars: high notes higher, long notes longer, with their names. Coral: right hand. Navy: left hand."></svg></div></div>
<div class="cbar" role="group" aria-label="Play and practise"><button type="button" class="cp" id="play" aria-pressed="false">▶ Play</button>
<div class="cg tgw"><button type="button" class="cmore" aria-expanded="false" aria-label="More: beat, click, count, count-in, loop, note names">⋯</button><div class="tgs" role="group" aria-label="Show and hear the beat"><button type="button" data-tg="beat">Beat</button><button type="button" data-tg="click">Click</button><button type="button" data-tg="words">Count</button><button type="button" data-tg="count">Count-in</button><button type="button" id="loop" aria-pressed="false">Loop</button><button type="button" id="names" aria-pressed="true">Names</button></div></div>
<div class="cg hd" id="hands" role="group" aria-label="Hands"><button type="button" data-v="both" aria-pressed="true">Both</button><button type="button" data-v="0" aria-pressed="false">Right</button><button type="button" data-v="1" aria-pressed="false">Left</button></div>
<div class="tempo cg"></div></div>
<p class="lg"><i style="background:#e4572e"></i>right hand<i style="background:#5b5fb0"></i>left hand</p>
<p class="lg" style="margin-top:8px"><b>Beat</b>: an orange box on the score stands on the beat you hear; the first beat is stronger. <b>Click</b>: you hear it. <b>Count</b>: the words 1 + 2 + in the box (say “and” for +). <b>Count-in</b>: one bar before each start. <b>Names</b>: the note names. (On a phone these are behind the ⋯ button.) <b>Speed</b>: − and + change it by one (hold to run); <b>Tap</b> sets it to the beat you tap; the mark on the slider is “At speed”. The speed is beats in a minute. 104 is our choice: the score says only “Allegretto”.</p>
<div class="three"><p><b>Three in a row, then faster.</b> Play it yourself at the piano. Each time it goes right, press “Played it right”.<span class="dots" id="dots"><i></i><i></i><i></i></span></p>
<div class="row" style="margin:0"><button type="button" class="ok" id="right">✓ Played it right</button><button type="button" class="no2" id="slip">✗ It slipped</button></div>
<p class="msg" id="msg"></p></div>
<p style="margin:14px 0 6px"><b>How is it today?</b></p>
<div class="log" id="log"><button type="button" data-v="1" aria-pressed="false">Not yet</button><button type="button" data-v="2" aria-pressed="false">Got it</button><button type="button" data-v="3" aria-pressed="false">Comfortable</button></div>
<p class="since" id="since"></p>
<div class="nav2"><button type="button" id="prev">‹ Back</button><button type="button" id="next">Next ›</button></div>
</section>
<p class="sm">A phrase is one musical sentence, from its first note to where it lands. The line between two numbers is the join. The 14 pieces of the analysis make 18 phrases here: the long ones are split.</p>
<p class="note">Kept on this device only. Nothing is sent anywhere. The notes are our typing of the 1878 edition, played with our piano samples.</p>
</main>
<script type="application/json" id="data">{J(data)}</script>
<script>{MP.TM.nocom(js)}{MP.TM.rd('practice.js')}</script>
</body></html>'''

if __name__ == '__main__':
    import site_header; h = site_header.finish(build())
    open(f'{SITE}/analysis/{SLUG}-practice.html', 'w').write(h)
    print('wrote', len(h), 'bytes;', len(ITEMS), 'phrases,', len(JOINS), 'joins')
