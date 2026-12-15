#!/usr/bin/env python3
"""Piece analysis (15 Dec 2026): ONE generator for all piece pages, so more pieces can follow (add one dict to
pieces.py, its examples to engrave.py, its clips to scripts.py). Writes analysis/<slug>.html, HELD: robots noindex,
nofollow; no sitemap line; no link from an open page. The page meets the 'Know your piece' standard
(claude/whole-plan-2026-12-14.md): 1 who, when, where, why; 2 period and style; 3 the plan with bar numbers;
4 at the piano; 5 every term and sign. Plus the storybook audio, moving pictures, three questions, own words.
Usage: make_pages.py <engrave out dir> <site analysis/ dir>"""
import sys, os, json, html, re, shutil
EXD, SITE = sys.argv[1:3]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from pieces import PIECES
E = html.escape
CSS = r'''
@font-face{font-family:PF;src:url(../learn/pf.woff2) format('woff2');font-weight:700}
:root{--navy:#26296b;--coral:#e4572e;--bg:#fbfaf6;--line:#e2e1ec;--soft:#6d6f9c;--tint:#fff7f3}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}body{margin:0;background:var(--bg);color:var(--navy);font:17px/1.6 Inter,system-ui,sans-serif}
header{display:flex;align-items:center;gap:22px;padding:14px 24px;border-bottom:1px solid var(--line);background:#fff;flex-wrap:wrap}
.logo{font-family:PF;font-weight:700;font-size:20px;display:flex;align-items:center;gap:8px;text-decoration:none;color:inherit}
nav{display:flex;gap:18px;font-size:15px;font-weight:600;flex-wrap:wrap}nav a{color:var(--navy);text-decoration:none}
main{max-width:720px;margin:0 auto;padding:28px 20px 60px}
.kick{color:var(--coral);font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase}
h1{font-family:PF;font-size:36px;line-height:1.15;margin:6px 0 4px}
.by{font-size:15px;font-weight:600;color:var(--soft);margin:0 0 14px}
.lead{font-size:19px;margin:0 0 18px}
h2{font-family:PF;font-size:25px;line-height:1.2;margin:38px 0 8px}
h2 .n{display:inline-block;min-width:30px;height:30px;border-radius:50%;background:var(--navy);color:#fff;font:700 15px/30px Inter,system-ui,sans-serif;text-align:center;margin-right:10px;vertical-align:3px}
h3{font-size:17px;margin:18px 0 4px}
p{margin:0 0 12px}a{color:var(--navy)}
.five{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;margin:16px 0 6px;padding:0;list-style:none;counter-reset:f}
.five li{counter-increment:f;background:#fff;border:1px solid var(--line);border-radius:12px;padding:8px 8px 10px;font-size:13px;line-height:1.3;font-weight:600}
.five li a{text-decoration:none;color:inherit;display:block}.five li:before{content:counter(f);display:block;font:700 18px PF;color:var(--coral)}
@media(max-width:600px){.five{grid-template-columns:repeat(2,minmax(0,1fr))}.five li:last-child{grid-column:span 2}}
.card{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:12px 0}
.story b{color:var(--navy)}.true{border-left:3px solid var(--coral);background:var(--tint);border-radius:0 12px 12px 0;padding:12px 16px;margin:12px 0}
.feat{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:10px 0}
.feat div{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 14px}.feat b{display:block;margin-bottom:2px}
.feat span{font-size:15px;line-height:1.45;display:block}
@media(max-width:600px){.feat{grid-template-columns:1fr}}
table{border-collapse:collapse;width:100%;font-size:15px;line-height:1.45;background:#fff;border-radius:12px;overflow:hidden}
th,td{text-align:left;vertical-align:top;padding:9px 10px;border-bottom:1px solid var(--line)}th{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--soft)}
td.bars{white-space:nowrap;font-weight:700;color:var(--coral)}td.sec{font-weight:700;min-width:96px}
.plan td .s2{display:none}
@media(max-width:520px){.plan td.sec{min-width:0}.plan th:nth-child(2),.plan td:nth-child(2){display:none}.plan td .s2{display:block;font-weight:700}}
.ex{margin:14px 0;background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 14px}
.ex .sc{overflow-x:auto;-webkit-overflow-scrolling:touch}.ex img{width:100%;height:auto;display:block}.ex.narrow img{max-width:440px}
@media(max-width:600px){.ex img{width:600px;max-width:none}.ex.narrow img{width:420px}}
.ex figcaption{font-size:14.5px;line-height:1.45;margin-top:8px;display:flex;gap:10px;align-items:flex-start}
.play{flex:none;border:0;background:var(--coral);color:#fff;font:700 14px Inter,system-ui,sans-serif;border-radius:999px;padding:7px 14px;cursor:pointer}
.play[aria-pressed=true]{background:var(--navy)}
.src{font-size:12.5px;color:var(--soft);margin-top:6px}
.pl{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 16px;margin:10px 0}
.pl ol{list-style:none;margin:0;padding:0}.pl li{display:flex;align-items:center;gap:10px;padding:7px 0;border-bottom:1px solid var(--line)}.pl li:last-child{border-bottom:0}
.pl li .t{flex:1;font-weight:600}.pl li .d{font-size:13px;color:var(--soft)}
.pl li.on .t{color:var(--coral)}
.say{min-height:76px;margin-top:10px;padding:10px 12px;border-radius:12px;background:var(--bg);font-size:16.5px;line-height:1.45}
.say span{display:block;font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--soft)}
.say.c{font-family:PF;font-style:italic;font-weight:700;color:var(--coral)}.say.c span{font-family:Inter,system-ui,sans-serif;font-style:normal}
.prog{height:4px;background:var(--line);border-radius:2px;margin-top:8px;overflow:hidden}.prog i{display:block;height:100%;width:0;background:var(--coral)}
.strip{display:flex;gap:3px;margin:12px 0 4px;position:relative}
.strip div{position:relative;border-radius:8px;background:#fff;border:1.5px solid var(--navy);padding:6px 6px 5px;min-width:0;transition:background .3s,color .3s}
.strip div b{display:block;font:700 16px PF}.strip div i{display:block;font-style:normal;font-size:11.5px;line-height:1.25;color:var(--soft)}
.strip div small{position:absolute;top:-17px;left:2px;font-size:11px;font-weight:700;color:var(--coral)}
.strip div.lit{background:var(--navy);color:#fff}.strip div.lit i{color:#dcdcf0}
.strip div.ak{border-color:var(--coral)}
.rep{font-size:12.5px;color:var(--soft);margin:2px 0 8px}
.mp{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px;margin:14px 0}.mp svg{width:100%;height:auto;display:block}
.mp p{font-size:14px;color:var(--soft);margin:6px 2px 0}
.tips{display:grid;gap:10px}.tips div{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 14px}.tips b{display:block}
.terms td:first-child{font-weight:700;width:38%}
details{background:#fff;border:1px solid var(--line);border-radius:12px;margin:10px 0;padding:0 14px}
summary{cursor:pointer;font-weight:700;padding:12px 0;list-style:none}summary::-webkit-details-marker{display:none}
summary:before{content:'Q';display:inline-block;width:24px;height:24px;border-radius:50%;background:var(--coral);color:#fff;text-align:center;font:700 13px/24px Inter,system-ui,sans-serif;margin-right:8px}
details ul{margin:0 0 12px;padding-left:22px;font-size:15.5px}details p{font-size:13px;color:var(--soft);margin:0 0 6px}
.own{border:1.5px dashed var(--coral);background:var(--tint);border-radius:14px;padding:14px 16px;margin:14px 0}
.own b.h{color:var(--coral);font-size:12px;letter-spacing:.12em;text-transform:uppercase}
.own ol{margin:8px 0 0;padding-left:22px}.own li{margin:4px 0}
.rel{display:block;background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 16px;text-decoration:none;color:inherit;margin:10px 0}
.rel b{display:block}.rel span{font-size:14px;color:var(--soft)}
.note{font-size:13.5px;color:var(--soft);border-top:1px solid var(--line);padding-top:14px;margin-top:30px}
@media(max-width:520px){h1{font-size:29px}main{padding:22px 16px 50px}header{padding:12px 16px;gap:12px}}
@media print{header,.pl,.play,.mp{display:none}body{background:#fff}}
'''
LOGO = '<svg viewBox="0 0 40 24" width="34" height="20" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'

