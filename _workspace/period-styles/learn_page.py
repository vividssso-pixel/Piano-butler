#!/usr/bin/env python3
"""learn/styles-baroque-1-preview.html: a held preview of Styles through time, Baroque 1 (The little signs: ornaments).
Head and header are learn/f8-preview.html's own (the Learn look, GA); its own small player (no Read & listen file touched):
the seven clips, the line being said with its phrase lit, the page image with the block being read outlined.
noindex, nofollow; no link from any page; no sitemap line. GA events carry held: true.
15 Dec (Director's note 10:47; her 10:44 "하이라이트가 같이 읽어주는 느낌이면 더 좋을 것 같아 그때그때 필요한거 예제로 보여주는 것도
좋고"): with read.json and moments.js (both from _workspace/readalong-moments-1215/) the page reads along: each phrase lights
only the page lines that say it (or the one sign of the table it names), in the Read & listen marker look, in place of the
old outline round the whole block; and at the moments read.json names, a small card shows the notes on a staff and keys in
time with the clip's own sound (moments.js, inlined). Without them the page is built as before (byte for byte).
15 Dec 17:06 (Director's note; her 17:05 "좀 더 재밌었으면 좋겠는데", 17:06 "B"): with clips-b.json and read-b.json too, the page
carries both recordings, a small A / B switch above the player, B (the bold version, learn/styles/baroque-1/b/) by default;
A's files stay as they are so she can compare. Without them the page is built as before.
Usage: learn_page.py <learn dir> <clips.json> <boxes.json> [<read.json> <moments.js> [<clips-b.json> <read-b.json>]]"""
import sys, re, json, os
D, CJ, BJ = sys.argv[1:4]; RJ, MJ, CJB, RJB = (sys.argv[4:8] + [None] * 4)[:4]
s = open(f'{D}/f8-preview.html', encoding='utf-8').read()
head, rest = s.split('<body>', 1)
T = 'The little signs: ornaments'; DESC = 'Styles through time, Baroque 1: how to read and play Baroque ornaments, from Bach’s own table for his son, with sound, a myth and viva questions.'
head = re.sub(r'<!-- held preview of F8.*?-->', '<!-- held preview of Styles through time, Baroque 1 (14 Dec 2026, Director\'s note 18:53): not linked, not in the sitemap -->', head, flags=re.S)
head = re.sub(r'<title>.*?</title>', f'<title>{T} | Styles through time | Piano Butler</title>', head)
for p in ('name="description"', 'property="og:description"'): head = re.sub(r'(<meta ' + p + r' content=")[^"]*', r'\g<1>' + DESC, head)
head = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + T + ' | Piano Butler', head)
head = re.sub(r'<link rel="canonical"[^>]*>', '', head)
assert 'noindex, nofollow' in head and 'F8' not in head and 'piano’s story' not in head.lower(), 'template changed'
CSS = '''<style>.pl{border:1px solid var(--line);border-radius:14px;background:#fff;padding:14px;margin:10px 0 18px}
.pl .row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}.pl .go{border:0;border-radius:999px;background:var(--coral);color:#fff;font:700 15px Inter,system-ui,sans-serif;min-height:44px;padding:0 18px;cursor:pointer}
.pl .tt{font-weight:700;color:var(--navy);flex:1;min-width:160px}.pl .tm{color:var(--soft);font-size:13px;font-variant-numeric:tabular-nums}
.pl ol{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:4px}.pl li button{width:100%;text-align:left;border:1px solid var(--line);background:#fbfaf6;border-radius:10px;padding:8px 12px;min-height:44px;font:600 14px Inter,system-ui,sans-serif;color:var(--navy);cursor:pointer;display:flex;justify-content:space-between;gap:8px}
.pl li button.on{border-color:var(--coral);background:#fdece5}.pl li button span{color:var(--soft);font-weight:500}
.cap{margin:12px 0 0;min-height:4.5em;font-size:17px;line-height:1.5}.cap b{display:block;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--soft)}.cap .lit{color:var(--coral)}
.pgv{position:relative;margin-top:12px;border:1px solid #d9d5c7;box-shadow:0 2px 3px rgba(38,41,107,.08);background:#fff}.pgv img{display:block;width:100%;height:auto}
.pgv .hl{position:absolute;border:2.5px solid var(--coral);border-radius:6px;transition:all .25s;pointer-events:none}''' + ('' if not RJ else '''
.pgv .mkl{position:absolute;inset:0;pointer-events:none}.pgv .mkh{position:absolute;border-radius:3px;background:linear-gradient(transparent 30%,rgba(255,206,84,.72) 30%,rgba(255,206,84,.72) 100%);mix-blend-mode:multiply;animation:calmin .3s ease-out both}
.pgv .mkb{position:absolute;border-radius:2px;box-shadow:0 0 0 3px #ffc440,0 0 10px rgba(255,196,64,.8);animation:calmin .3s ease-out both}
@keyframes calmin{from{opacity:0}to{opacity:1}}''') + '''
.vq{margin:8px 0 0 18px;padding:0}.vq li{margin:6px 0}</style>'''
head = head.replace('</head>', CSS + '</head>', 1)
hdr = rest[:rest.index('<main>')]
clips = json.load(open(CJ, encoding='utf-8')); boxes = json.load(open(BJ))
import hashlib
def ver(fn):   # 15 Dec (Director's note 13:17): each audio URL carries the file's own hash, so a new recording is heard by everyone at once
    p = os.path.join(D, 'styles/baroque-1', fn); return fn + ('?v=' + hashlib.md5(open(p, 'rb').read()).hexdigest()[:8] if os.path.exists(p) else '')
