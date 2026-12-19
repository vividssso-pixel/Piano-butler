#!/usr/bin/env python3
"""clips.json + the two mp3s -> sample.html, one file that opens anywhere: a button to play, the words as text, the line being said lit."""
import json, base64, html, os
D = os.path.dirname(os.path.abspath(__file__)); C = json.load(open(D + '/clips.json')); N = dict(Q='Queen', K='King', B='Butler', M='♪'); e = html.escape
def mus(l):
    b = sorted({n[1] for n in l['notes']}); h = {'R': 'right hand', 'L': 'left hand', 'RL': 'both hands'}[l['hands']]
    return ('the start' if b[0] == 0 else f'bar {b[0]}' if len(b) == 1 else f'bars {b[0]}–{b[-1]}') + ', ' + h
S = ''.join(f'<section><h2>{e(c["t"])}</h2><button type="button">▶ Listen ({round(c["sec"])} s)</button><audio preload="auto" src="data:audio/mpeg;base64,{base64.b64encode(open(D + "/" + c["id"] + ".mp3", "rb").read()).decode()}"></audio><ol>'
 + ''.join(f'<li class="{l["who"]}" data-a="{l["t0"]}" data-z="{l["t1"]}"><b>{N[l["who"]]}</b><span>{e(l.get("text") or mus(l))}</span></li>' for l in c['lines']) + '</ol></section>' for c in C)
open(D + '/sample.html', 'w').write('''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>Für Elise: the King and the Queen (sample)</title>
<style>body{margin:0;background:#fff;color:#26296b;font:17px/1.5 Inter,system-ui,sans-serif}main{max-width:640px;margin:0 auto;padding:24px 20px 60px}h1,h2{font-family:"Playfair Display",Georgia,serif;line-height:1.15;margin:0}h1{font-size:30px}h2{font-size:23px;margin:34px 0 12px}
button{background:#c0431f;color:#fff;border:0;border-radius:999px;font:800 16px Inter,system-ui,sans-serif;padding:12px 22px;cursor:pointer}ol{list-style:none;margin:14px 0 0;padding:0}li{display:grid;grid-template-columns:72px 1fr;gap:10px;padding:5px 10px;border-left:4px solid transparent}li b{font-size:14px;line-height:1.9;color:#6d6f9c}li.M span{color:#6d6f9c;font-style:italic}li.on{border-left-color:#e4572e;background:#fffaf2}</style></head>
<body><main><h1>Für Elise: the King and the Queen</h1>''' + S + '''</main><script>document.querySelectorAll('section').forEach(s=>{const a=s.querySelector('audio'),b=s.querySelector('button'),L=[...s.querySelectorAll('li')],t0=b.textContent;
const f=()=>{L.forEach(l=>l.classList.toggle('on',!a.paused&&a.currentTime>=+l.dataset.a&&a.currentTime<+l.dataset.z));if(!a.paused)requestAnimationFrame(f)};
b.onclick=()=>{if(a.paused){document.querySelectorAll('audio').forEach(x=>x.pause());a.currentTime=0;a.play()}else a.pause()};a.onplay=()=>{b.textContent='■ Stop';f()};a.onpause=a.onended=()=>{b.textContent=t0;f()}})</script></body></html>''')