def hands_svg():
    """Bars 9-13's pattern, not its notes: the right hand runs in the middle; the left hand plays a low note, then
    crosses over to the top for a chord. Keyboard: 22 white keys."""
    W, n = 660, 22; kw = W / n; keys = ''.join(f'<rect x="{i*kw:.1f}" y="60" width="{kw-1:.1f}" height="70" rx="3" fill="#fff" stroke="#26296b" stroke-width="1"/>' for i in range(n))
    blk = ''.join(f'<rect x="{(i+1)*kw-kw*0.3:.1f}" y="60" width="{kw*0.6:.1f}" height="42" rx="2" fill="#26296b"/>' for i in range(n-1) if i % 7 not in (2, 6))
    return (f'<svg viewBox="0 0 {W} 150" role="img" aria-label="The left hand plays a low note, then crosses over the right hand to play a chord on top, while the right hand keeps running in the middle">'
            f'{keys}{blk}<text x="4" y="146" font-size="12" fill="#6d6f9c" font-family="Inter,system-ui,sans-serif">low</text><text x="{W-4}" y="146" text-anchor="end" font-size="12" fill="#6d6f9c" font-family="Inter,system-ui,sans-serif">high</text>'
            '<path id="arc" d="" fill="none" stroke="#e4572e" stroke-width="2" stroke-dasharray="5 5"/>'
            '<g id="rh"><circle r="13" fill="#e4572e"/><text y="5" text-anchor="middle" font-size="13" font-weight="700" fill="#fff" font-family="Inter,system-ui,sans-serif">R</text></g>'
            '<g id="lh"><circle r="13" fill="#26296b"/><text y="5" text-anchor="middle" font-size="13" font-weight="700" fill="#fff" font-family="Inter,system-ui,sans-serif">L</text></g></svg>')

