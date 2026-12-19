#!/usr/bin/env python3
"""PRACTICE MODE for Clair de lune (16 Dec 2026), on the model of model_practice.py (Mozart; not changed): the chunks
are PHRASES (model_debussy.PHRASES), a join after each (one bar each side), tap a bar to play from there, loop, one
hand or both, 60 / 80 / 100 % of a STEADY count (no rubato in practice), with the sustain pedal (our suggestion), note
names as printed in our engraving (debussy/eng/spell.json). Writes analysis/debussy-clair-de-lune-practice.html, HELD.
Usage: debussy_practice.py <site dir>   (run debussy_page.py first: it clears and writes the tiles this page shares)"""
import sys, os, json, html, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import debussy_page as DP         # reads sys.argv[1] as the site dir
import model_debussy as M
E = html.escape
SITE = DP.SITE; SLUG = M.SLUG
PCSS = re.search(r"CSS = MP\.CSS \+ r'''(.*?)'''", open(os.path.join(HERE, 'model_practice.py')).read(), re.S).group(1)
NM = {0: 'C', 1: 'D', 2: 'E', 3: 'F', 4: 'G', 5: 'A', 6: 'B'}
ACC = {0.0: '', -0.5: '♭', 0.5: '♯', -1.0: '𝄫', 1.0: '𝄪'}
SPELL = json.load(open(os.path.join(DP.ENG, 'spell.json')))
NAMES = sorted({(round(b, 3), m, NM[n] + ACC.get(a, '')) for b, m, n, a in SPELL})

def bar_label(s, e):
    a, z = int(s // 3) + 1, int((e - 1e-6) // 3) + 1
    return f'bar {a}' if a == z else f'bars {a}-{z}'
SECOF = {p['id']: p['sec'] for p in M.PIECES}
ITEMS = []
for i, p in enumerate(M.PHRASES):
    ITEMS.append({'id': p['id'], 'kind': 'piece', 'n': i + 1, 'sec': SECOF[p['piece']], 'piece': p['piece'], 't': p['title'],
                  'bars': bar_label(p['s'], p['e']), 's': p['s'], 'e': p['e'], 'rows': DP.rows_for('ph-' + p['id'], p['s'], p['e'])})
JOINS = []
for i in range(len(M.PHRASES) - 1):
    a, b = M.PHRASES[i], M.PHRASES[i + 1]
    s, e = max(a['s'], a['e'] - 3), min(b['e'], b['s'] + 3)      # one bar each side of the join
    jid = f'j{i + 1}'
    JOINS.append({'id': jid, 'kind': 'join', 'n': i + 1, 'from': a['id'], 'to': b['id'], 'piece': a['piece'], 't': f'From phrase {i + 1} into phrase {i + 2}',
                  'bars': bar_label(s, e), 's': s, 'e': e, 'rows': DP.rows_for('ph-' + jid, s, e), 'note': ''})

CSS = DP.CSS + PCSS

def build():
    J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    data = {'notes': DP.NOTES, 'base': M.BASE, 'tmin': 15, 'tmax': round(M.BASE * 1.2), 'bpb': 3, 'rub': sorted(M.TEMPO['map']),
            'steady': sorted((M.STEADY or {'map': [[0, 0], [M.END, M.END * 60 / M.BASE]]})['map']), 'pedal': M.PEDAL or [],
            'names': [list(x) for x in NAMES], 'sw': DP.SCALE_WIDE,
            'items': ITEMS + JOINS, 'order': [x for p, j in zip(ITEMS, JOINS + [None]) for x in ([p['id'], j['id']] if j else [p['id']])]}
    eng = open(os.path.join(HERE, 'debussy.js')).read()
    eng = eng[eng.index('/* ---------- the clocks'):eng.index('/* ---------- the pieces ---------- */')]
    eng = eng.replace('window.PB_PLAY=play;window.PB_STOP=stopAll;', '')
    js = DP.TM.JS + open(os.path.join(HERE, 'debussy-practice.js')).read().replace('/*ENGINE*/', eng)
    title = 'Practise Debussy’s Clair de lune, phrase by phrase'
    route = ''
    for i, p in enumerate(ITEMS):
        route += f'<button type="button" class="nd" data-go="{p["id"]}" aria-label="Phrase {i + 1}: {E(p["t"])}">{i + 1}</button>'
        if i < len(JOINS):
            route += f'<button type="button" class="jn" data-go="{JOINS[i]["id"]}" aria-label="The join from phrase {i + 1} into phrase {i + 2}"></button>'
    prov = ' PROVISIONAL DATA (part B)' if M.PROVISIONAL else ''
    n = len(ITEMS)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><!-- HELD: not linked, not in the sitemap. --><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} | Piano Butler</title>