data = {'clips': [{'t': c['t'], 'f': 'styles/baroque-1/' + ver(c['f']), 's': c['s'], 'l': [{k: v for k, v in ln.items() if k in ('t0', 't1', 'who', 'text', 'sp', 'cue')} for ln in c['l']]} for c in clips],
        'boxes': [{k: v['b'] for k, v in p['ids'].items()} for p in boxes]}
total = sum(c['s'] for c in clips)
main = ('<main><div class="hd"><a class="mini" href="index.html" title="All lessons" style="--k:#26296b"><span class="ix"><b>XI</b><i>&#9835;</i></span><span class="big">1</span></a>'
        '<div class="hdt"><div class="kick">Learn · Styles through time · Baroque · 1</div><h1>The little signs: ornaments</h1><p class="by">By Clara Sohyun Park</p></div></div>'
        '<div class="dlg"><p class="b"><span>The Butler</span>“Season one: <b>Baroque</b>. Episode one: the little signs over the notes, and how Bach himself said to play them.”</p>'
        '<p class="c"><span>Clara</span>“The second one has extra notes, on the B!”</p>'
        '<p class="b"><span>The Butler</span>“Those extra notes are an <b>ornament</b>. Listen first, then read its sign.”</p></div>'
        f'<h2 style="font-family:PF;font-size:24px;margin:28px 0 6px">Listen to the episode</h2><p style="margin:0 0 10px;color:var(--soft);font-size:15px">The Butler and Clara, seven short parts, about {round(total / 60 + .2)} minutes. Press play.</p>'
        '<div class="pl" id="pl"><div class="row"><button class="go" id="go" aria-label="Play">▶ Play</button><span class="tt" id="tt"></span><span class="tm" id="tm"></span></div>'
        '<div class="cap" id="cap" aria-live="polite"><b>&nbsp;</b>&nbsp;</div><div class="pgv" id="pgv"><img id="pimg" src="styles/baroque-1/page-1.webp" width="1000" height="1415" alt="Styles through time, Baroque 1, page 1"><div class="hl" id="hl" hidden></div></div>'
        '<ol id="cl"></ol><audio id="au" preload="none"></audio></div>'
        '<h2 style="font-family:PF;font-size:24px;margin:28px 0 6px">An examiner might ask</h2><ol class="vq">'
        '<li><b>Which ornaments are in your Baroque piece, and how do you play them?</b> Name each sign (trill, mordent, turn), play each one slowly, then in time.</li>'
        '<li><b>Where did you find out how to play them?</b> The composer’s own table (Bach, 1720) and a book of the time (C. P. E. Bach, 1753).</li>'
        '<li><b>How would you explain Baroque ornaments in a programme note?</b> Signs as shorthand; the player’s decoration; Bach’s table for Friedemann; one line on your own piece.</li></ol>'
        '<h2 style="font-family:PF;font-size:24px;margin:28px 0 6px">Print it</h2><div class="prt"><a href="styles/baroque-1/baroque-1.pdf" target="_blank" rel="noopener"><span class="pg"><img src="styles/baroque-1/page-1.webp" width="1000" height="1415" alt="Page 1" loading="lazy"></span><b>The two pages</b><span class="c">A4 PDF</span></a></div>'
        '<p class="note">Every fact in this episode comes from a checked source: Bach’s own table (1720), C. P. E. Bach’s book (1753), libraries and published research.</p><p class="next"><a href="index.html">All lessons</a></p></main>')