def threefour_svg():
    """Three against four in one half-bar: twelve small steps; the right hand on steps 1, 5, 9; the left hand on 1, 4, 7, 10."""
    W = 660; x0, step = 60, 48; cells = ''.join(f'<rect class="cell" data-i="{i}" x="{x0+i*step}" y="20" width="{step-4}" height="90" rx="6" fill="#fbfaf6" stroke="#e2e1ec"/>' for i in range(12))
    rh = ''.join(f'<circle class="rn" data-i="{i}" cx="{x0+i*step+(step-4)/2}" cy="45" r="14" fill="#fff" stroke="#e4572e" stroke-width="2.5"/>' for i in (0, 4, 8))
    lh = ''.join(f'<circle class="ln" data-i="{i}" cx="{x0+i*step+(step-4)/2}" cy="88" r="14" fill="#fff" stroke="#26296b" stroke-width="2.5"/>' for i in (0, 3, 6, 9))
    lab = ('<text x="8" y="50" font-size="14" font-weight="700" fill="#e4572e" font-family="Inter,system-ui,sans-serif">R 3</text>'
           '<text x="8" y="93" font-size="14" font-weight="700" fill="#26296b" font-family="Inter,system-ui,sans-serif">L 4</text>')
    return f'<svg viewBox="0 0 {W} 125" role="img" aria-label="Half a bar cut into twelve small steps: the right hand plays on steps 1, 5 and 9; the left hand on steps 1, 4, 7 and 10">{cells}{rh}{lh}{lab}</svg>'

MOVING = {
 'hands': ('The crossing hands (bars 9-13)', hands_svg, 'The pattern, not the notes: the right hand keeps running in the middle; the left hand plays a low note, then crosses over it for a chord on top.'),
 'threefour': ('Three against four (each half-bar)', threefour_svg, 'Half a bar cut into twelve small steps. The right hand plays on steps 1, 5 and 9; the left hand on 1, 4, 7 and 10. They meet only on step 1.'),
}

