#!/usr/bin/env python3
"""Builds learn/p1-player-preview.html: the SAMPLE of the new lesson screen for chapter 1 (Library, 23 Dec 2026).
HELD: noindex, not linked, not in the sitemap. It reuses the open page learn/p1.html for the head, the shared header,
the chapter's card and title, the print links and the next link; the page's own words are not changed, only the order:
  1 the screen (Read & listen) at the top   2 The idea (the Handbook's REMEMBER line, p. 22)
  3 Drill, with the result on the page       4 Print it, next.
Run from the repo root:  python3 _workspace/learn-screen-1223/build_sample.py
"""
import io, re, sys, os
root = sys.argv[1] if len(sys.argv) > 1 else '.'
src = io.open(os.path.join(root, 'learn/p1.html'), encoding='utf8').read()

def grab(a, b, start=0):
    i = src.index(a, start); j = src.index(b, i)
    return src[i:j + len(b)]

header = grab('<header class="pbh">', '</header>')
hd = grab('<div class="hd">', '</h1></div></div>')
prt = grab('<div class="prt">', '</div>', src.index('Print it'))
note = grab('<p class="note">', '</p>')
css1 = re.findall(r'<style[^>]*>(.*?)</style>', src, re.S)
mini_css = css1[1][css1[1].index('.hd{'):css1[1].index('.prt{')]
prt_css = css1[1][css1[1].index('.prt{'):]
assert 'Find any C in two seconds' in hd and 'hb-p1.pdf' in prt and 'wb-p1.pdf' in prt

ORIG = "The black keys sit in twos and threes, and the white key just left of every two is C."
assert ORIG in src.replace('<b>', '').replace('</b>', ''), 'the Butler line must be the open page\'s own words'
HOOK = ORIG.replace(', and the white', '. The white')   # the same words as two short sentences (about 12 words a sentence)
IDEA = "Two black keys: start on C. Three black keys: start on F. Then walk on."   # Handbook p. 22, REMEMBER box

css = r'''
@font-face{font-family:PF;src:url(pf.woff2) format('woff2');font-weight:700}
:root{--navy:#26296b;--coral:#e4572e;--bg:#fbfaf6;--line:#e2e1ec;--soft:#6d6f9c;--ok:#2e8a6e}
*{box-sizing:border-box}[hidden]{display:none!important}
body{margin:0;background:var(--bg);color:var(--navy);font:17px/1.65 Inter,system-ui,sans-serif}
main{max-width:680px;margin:0 auto;padding:28px 20px 72px}
section{margin:0 0 48px}
.kick{color:var(--coral);font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase}
h1{font-family:PF;font-size:38px;line-height:1.15;margin:6px 0 10px}
p{margin:0}p+p{margin-top:12px}
.lab{display:flex;align-items:center;gap:10px;margin:0 0 14px}
.lab:before{content:"";flex:none;width:10px;height:10px;border-radius:50%;background:var(--coral)}
.lab h2{font-family:PF;font-size:26px;line-height:1.2;margin:0}
.def p{font-size:19px;line-height:1.55}
.cb{background:#fff;border-left:4px solid var(--coral);border-radius:0 12px 12px 0;padding:16px 18px}
.nb{background:#fff;border:2px solid var(--navy);border-radius:14px;padding:22px 20px 20px}
#listen{margin:14px 0 40px}
.scrbox{position:relative;border:1px solid var(--line);border-radius:14px;background:#fff;overflow:hidden}
.scrbox .ph{position:absolute;left:0;top:0;width:100%;aspect-ratio:2/1;display:flex;align-items:center;justify-content:center}
.scrbox .ph img{width:89.77%;height:auto}
.player{position:relative;display:block;width:100%;border:0;background:#fff;height:calc((100vw - 34px)/2 + 246px)}
@media(max-width:374px){.player{height:calc((100vw - 34px)/2 + 244px)}}
@media(min-width:521px){.player{height:calc((100vw - 42px)/2 + 246px)}}
@media(min-width:602px){.player{height:calc((min(680px,100vw) - 42px)/2 + 228px)}}
.scr-wait .player{visibility:hidden}
.nb{position:relative}
.drill{display:block;width:100%;height:440px;border:0;border-radius:10px;background:var(--bg);margin-top:14px}
.drill.off{position:absolute;left:0;top:0;visibility:hidden;margin:0}
.wait{margin-top:14px;padding:26px 0;text-align:center;color:var(--soft);font-size:15px}
.go{display:flex;align-items:center;justify-content:center;width:100%;min-height:52px;margin-top:14px;padding:0 20px;border:0;border-radius:999px;background:var(--coral);color:#fff;font:700 17px/1.2 Inter,system-ui,sans-serif;text-decoration:none;cursor:pointer}
.res{margin-top:16px;border-top:1px solid var(--line);padding-top:16px}
.res .rs{font-size:19px;line-height:1.4;font-weight:700}.res.ok .rs{color:var(--ok)}.res.ok .rs:before{content:"\2713\00a0"}
.res .rh{font-size:16px;margin-top:10px}
.rb{display:grid;gap:8px;margin:10px 0 0}
.rb button{min-height:48px;text-align:left;padding:8px 14px;border:1.5px solid var(--line);border-radius:12px;background:#fff;color:var(--navy);font:600 16px/1.3 Inter,system-ui,sans-serif;cursor:pointer}
.rb button span{color:var(--coral);margin-right:6px}
.lk{display:block;margin:10px auto 0;min-height:44px;padding:0 14px;background:none;border:0;color:var(--navy);font:600 15px Inter,system-ui,sans-serif;text-decoration:underline;cursor:pointer}
.note{font-size:14px;color:var(--soft);border-top:1px solid var(--line);padding-top:14px;margin-top:22px}
.nx{display:flex;align-items:center;justify-content:space-between;gap:10px;min-height:52px;margin-top:18px;padding:0 18px;border:1.5px solid var(--line);border-radius:14px;background:#fff;color:var(--navy);font-weight:700;text-decoration:none}
.nx small{display:block;font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--soft)}
.all{display:inline-flex;align-items:center;min-height:44px;margin-top:8px;color:var(--navy);font-size:15px}
.ft{margin:0}
#pgov{position:fixed;inset:0;z-index:1000;background:var(--bg);display:none;flex-direction:column}
#pgov.on{display:flex}
#pgov .bar{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:8px 12px 8px 16px;border-bottom:1px solid var(--line);background:#fff;font-weight:700}
#pgov .x{min-height:44px;min-width:84px;border-radius:999px;border:0;background:#eef0f8;color:var(--navy);font:700 15px Inter,system-ui,sans-serif;cursor:pointer}
#pgov .pp{flex:1;overflow:auto;-webkit-overflow-scrolling:touch;padding:10px;display:grid;gap:10px;justify-items:center;align-content:start}
#pgov img{display:block;width:100%;max-width:900px;height:auto;background:#fff;box-shadow:0 2px 10px rgba(20,22,60,.12)}
:focus-visible{outline:3px solid var(--navy);outline-offset:2px}
@media(max-height:480px) and (orientation:landscape){main{padding-top:10px}.hd .mini{display:none}h1{font-size:26px;margin:2px 0 6px}#listen{margin-top:8px}}
@media(max-width:520px){h1{font-size:30px}main{padding:20px 16px 60px}section{margin-bottom:40px}.lab h2{font-size:23px}.nb{padding:16px 14px 16px}.def p{font-size:18px}}
@media(max-width:340px){h1{font-size:27px}}
'''.strip()

