"""The lighter top of an analysis page (her 21 Dec 2026, 00:55-01:03; claude/decision-royal-talk-placement-2026-12-21.md). A TRIAL on Für Elise only, until her OK.
page.py says topline=True: the talks stand right under the title; the map at the top becomes one sticky line; one small score window at the foot of the screen serves the line, the whole and the
talks; the full map (order, keys) moves to "What the whole shows". A page without topline comes out byte for byte as before. After her OK: fold adapt() into engine.js and drop the old top."""
import json, re, html
E = html.escape
def one(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)
def talks(royal, rbox, label):
    """the two clips from royal.make()'s boxes -> one block; and {piece index: the small link at its bars}"""
    if not royal: return '', rbox      # a piece without talks keeps the sticky line and loses nothing else
    all_ = ''.join(rbox[i] for i in sorted(rbox)); cast = re.search(r'<div class="cast".*?</div></div>', all_, re.S)[0]
    H = re.findall(r'data-r="(\d+)"><div class="ryh"><button class="btn">▶ Listen \((\d+) s\)</button><b>(.*?)</b></div><audio preload="none" src="(.*?)"></audio><ol class="ryw"[^>]*>(.*?)</ol>', all_, re.S)
    H.sort(key=lambda x: int(x[0])); assert len(H) == len(royal); bt = fo = ''; link = {}
    for k, sec, t, src, li in H:
        r = royal[int(k)]; p = r['piece']; c = next(x for x in json.load(open(f"{r['dir']}/clips.json")) if x['id'] == r['id'])
        b = [label[n[1]] for l in c['lines'] for n in l.get('notes', []) if label[n[1]]]; bars = f'bars {min(b, key=int)}-{max(b, key=int)}'      # the bars whose notes are heard in the talk
        bt += f'<button class="tkb" data-r="{k}"><i aria-hidden="true">▶</i><span><b>{t}</b><small>{sec} s · about {bars}</small></span></button><audio preload="none" data-r="{k}" src="{src}"></audio>'
        fo += f'<h4>{t}</h4><ol class="ryw" data-r="{k}">{li}</ol>'
        link[p] = f'<p class="tkl"><a href="#talks" data-r="{k}">👑 The talk about these bars ↑</a></p>'
    n = {1: 'A short talk', 2: 'Two short talks'}[len(H)]
    return f'<section id="talks" aria-label="{n} about this piece"><p class="tkh">{n}, before you start</p><div class="tkr">{bt}</div>{cast}<details><summary>Read the words</summary>{fo}</details></section>', link
def line(c, spans, NH, total, SC):
    """the sections and the numbers of the pieces, in the order of the score, each once; a tap plays it the way the score has it (the first time you hear it)"""
    P, runs = c['pieces'], []; first = {}; last = {}
    for a, z, p in spans: first.setdefault(p, (a, z)); last[p] = z
    for i, p in enumerate(P):
        if runs and runs[-1][0] == p['sec']: runs[-1][1].append(i)
        else: runs.append([p['sec'], [i]])
    g = ''
    for r, (s, ps) in enumerate(runs):
        a, z = first[ps[0]][0], max(last[i] for i in ps); n = c['names'][s]
        wd = ' wd' if len(n) > 2 else ''
        g += f'<span class="lg" role="group" aria-label="Part {E(n)}"><button class="ls {SC[s]}{wd}" data-r="{r}" data-s="{a}" data-e="{z}" aria-label="Play part {E(n)}, pieces {ps[0]+1} to {ps[-1]+1}">{E(n)}</button>'
        g += ''.join(f'<button class="pb lp" data-p="{i}" data-r="{r}" data-s="{first[i][0]}" data-e="{first[i][1]}" aria-label="Play piece {i+1}: {E(P[i]["t"])}">{i+1}</button>' for i in ps) + '</span>'
    g += f'<a class="lpr" href="{c["slug"]}-practice.html">Practice →</a>'      # on a phone, at the end of the line once the big button has scrolled away
    assert first[0][0] == 0 and max(last.values()) == NH
    return f'''<section id="map" aria-label="The piece on one line"><div class="lrow"><button class="btn" id="listenFirst">▶ Whole piece ({total})</button><a class="btn ghost" id="toP" href="{c['slug']}-practice.html">Practice →</a></div>
<div class="lline"><button id="lineGo" aria-label="Play the whole piece">▶</button><div class="lscr{' long' if len(P) > 22 else ''}">{g}</div></div></section>
<p class="lhint">Tap a {'name' if len(c['names'][P[0]['sec']]) > 2 else 'letter'} or a number: that part plays, and its score shows in a small window. Each number is a small piece of a few bars, not one bar.</p>'''
def whole(c, M, total):
    return f'''<p>Here is the whole piece again, in the order you hear it, with its keys. {c['maptext']} Tap a {'name' if len(c['names'][c['pieces'][0]['sec']]) > 2 else 'letter'} or a number to play it.</p><div class="mwrap">{M}</div><div class="row"><button class="btn" id="playWhole">▶ Play the whole piece ({total})</button><a class="btn ghost" href="{c['slug']}-practice.html">Practise it →</a></div>'''