JS = r'''
(function(){
var HELD=/noindex/.test((document.querySelector('meta[name=robots]')||{}).content||'');
var P=document.body.getAttribute('data-piece');
function ev(n,p){p=p||{};p.piece=P;if(HELD)p.held=true;try{pbEv(n,p)}catch(e){}}
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
/* storybook player */
var data=JSON.parse(document.getElementById('clips').textContent), base=document.getElementById('pl').getAttribute('data-base');
var au=new Audio(), cur=-1, say=document.getElementById('say'), bar=document.querySelector('#pl .prog i');
var lis=[].slice.call(document.querySelectorAll('#pl li')), btns=[].slice.call(document.querySelectorAll('#pl li button'));
function show(line){if(!line){say.className='say';say.innerHTML='<span>Press play</span>The Butler and Clara, three short parts.';return}
 if(line.who==='ex'){say.className='say';say.innerHTML='<span>Listen</span>&#9834; '+(document.querySelector('[data-ex="'+line.ex+'"] figcaption .cap')||{}).textContent;return}
 say.className='say'+(line.who==='P'?' c':'');say.innerHTML='<span>'+(line.who==='P'?'Clara':'The Butler')+'</span>'+line.text.replace(/</g,'&lt;');}
function setBtn(){btns.forEach(function(b,i){var on=i===cur&&!au.paused;b.textContent=on?'❚❚ Pause':'▶ Play';b.setAttribute('aria-pressed',on);lis[i].classList.toggle('on',i===cur)})}
function play(i){exStop();if(i===cur){if(au.paused){au.play()}else{au.pause()}setBtn();return}
 cur=i;au.src=base+data[i].f;au.play();ev('analysis_play',{clip:i+1});setBtn();}
btns.forEach(function(b,i){b.addEventListener('click',function(){play(i)})});
au.addEventListener('timeupdate',function(){if(cur<0)return;var t=au.currentTime,L=data[cur].l,ln=null;for(var k=0;k<L.length;k++){if(t>=L[k].t0&&t<L[k].t1){ln=L[k];break}}show(ln);bar.style.width=(100*t/(au.duration||1))+'%'});
au.addEventListener('ended',function(){if(cur<data.length-1){play(cur+1)}else{ev('analysis_done');cur=-1;show(null);bar.style.width='0';setBtn()}});
au.addEventListener('pause',setBtn);au.addEventListener('play',setBtn);show(null);
/* example buttons */
var xa=new Audio(), xb=null;
function exStop(){if(xb){xa.pause();xb.textContent='▶ Listen';xb.setAttribute('aria-pressed','false');xb=null}}
[].slice.call(document.querySelectorAll('.ex .play')).forEach(function(b){b.addEventListener('click',function(){
 if(xb===b){exStop();return}exStop();au.pause();xa.src=b.getAttribute('data-src');xa.play();xb=b;b.textContent='■ Stop';b.setAttribute('aria-pressed','true');ev('analysis_example',{ex:b.getAttribute('data-id')})})});
xa.addEventListener('ended',exStop);
/* the plan strip: lights each part in turn */
var st=[].slice.call(document.querySelectorAll('.strip div'));
if(st.length&&!RM){var si=0;setInterval(function(){st.forEach(function(d,i){d.classList.toggle('lit',i===si)});si=(si+1)%st.length},1400)}
/* moving pictures */
var hs=document.getElementById('mv-hands');
if(hs){var sv=hs.querySelector('svg'),rh=sv.querySelector('#rh'),lh=sv.querySelector('#lh'),arc=sv.querySelector('#arc'),kw=660/22;
 function kx(k){return k*kw+kw/2}
 var rk=[9,10,11,10,12,11,10,9],t0=null;
 function fr(ts){if(t0===null)t0=ts;var t=((ts-t0)/1000)%2.4,step=Math.floor(t/0.3);
  rh.setAttribute('transform','translate('+kx(rk[step%8])+',118)');
  var a=t/2.4,x,y;
  if(a<.25){x=kx(3);y=118}else if(a<.5){var u=(a-.25)/.25;x=kx(3)+(kx(16)-kx(3))*u;y=118-90*Math.sin(Math.PI*u)}else if(a<.75){x=kx(16);y=118}else{var v=(a-.75)/.25;x=kx(16)+(kx(3)-kx(16))*v;y=118+0*v}
  lh.setAttribute('transform','translate('+x+','+y+')');
  arc.setAttribute('d','M'+kx(3)+' 118 Q '+(kx(3)+kx(16))/2+' -62 '+kx(16)+' 118');
  if(!RM)requestAnimationFrame(fr)}
 if(RM){rh.setAttribute('transform','translate('+kx(10)+',118)');lh.setAttribute('transform','translate('+kx(16)+',118)');arc.setAttribute('d','M'+kx(3)+' 118 Q '+(kx(3)+kx(16))/2+' -62 '+kx(16)+' 118')}else requestAnimationFrame(fr)}
var tf=document.getElementById('mv-threefour');
if(tf){var cells=[].slice.call(tf.querySelectorAll('.cell')),rn=[].slice.call(tf.querySelectorAll('.rn')),ln=[].slice.call(tf.querySelectorAll('.ln'));
 function lit(s){cells.forEach(function(c,i){c.setAttribute('fill',i===s?'#e2e1ec':'#fbfaf6')});
  rn.forEach(function(c){c.setAttribute('fill',+c.getAttribute('data-i')===s?'#e4572e':'#fff')});
  ln.forEach(function(c){c.setAttribute('fill',+c.getAttribute('data-i')===s?'#26296b':'#fff')})}
 if(RM){lit(0)}else{var s=0;setInterval(function(){lit(s);s=(s+1)%12},260)}}
})();
'''