html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><!-- HELD sample of the lesson screen for chapter 1 (23 Dec 2026); built by _workspace/learn-screen-1223/build_sample.py; not linked, not in the sitemap --><link rel="canonical" href="https://thepianobutler.com/learn/p1.html"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Find any C in two seconds | Piano Butler</title>
<script>/* the screen is drawn by lesson-screen.js; if that file does not arrive, the reader shows as it always did */document.documentElement.classList.add('scr-wait');setTimeout(function(){{var r=document.documentElement,f=document.getElementById('rl');if(!r.classList.contains('scr-wait'))return;r.classList.remove('scr-wait');if(!window.pbLessonScreen&&f){{f.style.height='900px';addEventListener('message',function(e){{var d=e.data||{{}};if(d.pb==='read-h'&&e.source===f.contentWindow)f.style.height=Math.max(500,d.h+2)+'px'}})}}}},6000);</script>
<style>
{css}
{mini_css}{prt_css}
</style><script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){{p=p||{{}};try{{if(/noindex/.test((document.querySelector('meta[name=robots]')||{{}}).content||''))p.held=true;p.page='p1-player';gtag('event',n,p)}}catch(e){{}}}}</script><link rel="stylesheet" href="/lib/pb-header.css?v=1223b">
</head><body>
{header}
<main>{hd}
<section id="listen"><div class="scrbox"><div class="ph" aria-hidden="true"><img src="scr/P1-b.webp" alt="" width="1263" height="319"></div><iframe id="rl" class="player" src="../books/read/index-preview.html?embed=1#P1" title="Listen and watch: The keyboard"></iframe></div></section>
<section id="idea"><div class="lab"><h2>The idea</h2></div><div class="cb def"><p>{IDEA}</p></div></section>
<section id="drill"><div class="lab"><h2>Drill</h2></div><div class="nb"><p>Ten quick questions. Right here, no new page.</p><p class="wait" id="drwait">Getting the questions…</p><iframe id="dr" class="drill off" title="Drill: name the white key" data-src="../drills.html?drill=note-names&amp;tab=drill&amp;level=1"></iframe><div class="res" id="drres" hidden></div></div></section>
<section id="print"><div class="lab"><h2>Print it</h2></div>{prt}{note}</section>
<nav class="ft" aria-label="More lessons"><a class="nx" href="p2.html"><span><small>Next</small>Middle C and the octave</span><span aria-hidden="true">›</span></a><a class="all" href="index.html">All lessons</a></nav>
</main>
<script>window.PB_LESSON={{key:'P1',hook:{HOOK!r},pass:8,next:{{href:'p2.html',title:'Middle C and the octave'}},again:[{{n:2,t:'Twos and threes'}},{{n:3,t:'Seven letters, round and round'}}]}};</script>
<script src="lesson-screen.js?v=1223c"></script>
</body></html>
'''
out = os.path.join(root, 'learn/p1-player-preview.html')
io.open(out, 'w', encoding='utf8').write(html)
print('wrote', out, len(html))