JS = '''<script>var CHK='XI-B1',PB=''' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ''';
(function(){var au=document.getElementById('au'),go=document.getElementById('go'),tt=document.getElementById('tt'),tm=document.getElementById('tm'),cap=document.getElementById('cap'),img=document.getElementById('pimg'),hl=document.getElementById('hl'),cl=document.getElementById('cl'),ci=0,started=false,lastKey='';
function ev(n,p){try{if(typeof pbEv==='function')pbEv(n,Object.assign({chapter:CHK,held:true},p||{}))}catch(e){}}
function fmt(s){s=Math.max(0,Math.round(s));return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}
function esc(t){return t.replace(/&/g,'&amp;').replace(/</g,'&lt;')}
PB.clips.forEach(function(c,i){var li=document.createElement('li'),b=document.createElement('button');b.innerHTML=(i+1)+'. '+esc(c.t)+' <span>'+fmt(c.s)+'</span>';b.onclick=function(){load(i,true)};li.appendChild(b);cl.appendChild(li)});
function mark(){[].forEach.call(cl.querySelectorAll('button'),function(b,i){b.classList.toggle('on',i===ci)});tt.textContent=(ci+1)+' of '+PB.clips.length+' · '+PB.clips[ci].t}
function load(i,play){ci=i;au.src=PB.clips[i].f;mark();show(0);if(play){au.play().catch(function(){})}}
function show(t){var c=PB.clips[ci],ln=null;for(var k=0;k<c.l.length;k++){if(c.l[k].t0<=t+0.05)ln=c.l[k]}if(!ln)ln=c.l[0];tm.textContent=fmt(t)+' / '+fmt(c.s);
 var cue=ln.cue||c.l[0].cue,key=ci+':'+c.l.indexOf(ln)+':';
 if(ln.who==='piano'){var h='<b>Listen</b>♪';}else{var tx=ln.text,sp=ln.sp||[[ln.t0,0,tx.length]],j=0;for(var k=0;k<sp.length;k++){if(sp[k][0]<=t+0.02)j=k}key+=j;var h='<b>'+(ln.who==='B'?'The Butler':'Clara')+'</b>';sp.forEach(function(p,k){var s=esc(tx.slice(p[1],p[2]));h+=(k===j?'<span class="lit">'+s+'</span>':s)})}
 if(key!==lastKey){cap.innerHTML=h;lastKey=key}
 if(cue){var src='styles/baroque-1/page-'+cue.p+'.webp';if(img.getAttribute('src')!==src){img.setAttribute('src',src);img.alt='Styles through time, Baroque 1, page '+cue.p}var bx=PB.boxes[cue.p-1][cue.r];if(bx){hl.hidden=false;hl.style.left=(bx[0]*100-0.6)+'%';hl.style.top=(bx[1]*100-0.4)+'%';hl.style.width=(bx[2]*100+1.2)+'%';hl.style.height=(bx[3]*100+0.8)+'%'}else hl.hidden=true}}
au.addEventListener('timeupdate',function(){show(au.currentTime)});
au.addEventListener('play',function(){go.textContent='❚❚ Pause';go.setAttribute('aria-label','Pause');if(!started){started=true;ev('chapter_play')}});
au.addEventListener('pause',function(){go.textContent='▶ Play';go.setAttribute('aria-label','Play')});
au.addEventListener('ended',function(){if(ci+1<PB.clips.length)load(ci+1,true);else{ev('chapter_done');go.textContent='▶ Play again'}});
go.onclick=function(){if(!au.src||au.src===location.href)load(ci,true);else if(au.paused)au.play().catch(function(){});else au.pause()};
mark();show(0);hl.hidden=true;
document.querySelectorAll('.prt a').forEach(function(a){a.addEventListener('click',function(){ev('print_click',{book:'styles'})})});})();</script></body></html>'''
if RJ:   # read along + moments (15 Dec): marks and moment cards on the page view, drawn every frame while playing
    rd = json.load(open(RJ, encoding='utf-8')); assert len(rd) == len(data['clips'])
    for c, r in zip(data['clips'], rd):
        assert len(r) == len(c['l'])
        for ln, x in zip(c['l'], r):
            if x['mk']: ln['mk'] = [{k: m[k] for k in ('k', 't', 'e', 'p', 'r')} for m in x['mk']]
            if x.get('lens'): ln['lens'] = x['lens']
    JS = '<script>' + open(MJ, encoding='utf-8').read() + '</script>' + JS
    JS = re.sub(r"PB=\{.*?\};\n", lambda m: 'PB=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n', JS, count=1, flags=re.S)
    main = main.replace('<div class="hl" id="hl" hidden></div></div>', '<div class="hl" id="hl" hidden></div><div class="mkl" id="mkl"></div><div id="moh" style="position:absolute;inset:0;pointer-events:none"></div></div>', 1)
    R = [("hl=document.getElementById('hl'),", "hl=document.getElementById('hl'),mkl=document.getElementById('mkl'),moh=document.getElementById('moh'),pgv=document.getElementById('pgv'),mkKey='',"),
         ("var bx=PB.boxes[cue.p-1][cue.r];if(bx){hl.hidden=false;hl.style.left=(bx[0]*100-0.6)+'%';hl.style.top=(bx[1]*100-0.4)+'%';hl.style.width=(bx[2]*100+1.2)+'%';hl.style.height=(bx[3]*100+0.8)+'%'}else hl.hidden=true}}",
          "hl.hidden=true}\n var act=(ln.mk||[]).filter(function(m){return t>=m.t&&t<m.e&&cue&&m.p===cue.p}),mk2=act.map(function(m){return m.k+m.t}).join('|')+':'+ci;"
          "if(mk2!==mkKey){mkKey=mk2;mkl.innerHTML=act.map(function(m){return m.r.map(function(r){return m.k==='hi'?'<div class=\"mkh\" style=\"left:'+(r[0]*100-.3)+'%;top:'+(r[1]*100)+'%;width:'+(r[2]*100+.6)+'%;height:'+(r[3]*100)+'%\"></div>':'<div class=\"mkb\" style=\"left:'+(r[0]*100)+'%;top:'+(r[1]*100)+'%;width:'+(r[2]*100)+'%;height:'+(r[3]*100)+'%\"></div>'}).join('')}).join('')}\n"
          " var L=ln.lens,el=L&&window.MO?MO.card(moh,'mo:'+ci+':'+L.a,L,t):null;if(el)MO.place(el,pgv,L);else if(moh.firstChild)moh.innerHTML=''}"),
         ("au.addEventListener('play',function(){", "function loop(){if(!au.paused){show(au.currentTime);requestAnimationFrame(loop)}}\nau.addEventListener('play',function(){requestAnimationFrame(loop);"),
         ("function load(i,play){ci=i;au.src=PB.clips[i].f;mark();show(0);", "function load(i,play){ci=i;au.src=PB.clips[i].f;mark();mkKey='';show(0);")]
    for x, y in R:
        assert JS.count(x) == 1, x[:50]; JS = JS.replace(x, y)