def strip_html(p):
    total = sum(n for _, n, _, _ in p['strip']); out = []
    for start, n, lab, sub in p['strip']:
        ak = ' ak' if lab == 'A' else ''
        out.append(f'<div class="{ak.strip()}" style="flex:{n} 1 0"><small>{E(start)}</small><b>{E(lab)}</b><i>{E(sub)}</i></div>')
    rep = ''
    if p['strip_repeats']:
        rep = '<p class="rep">Numbers are bar numbers. ' + ' '.join(
            f'Bars {a+1}-{b} are played twice.' for a, b in p['strip_repeats']) + '</p>'
    else: rep = '<p class="rep">Numbers are bar numbers.</p>'
    return f'<div class="strip" aria-label="The plan, part by part">{"".join(out)}</div>{rep}'

def page(p, clips):
    slug = p['slug']; held = '<meta name="robots" content="noindex, nofollow">'
    exs = ''
    for k, cap in p['examples']:
        narrow = ' narrow' if k.endswith('ex2') else ''
        exs += (f'<figure class="ex{narrow}" data-ex="{k}"><div class="sc"><img src="media/{slug}/{k}.svg" alt="Music example: {E(cap)}" loading="lazy"></div>'
                f'<figcaption><button class="play" type="button" data-id="{k}" data-src="media/{slug}/{k}.mp3" aria-pressed="false">▶ Listen</button>'
                f'<span class="cap">{E(cap)}</span></figcaption></figure>')
    plan_rows = ''.join(f'<tr><td class="bars">{E(b)}</td><td class="sec">{E(s)}</td><td><span class="s2">{E(s)}</span>{E(w)}</td></tr>' for b, s, w in p['plan'])
    mov = ''.join(f'<figure class="mp" id="mv-{m}"><h3 style="margin:2px 4px 8px">{E(MOVING[m][0])}</h3>{MOVING[m][1]()}<p>{E(MOVING[m][2])}</p></figure>' for m in p['moving'])
    story = ''.join((f'<p class="true">{t}</p>' if t.startswith('<b>The true story') else f'<p>{t}</p>') for t in p['story'])
    feats = ''.join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in p['style'])
    tips = ''.join(f'<div><b>{E(a)}</b>{b}</div>' for a, b in p['piano'])
    terms = ''.join(f'<tr><td>{E(a)}</td><td>{E(b)}</td></tr>' for a, b in p['terms'])
    qs = ''.join(f'<details><summary>{E(q)}</summary><p>Answer outline: say it in your own words, in about a minute.</p><ul>{"".join("<li>"+E(x)+"</li>" for x in a)}</ul></details>' for q, a in p['questions'])
    rel = ''
    if p['related']:
        h, t, s = p['related']; rel = f'<h2>Listen next</h2><a class="rel" href="{h}"><b>{E(t)}</b><span>{E(s)}</span></a>'
    plist = ''.join(f'<li><button class="play" type="button" aria-pressed="false">▶ Play</button><span class="t">{i+1}. {E(c["t"])}</span><span class="d">{c["s"]//60}:{c["s"]%60:02d}</span></li>' for i, c in enumerate(clips))
    secs = sum(c['s'] for c in clips)
    cj = json.dumps([{'f': c['f'], 'l': c['l']} for c in clips], ensure_ascii=False).replace('</', '<\\/')
    period_word = {'Baroque': 'the Baroque', 'Classical': 'the Classical period', 'Romantic': 'the Romantic period'}[p['period']]
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8">{held}<!-- held sample of Piece analysis (15 Dec 2026, Director's note 16:55): not linked, not in the sitemap --><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(p['title'])} | Piano Butler</title>
<meta name="description" content="{E(p['desc'])}"><link rel="canonical" href="https://thepianobutler.com/analysis/{slug}.html">
<meta property="og:title" content="{E(p['title'])}"><meta property="og:description" content="{E(p['desc'])}"><meta property="og:type" content="article"><meta property="og:site_name" content="Piano Butler">
<style>{CSS}</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){{try{{gtag('event',n,p||{{}})}}catch(e){{}}}}</script>
</head><body data-piece="{slug}">
<header><a class="logo" href="/">{LOGO}Piano Butler</a><nav><a href="/">Find pieces</a><a href="/learn/index.html">Learn</a><a href="/practise.html">Practise</a><a href="/printables.html">Print</a></nav></header>
<main>
<div class="kick">Piece analysis · {E(p['period'])}</div>
<h1>{E(p['h1'])}</h1><p class="by">{E(p['by'])} ({E(p['dates'])}) · analysis, background and how to play it</p>
<p class="lead">{E(p['lead'])}</p>
<ol class="five" aria-label="Know your piece in five points"><li><a href="#who">Who, when, why</a></li><li><a href="#style">Period and style</a></li><li><a href="#plan">The plan</a></li><li><a href="#piano">At the piano</a></li><li><a href="#terms">Every term and sign</a></li></ol>

