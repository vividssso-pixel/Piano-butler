#!/usr/bin/env python3
"""Writes learn/characters-preview.html (HELD: noindex, nofollow; not linked; not in the sitemap).
Characters design, Director's note 15 Dec 2026 16:57. Every real person's line on the page is his own words (SOURCES.md,
keys in brackets below); the instruments' lines are made up, their facts sourced; the examiner states no facts.
Usage: make-page.py <clip json (build_clip.py)> <draw-bach.svg> <draw-harpsichord.svg> <out html> <mp3 md5 8>"""
import sys, json, html, re
JS, SB, SH, OUT, V = sys.argv[1:6]
clip = json.load(open(JS))
SHOWN = {'An honest guide, by which lovers of the keyboard are shown a clear way, above all, to arrive at a singing style of playing.': 'An honest guide, by which lovers of the keyboard … are shown a clear way … above all, to arrive at a singing style of playing.'}
LINES = [{'t0': l['t0'], 't1': l['t1'], 'w': l['who'], 'x': SHOWN.get(l.get('text', ''), l.get('text', ''))} for l in clip['lines'] ]
def svg(p): return re.sub(r'<!--.*?-->', '', open(p).read()).strip()
WHO = {'B': 'The Butler', 'P': 'Clara', 'J': 'Mr Bach', 'piano': 'Listen', 'knock': 'Knock, knock', 'pause': 'Silence'}