if CJB:   # 15 Dec 17:06: A and B on one page, B by default
    def merge(cl, rd):
        for c, r in zip(cl, rd):
            assert len(r) == len(c['l'])
            for ln, x in zip(c['l'], r):
                if x['mk']: ln['mk'] = [{k: m[k] for k in ('k', 't', 'e', 'p', 'r')} for m in x['mk']]
                if x.get('lens'): ln['lens'] = x['lens']
        return cl
    cb = json.load(open(CJB, encoding='utf-8')); rb = json.load(open(RJB, encoding='utf-8')); assert len(rb) == len(cb)
    dB = merge([{'t': c['t'], 'f': 'styles/baroque-1/' + ver('b/' + c['f']), 's': c['s'], 'l': [{k: v for k, v in ln.items() if k in ('t0', 't1', 'who', 'text', 'sp', 'cue')} for ln in c['l']]} for c in cb], rb)
    NUM = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen'.split()
    info = {v: {'n': NUM[len(cl)], 'm': round(sum(c['s'] for c in cl) / 60 + .2)} for v, cl in (('A', data['clips']), ('B', dB))}
    pb = {'clips': dB, 'boxes': data['boxes'], 'sets': {'A': data['clips'], 'B': dB}, 'info': info}
    JS = re.sub(r"PB=\{.*?\};\n", lambda m: 'PB=' + json.dumps(pb, ensure_ascii=False, separators=(',', ':')) + ';\n', JS, count=1, flags=re.S)
    old_i = f'The Butler and Clara, seven short parts, about {round(total / 60 + .2)} minutes. Press play.'
    assert main.count(old_i) == 1
    main = main.replace(old_i, f'The Butler and Clara, <span id="pinfo">{info["B"]["n"]} short parts, about {info["B"]["m"]} minutes</span>. Press play.')
    sw = ('<div class="ab" role="group" aria-label="Version"><span>Version</span><button type="button" data-v="A" aria-pressed="false">A</button>'
          '<button type="button" data-v="B" aria-pressed="true" class="on">B</button></div>')
    main = main.replace('<div class="pl" id="pl"><div class="row">', '<div class="pl" id="pl">' + sw + '<div class="row">', 1)
    head = head.replace('</head>', '<style>.ab{display:flex;gap:6px;align-items:center;margin:0 0 10px;font:600 13px Inter,system-ui,sans-serif;color:var(--soft)}.ab span{margin-right:4px}'
                        '.ab button{min-width:44px;min-height:36px;border:1px solid var(--line);border-radius:999px;background:#fbfaf6;color:var(--navy);font:700 14px Inter,system-ui,sans-serif;cursor:pointer}'
                        '.ab button.on{border-color:var(--navy);background:var(--navy);color:#fff}</style></head>', 1)
    R2 = [("var CHK='XI-B1',", "var CHK='XI-B1',VER='B',"),
          ("Object.assign({chapter:CHK,held:true},p||{})", "Object.assign({chapter:CHK,held:true,version:VER},p||{})"),
          ("PB.clips.forEach(function(c,i){", "function build(){cl.innerHTML='';PB.clips.forEach(function(c,i){"),
          ("li.appendChild(b);cl.appendChild(li)});", "li.appendChild(b);cl.appendChild(li)})}build();"),
          ("mark();show(0);hl.hidden=true;",
           "mark();show(0);hl.hidden=true;\n[].forEach.call(document.querySelectorAll('.ab button'),function(b){b.onclick=function(){var v=b.getAttribute('data-v');if(v===VER)return;au.pause();VER=v;PB.clips=PB.sets[v];started=false;"
           "[].forEach.call(document.querySelectorAll('.ab button'),function(x){var on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')});"
           "document.getElementById('pinfo').textContent=PB.info[v].n+' short parts, about '+PB.info[v].m+' minutes';ci=0;au.removeAttribute('src');au.load();build();mkKey='';lastKey='';mark();show(0);go.textContent='▶ Play';ev('version_pick',{version:v})}});")]
    for x, y in R2:
        assert JS.count(x) == 1, x[:50]; JS = JS.replace(x, y)
out = head + '<body>' + hdr + main + JS
open(f'{D}/styles-baroque-1-preview.html', 'w', encoding='utf-8').write(out); print('wrote', len(out))