<h2>Listen first</h2>
<p style="color:var(--soft);font-size:15px;margin:0 0 4px">The Butler and Clara, three short parts, about {round(secs/60)} minutes.</p>
<div class="pl" id="pl" data-base="media/{slug}/"><ol>{plist}</ol><div class="say" id="say" aria-live="polite"></div><div class="prog"><i></i></div></div>
<script type="application/json" id="clips">{cj}</script>

<h2 id="who"><span class="n">1</span>Who, when, where and why</h2>
<div class="story">{story}</div>

<h2 id="style"><span class="n">2</span>The period and what you can hear</h2>
<p>{E(p['composer'])}’s piece belongs to {period_word}. Listen for:</p>
<div class="feat">{feats}</div>

<h2 id="plan"><span class="n">3</span>The plan, with bar numbers</h2>
<p>{E(p['plan_intro'])}</p>
{strip_html(p)}
<table class="plan"><thead><tr><th>Bars</th><th>Part</th><th>What happens</th></tr></thead><tbody>{plan_rows}</tbody></table>
{exs}
{mov}

<h2 id="piano"><span class="n">4</span>At the piano, and why</h2>
<div class="tips">{tips}</div>

<h2 id="terms"><span class="n">5</span>Every term and sign in the piece</h2>
<table class="terms"><thead><tr><th>On the page</th><th>What it means</th></tr></thead><tbody>{terms}</tbody></table>

<h2>Three questions you may be asked</h2>
{qs}

<div class="own"><b class="h">Explain it in your own words</b><p style="margin:6px 0 0">Out loud, in about a minute, without reading:</p>
<ol><li>Who wrote it, when, where, and one true story about it.</li><li>The period, and two or three things you can hear that belong to it.</li><li>The plan: the parts and the bars where they begin.</li><li>How you play it, and why: touch, tempo, pedal, loud and soft, ornaments.</li><li>Every term and sign on your page, in plain words.</li></ol></div>
{rel}
<p class="note">Music examples engraved by Piano Butler from the public-domain score: {E(p['edition'])}. Facts are checked against the sources listed for this page; nothing is guessed. Bar numbers follow that score.</p>
</main>
<script>{JS}</script>
</body></html>
'''

for p in PIECES:
    d = f'{SITE}/media/{p["slug"]}'; os.makedirs(d, exist_ok=True)
    for k, _ in p['examples']: shutil.copy(f'{EXD}/{k}.svg', f'{d}/{k}.svg')
    clips = json.load(open(f'{d}/clips.json'))
    open(f'{SITE}/{p["slug"]}.html', 'w').write(page(p, clips))
    print(p['slug'], 'ok')