# (name, role, how they speak, [(kind, text, source)], prop) ; kind: own = his own words, made = made-up line, ask = examiner
GUESTS = [
 ('Johann Sebastian Bach', 'Composer guest · Baroque',
  'Formal and exact. Introduces himself with his title. Says only what he wrote: title pages, his table of ornaments. Asked anything else, he says nothing, and the Butler explains why.',
  [('own', 'Johann Sebastian Bach. Kapellmeister to the Prince of Anhalt-Köthen.', 'his signature on the Inventions, 1723 [J1]'),
   ('own', 'An honest guide, by which lovers of the keyboard … are shown a clear way … above all, to arrive at a singing style of playing.', 'title page of the Inventions, 1723 [J2]')],
  'The little keyboard book he began for his son Friedemann in 1720'),
 ('Carl Philipp Emanuel Bach', 'Composer guest · J. S. Bach’s son',
  'A teacher with rules, and the book to prove them. Clara tests him with “always?”; the running joke from Baroque 1 (“He did say always”).',
  [('own', 'A musician cannot move others unless he is moved himself.', 'his book, 1753, ch. 3 §13 [C1]'),
   ('own', 'The trill always begins on the note above.', 'his book, 1753, ch. 2 §5 [C2]')],
  'His book, the Essay on the True Art of Playing Keyboard Instruments (Berlin 1753)'),
 ('Wolfgang Amadeus Mozart', 'Composer guest · Classical',
  'Quick and excited, like his letters home. Reads from a letter to his father; the Butler and Clara react.',
  [('own', 'However I touch the keys, the tone is always even.', 'letter to his father, Augsburg, October 1777 [M1]'),
   ('own', 'Without escapement it is not possible that a pianoforte should not jangle or ring on.', 'the same letter [M2]')],
  'His letter to his father about Stein’s pianos'),
 ('Ludwig van Beethoven', 'Composer guest · Classical to Romantic',
  'Strong opinions about pianos and how they are played. Short, firm sentences from his letters.',
  [('own', 'One can sing on the piano too, as soon as one can only feel. I hope the time will come when the harp and the piano will be two completely different instruments.', 'letter to the piano maker Streicher, 1796 [L1]')],
  'His letter to the piano maker Andreas Streicher'),
 ('Frédéric Chopin', 'Composer guest · Romantic',
  'Few words, each one chosen. Speaks in the short notes of his unfinished piano method.',
  [('own', 'As many sounds as there are fingers.', 'his sketch for a piano method [F1]'),
   ('own', 'The wrist: breathing in the voice.', 'the same sketch [F2]')],
  'His unfinished sketch for a piano method (now in the Morgan Library, New York)'),
 ('Claude Debussy', 'Composer guest · Modern',
  'Playful and a little contrary. Leaves things out on purpose and lets you find them.',
  [('own', 'The present Études have no fingering, deliberately.', 'preface to his Études (written 1915, printed 1916) [D1]'),
   ('own', 'Let us find our own fingerings!', 'the same preface [D2]')],
  'A Prélude with its title printed at the end'),
]
OTHERS = [
 ('The Harpsichord', 'Instrument · Bach’s time',
  'Grand, proud and a little deaf to criticism. However hard you press, it answers at the same loudness, and is quite pleased about it.',
  [('made', 'Press me gently, press me hard: I pluck just the same. My quill does the plucking.', 'facts: a quill plucks the string; no change of loudness from the finger [H1, H2]')],
  'A quill'),
 ('The Clavichord', 'Instrument · the quiet one',
  'Speaks in a whisper. Everyone has to lean in.',
  [('made', 'Psst. My little brass tangent presses the string and stays there while you hold the key. Lean closer. I am very quiet.', 'facts: the tangent presses up and stays; very quiet [K1, K2]')],
  'A brass tangent'),
 ('The Fortepiano', 'Instrument · the new one',
  'Young, eager, showing off soft and loud at every chance. Proud of its name.',
  [('made', 'Soft or loud: you choose! My hammer strikes the string and falls straight back. My name says it: soft and loud.', 'facts: hammer strikes and falls back; soft to loud from the finger; the 1711 name [P1, P2]')],
  'A small hammer'),
 ('Johann Adolph Scheibe', 'The critic · 1737',
  'Reads his printed words aloud, exactly, and nothing more. The story around them is told by the Butler; no joke is made at his expense (the fun rule’s limit).',
  [('own', 'This great man would be the admiration of whole nations if he had more pleasantness, and if he did not take the natural away from his pieces by a bombastic and confused style.', 'his magazine, 14 May 1737, about Bach [S1]')],
  'His magazine, Der critische Musicus, no. 6'),
 ('The Examiner', 'Asks the questions · made up',
  'Polite and unhurried; one question at a time; waits for the answer. Never names an exam or an exam board, and states no facts: only questions.',
  [('ask', 'Tell me about the ornaments in your Baroque piece. How do you play them, and where did you find out?', 'from Baroque 1’s “An examiner might ask”')],
  'A question card'),
]
def card(g):
    name, role, how, lines, prop = g
    q = ''.join(f'<blockquote class="{k}"><span>{"Own words, translated" if k == "own" else "Made-up line · facts sourced" if k == "made" else "Question"}</span>“{html.escape(t)}”<cite>{html.escape(src)}</cite></blockquote>' for k, t, src in lines)
    return (f'<article class="cast"><h3>{html.escape(name)}</h3><p class="role">{html.escape(role)}</p>'
            f'<p class="how"><b>How they speak.</b> {html.escape(how)}</p>{q}<p class="prop"><b>Prop.</b> {html.escape(prop)}</p></article>')

head = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><!-- HELD preview: the characters design (15 Dec 2026, Director's note 16:57): not linked, not in the sitemap --><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Who comes to visit: the characters | Learn | Piano Butler</title>
<style>
@font-face{font-family:PF;src:url(pf.woff2) format('woff2');font-weight:700}
:root{--navy:#26296b;--coral:#e4572e;--bg:#fbfaf6;--line:#e2e1ec;--soft:#6d6f9c}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--navy);font:17px/1.6 Inter,system-ui,sans-serif}
header{display:flex;align-items:center;gap:22px;padding:14px 24px;border-bottom:1px solid var(--line);background:#fff;flex-wrap:wrap}
.logo{font-family:PF;font-weight:700;font-size:20px;display:flex;align-items:center;gap:8px}
nav{display:flex;gap:18px;font-size:15px;font-weight:600}nav a{color:var(--navy);text-decoration:none}nav a.on{color:var(--coral)}
main{max-width:720px;margin:0 auto;padding:28px 20px 60px}
.kick{color:var(--coral);font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase}
h1{font-family:PF;font-size:38px;line-height:1.15;margin:6px 0 10px}
h2{font-family:PF;font-size:25px;margin:34px 0 8px}
.lead{font-size:19px;margin:0 0 14px}
.held{display:block;background:#f3f2f8;border-radius:12px;padding:12px 16px;margin:16px 0;font-size:15px;font-weight:600}
.rules{margin:0;padding-left:20px}.rules li{margin:4px 0}
.pl{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 16px}
.pl .row{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.go{background:var(--coral);color:#fff;border:0;border-radius:999px;padding:10px 20px;font:700 16px Inter,system-ui,sans-serif;cursor:pointer}
.tm{color:var(--soft);font-size:14px;font-variant-numeric:tabular-nums}
.sc{list-style:none;margin:12px 0 0;padding:0}
.sc li{padding:7px 10px;border-radius:8px;margin:2px 0;line-height:1.45;cursor:pointer}
.sc li span{display:block;font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--soft)}
.sc li.J{border-left:3px solid var(--navy)}
.sc li.J q{font-family:PF;font-style:italic}
.sc li.fx{color:var(--soft);font-style:italic}
.sc li.on{background:#fbe3da}
.draw{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.draw figure{margin:0;background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 10px 12px}
.draw svg{width:100%;height:auto;display:block}
.draw figcaption{font-size:14px;color:var(--soft);text-align:center;margin-top:4px}
.draw figcaption b{display:block;color:var(--navy);font-family:PF;font-size:18px}
.cast{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 18px;margin:12px 0}
.cast h3{font-family:PF;font-size:21px;margin:0}
.role{margin:0 0 6px;font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--coral)}
.how,.prop{margin:6px 0;font-size:16px}
blockquote{margin:10px 0;padding:8px 12px;border-left:3px solid var(--navy);background:#fbfaf6;border-radius:0 10px 10px 0;font-family:PF;font-style:italic;font-size:18px;line-height:1.4}
blockquote.made{border-left-color:var(--coral)}blockquote.ask{border-left-color:var(--soft)}
blockquote span{display:block;font:800 10.5px Inter,system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);font-style:normal}
blockquote cite{display:block;font:500 13px Inter,system-ui,sans-serif;font-style:normal;color:var(--soft);margin-top:4px}
.note{font-size:14px;color:var(--soft);border-top:1px solid var(--line);padding-top:14px;margin-top:26px}
@media(max-width:520px){h1{font-size:31px}.draw{grid-template-columns:1fr}blockquote{font-size:17px}}
</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){p=p||{};p.page='characters';p.held=/noindex/.test((document.querySelector('meta[name=robots]')||{}).content||'');try{gtag('event',n,p)}catch(e){}}</script>
</head><body>
<header><a class="logo" href="/" style="text-decoration:none;color:inherit"><svg viewBox="0 0 40 24" width="34" height="20"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>Piano Butler</a>
<nav><a href="/">Find pieces</a><a class="on" href="index.html">Learn</a><a href="/practise.html">Practise</a><a href="/printables.html">Print</a></nav></header>
<main>'''
body = f'''<div class="kick">Learn · Characters · a design for your look</div>
<h1>Who comes to visit</h1>
<p class="lead">Guests who drop in on the Butler and Clara: six composers, three instruments, a critic and an examiner. The composers bring their own words, and only their own words.</p>
<p class="held">Held: not public, not linked. The Butler, Clara, the King, the Queen, the turtle and the bird stay first; these guests visit now and then.</p>
<h2>The house rules for guests</h2>
<ol class="rules"><li><b>A real person says only what he wrote</b>: letters, prefaces, his own books. Translated, and named as such. Every line has a source.</li><li><b>Asked anything else, he says nothing.</b> The Butler explains. That silence is the running joke.</li><li><b>Instruments may talk</b>, because they are not people, but every fact they state is checked.</li><li><b>No joke at anyone’s expense</b>, the critic included.</li></ol>
<h2>Listen: Mr Bach visits</h2>
<p style="margin:0 0 10px;color:var(--soft);font-size:15px">The Butler, Clara and Mr Bach, under a minute. Mr Bach’s two lines are his own, from 1723, translated.</p>
<div class="pl"><div class="row"><button class="go" id="go" aria-label="Play">▶ Play</button><span class="tm" id="tm">0:00 / 0:{round(clip['sec']):02d}</span></div>
<ol class="sc" id="sc">{''.join(f'<li class="{"J" if l["w"] == "J" else "fx" if l["w"] in ("piano", "knock", "pause") else ""}" data-t="{l["t0"]}"><span>{WHO[l["w"]]}</span>{"<q>" + html.escape(l["x"]) + "</q>" if l["w"] == "J" else html.escape(l["x"]) if l["x"] else ("Invention No. 1, bar 1 ♪" if l["w"] == "piano" else "Three knocks at the door.")}</li>' for l in LINES)}</ol>
<audio id="au" preload="none" src="characters/mr-bach-visits.mp3?v={V}"></audio></div>
<h2>Two drawings in the house style</h2>
<div class="draw"><figure>{svg(SB)}<figcaption><b>Mr Bach</b>A cameo, like the Butler’s portrait. With his little book for Friedemann.</figcaption></figure><figure>{svg(SH)}<figcaption><b>The Harpsichord</b>The instrument with a face. With a quill: a tiny piece of one, inside, plucks each string.</figcaption></figure></div>
<h2>The cast</h2>
<p style="margin:0 0 6px;color:var(--soft);font-size:15px">For each: how they speak, a line, and one prop. Navy bar: their own words. Coral bar: a made-up line, facts checked.</p>
{''.join(card(g) for g in GUESTS)}
<h2 style="font-size:21px">Also visiting</h2>
{''.join(card(g) for g in OTHERS)}
<p class="note">Every line’s source is listed in the design’s notes (<code>_workspace/characters-1215/SOURCES.md</code>). Original drawings, not copies of any portrait. By Clara Sohyun Park.</p>
</main>'''
script = '''<script>(function(){var au=document.getElementById('au'),go=document.getElementById('go'),tm=document.getElementById('tm'),li=[].slice.call(document.querySelectorAll('#sc li')),started=false,last=-1;
function fmt(t){t=Math.max(0,Math.floor(t));return Math.floor(t/60)+':'+('0'+t%60).slice(-2)}
function show(t){var j=-1;li.forEach(function(e,k){if(+e.dataset.t<=t+0.05)j=k});if(j!==last){li.forEach(function(e,k){e.classList.toggle('on',k===j)});last=j}tm.textContent=fmt(t)+' / '+fmt(au.duration||%DUR%)}
function loop(){if(!au.paused){show(au.currentTime);requestAnimationFrame(loop)}}
au.addEventListener('play',function(){requestAnimationFrame(loop);go.textContent='❚❚ Pause';go.setAttribute('aria-label','Pause');if(!started){started=true;pbEv('chapter_play',{clip:'mr-bach-visits'})}});
au.addEventListener('pause',function(){go.textContent='▶ Play';go.setAttribute('aria-label','Play')});
au.addEventListener('ended',function(){go.textContent='▶ Play again';show(0);pbEv('chapter_done',{clip:'mr-bach-visits'})});
au.addEventListener('timeupdate',function(){show(au.currentTime)});
go.onclick=function(){if(au.paused)au.play().catch(function(){});else au.pause()};
li.forEach(function(e){e.onclick=function(){au.currentTime=+e.dataset.t;au.play().catch(function(){})}});})();</script></body></html>'''.replace('%DUR%', str(clip['sec']))
open(OUT, 'w').write(head + body + script)
print(OUT, len(head + body + script), 'bytes')