<meta name="description" content="Debussy’s Clair de lune in {n} phrases and the joins between them: hear each one with its bars lit, one hand or both, slower or at speed, with the note names and the keys, and keep track of how each one is going.">
<link rel="canonical" href="https://thepianobutler.com/analysis/{SLUG}-practice.html">
<style>{DP.TM.nocom(CSS)}{DP.TM.rd('practice.css')}</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){{try{{gtag('event',n,p||{{}})}}catch(e){{}}}}</script>
</head><body data-piece="{SLUG}">
<header><a class="logo" href="/"><svg viewBox="0 0 40 24" width="34" height="20" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>Piano Butler</a><nav><a href="/">Find pieces</a><a href="/learn/index.html">Learn</a><a href="/practise.html">Practise</a><a href="/printables.html">Print</a></nav></header>
<main>
<div class="modes" role="navigation" aria-label="Mode"><a href="{SLUG}.html" id="toA">Analysis</a><span class="on" aria-current="page">Practice</span></div>
<h1>Practise Clair de lune, phrase by phrase</h1><p class="by">Claude Debussy, Suite bergamasque, the third piece</p>
<p class="lead">{n} phrases, and the joins between them. Learn one, then the join, then the next. Tap a bar on the score to play from there.</p>
<p class="lg">Tap a number: it plays here.</p>
<div class="pmap"><div class="route" id="route">{route}</div>{DP.TM.FW()}</div>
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
<p class="lg" style="margin-top:8px"><b>Beat</b>: an orange box on the score stands on the beat you hear; the first beat is stronger. <b>Click</b>: you hear it. <b>Count</b>: the words in the box: slowly 1 to 9, near full speed 1 + a 2 + a 3 + a (say “and” for +). <b>Count-in</b>: one bar before each start. <b>Names</b>: the note names. (On a phone these are behind the ⋯ button.) <b>Speed</b>: − and + change it by one (hold to run); <b>Tap</b> sets it to the beat you tap; the mark on the slider is “At speed”. The speed is big beats in a minute (a big beat is three quavers): to tap it, tap on 1, 4 and 7 only. 42 is our choice: the score gives no number.</p>
<div class="three"><p><b>Three in a row, then faster.</b> Play it yourself at the piano. Each time it goes right, press “Played it right”.<span class="dots" id="dots"><i></i><i></i><i></i></span></p>
<div class="row" style="margin:0"><button type="button" class="ok" id="right">✓ Played it right</button><button type="button" class="no2" id="slip">✗ It slipped</button></div>
<p class="msg" id="msg"></p></div>
<p style="margin:14px 0 6px"><b>How is it today?</b></p>
<div class="log" id="log"><button type="button" data-v="1" aria-pressed="false">Not yet</button><button type="button" data-v="2" aria-pressed="false">Got it</button><button type="button" data-v="3" aria-pressed="false">Comfortable</button></div>
<p class="since" id="since"></p>
<div class="nav2"><button type="button" id="prev">‹ Back</button><button type="button" id="next">Next ›</button></div>
</section>
<p class="sm">A phrase is one musical sentence, from its first note to where it lands. The line between two numbers is the join. The 19 pieces of the analysis make {n} phrases here: the last piece, the ending, is split in two. The count stays steady (no rubato), so you can learn the rhythm first. The sustain pedal is on, as our suggestion.</p>
<p class="note">Kept on this device only. Nothing is sent anywhere. The notes are our engraving of the 1905 first edition, played with our piano samples.</p>
</main>
<script type="application/json" id="data">{J(data)}</script>
<script>{DP.TM.nocom(js)}{DP.TM.rd('practice.js')}</script>
</body></html>'''

if __name__ == '__main__':
    h = build()
    open(f'{SITE}/analysis/{SLUG}-practice.html', 'w').write(h)
    print('wrote', len(h), 'bytes;', len(ITEMS), 'phrases,', len(JOINS), 'joins')