WIN = '''<div class="fw" id="win" hidden><div class="fwh"><p class="fwT" aria-live="polite"></p><button class="fwX">■ Stop</button></div><div class="score"></div><a class="fwl" href="#piece1">Read about this piece ↓</a></div>
<div class="fw" id="twin" hidden><div class="fwh"><p class="fwT"></p><button class="twX">■ Stop</button></div><p class="twl" aria-live="off"><b></b><span></span></p><div class="score"></div></div>
'''
def adapt(js):
    """engine.js for the sticky line: one window for everything, no small bar at the top, the line lights whatever plays"""
    js = one(js, "function fwOf(btn){var h=btn&&btn.id==='playWhole'?$('#whole').parentNode:$('#map'),w=$$('.fw',h);return w[btn&&btn.id==='playWhole'?w.length-1:0]}", "function fwOf(){return $('#win')}")
    js = one(js, "playWhole(W===fwOf($('#playWhole'))?$('#playWhole'):$('#listenFirst'),i)", "playWhole(cur&&cur.btn||$('#listenFirst'),i)")
    js = one(js, "if($('#nowbar'))$('#nowbar').hidden=true;$$('.fwX').forEach(function(b){b.textContent='▶ Play'})", "setTimeout(function(){if(!cur||!cur.o.whole){var w=$('#win');if(c.ended&&c.o.whole&&!cur){$('.fwX',w).textContent='▶ Again';w.dataset.end=scrollY}else{w.hidden=true;w.classList.remove('atop')}}},0)")
    js = one(js, "W.hidden=false;$('.fwX',W).textContent='■ Stop'", "W.hidden=false;delete W.dataset.end;$('.fwX',W).textContent='■ Stop'")
    js = one(js, "cls('.pb[data-p=\"'+P+'\"]','lit',true);", "cls('.pb[data-p=\"'+P+'\"]','lit',true);PBLineLit(P);")
    js = one(js, "$('#nowT').textContent=tx;", "")
    js = one(js, "var mb=$('#map').getBoundingClientRect();if(mb.bottom<150)W.classList.remove('atop');$('#nowbar').hidden=mb.bottom>90&&mb.top<innerHeight-120", "if(W.classList.contains('atop')&&$('#map').getBoundingClientRect().top<W.getBoundingClientRect().bottom)W.classList.remove('atop')")
    js = one(js, "$('#nowX').addEventListener('click',function(){stopAll()});", "")
    js = one(js, "playWhole(n?$('#playWhole'):$('#listenFirst'),o.at)", "playWhole($('#listenFirst'),o.at)")
    js = one(js, "$$('#map .wp,#map .ws')", "$$('.mg .wp,.mg .ws,#map .lp,#map .ls')")
    js = one(js, "PBPlace($('#map .fw'));playWhole(b,0)", "PBPlace($('#win'),b);playWhole(b,0)"); js = re.sub(r"PBPlace\(\$\('#map \.fw'\)", "PBPlace($('#win')", js); assert '#map .fw' not in js
    return one(js, "window.pbLay=lay;", "window.pbLay=lay;window.pbStrip=function(W,P){var d=strip(W,P);$$('.pw',W).forEach(function(e){e.hidden=e!==d});return d};")
