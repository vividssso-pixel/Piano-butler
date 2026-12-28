#!/usr/bin/env python3
"""Builds the 25 Learn chapter pages on the lesson screen (Library, 23-27 Dec 2026): learn/<chapter>.html.
Since 27 Dec 2026 (her "새 화면으로 바꿔줘. 공개는 바뀐 거 보고") this writes the REAL pages. It never opens anything: the
robots line is copied from the page as it stands in learn/ (held stays held, opened stays opened), and learn-go-public-1204.py
is still what opens them. The pages as they were before the switch are in open-pages-1227/ beside this file: they are the
source for the title, the description and share tags, the shared header, the chapter's card, the print links and the parents
line. learn/<chapter>-player-preview.html only sends an old link on to the page.
Order of a page:
  1 the screen (Read & listen) at the top   2 The idea (the Handbook's REMEMBER line)
  3 Drill, with the result on the page       4 Print it, next.
What differs from chapter to chapter is in chapters.json beside this file (the Butler's line, the idea, the pictures'
boxes, the parts to hear again, the next chapter; "h1", "drill" and "desc" replace the old page's own).
Run from the repo root:  python3 _workspace/learn-screen-1223/build_sample.py [p1 p2 ...]   (no name: every chapter)
"""
import io, re, sys, os, json, html as H
here = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if not a.startswith('--')]
root = '.'
for a in sys.argv[1:]:
    if a.startswith('--root='): root = a[7:]
CHAP = json.load(io.open(os.path.join(here, 'chapters.json'), encoding='utf8'))
DRILLS = json.load(io.open(os.path.join(here, 'drills.json'), encoding='utf8'))
STAMP = '1229b'

CSS = r'''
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
.scrbox .ph{position:absolute;left:0;top:0;width:100%;aspect-ratio:2/1;overflow:hidden}
.scrbox .ph img{position:absolute;height:auto;max-width:none}
.player{position:relative;display:block;width:100%;border:0;background:#fff;height:calc((100vw - 34px)/2 + 244px)}
@media(max-width:374px){.player{height:calc((100vw - 34px)/2 + 242px)}}
@media(min-width:521px){.player{height:calc((100vw - 42px)/2 + 244px)}}
@media(min-width:602px){.player{height:calc((min(680px,100vw) - 42px)/2 + 226px)}}
.scr-wait .player{visibility:hidden}
.nb{position:relative}
.drill{display:block;width:100%;height:440px;border:0;border-radius:10px;background:var(--bg);margin-top:14px}
.drill.off{position:absolute;left:0;top:0;visibility:hidden;margin:0}
.wait{margin-top:14px;padding:26px 0;text-align:center;color:var(--soft);font-size:15px}
.go{display:flex;align-items:center;justify-content:center;width:100%;min-height:52px;margin-top:14px;padding:0 20px;border:0;border-radius:999px;background:var(--coral);color:#fff;font:700 17px/1.2 Inter,system-ui,sans-serif;text-decoration:none;cursor:pointer}
.pick{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.pick button{min-height:44px;padding:8px 15px;border:1.5px solid var(--line);border-radius:999px;background:#fff;color:var(--navy);font:600 15px/1.25 Inter,system-ui,sans-serif;text-align:left;cursor:pointer}
.pick button[aria-pressed=true]{background:var(--navy);border-color:var(--navy);color:#fff}
.pick button.ok:after{content:"\00a0\2713"}
.more{display:block;width:100%;min-height:48px;margin-top:10px;padding:8px 16px;border:1.5px solid var(--navy);border-radius:999px;background:#fff;color:var(--navy);font:700 16px/1.25 Inter,system-ui,sans-serif;cursor:pointer}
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
.ft{margin:0}.ft .pv{margin-right:22px}
#pgov{position:fixed;inset:0;z-index:1000;background:var(--bg);display:none;flex-direction:column}
#pgov.on{display:flex}
#pgov .bar{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:8px 12px 8px 16px;border-bottom:1px solid var(--line);background:#fff;font-weight:700}
#pgov .x{min-height:44px;min-width:84px;border-radius:999px;border:0;background:#eef0f8;color:var(--navy);font:700 15px Inter,system-ui,sans-serif;cursor:pointer}
#pgov .pp{flex:1;overflow:auto;-webkit-overflow-scrolling:touch;padding:10px;display:grid;gap:10px;justify-items:center;align-content:start}
#pgov img{display:block;width:100%;max-width:900px;height:auto;background:#fff;box-shadow:0 2px 10px rgba(20,22,60,.12)}
:focus-visible{outline:3px solid var(--navy);outline-offset:2px}
@media(max-height:480px) and (orientation:landscape){main{padding-top:10px}.hd .mini{display:none}h1{font-size:26px;margin:2px 0 6px}#listen{margin-top:8px}}
@media(max-height:480px) and (orientation:landscape){.kick{display:none}.scrbox{width:min(100%,calc((100vh - 140px)*2));width:min(100%,calc((100svh - 140px)*2));margin:0 auto}.player{height:calc(min(100vw - 42px,(100vh - 140px)*2 - 2px)/2 + 226px);height:calc(min(100vw - 42px,(100svh - 140px)*2 - 2px)/2 + 226px)}}
@media(max-height:420px) and (orientation:landscape){.player{height:calc(min(100vw - 42px,(100vh - 140px)*2 - 2px)/2 + 244px);height:calc(min(100vw - 42px,(100svh - 140px)*2 - 2px)/2 + 244px)}}
@media(max-width:520px){h1{font-size:30px}main{padding:20px 16px 60px}section{margin-bottom:40px}.lab h2{font-size:23px}.nb{padding:16px 14px 16px}.def p{font-size:18px}}
@media(max-width:340px){h1{font-size:27px}}
'''.strip()

MOVED = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><title>Piano Butler</title>
<link rel="canonical" href="https://thepianobutler.com/learn/%s.html"><script>location.replace('%s.html'+location.hash)</script></head>
<body><p><a href="%s.html">The lesson is here</a></p></body></html>
'''

def poster_css(fb, box):
    """Where the still sits under the frame: the same sum as the screen's camera (camera() in lesson-screen.js)."""
    b = box or fb
    S = min(1 / (b[2] + 0.06), 0.45 / (b[3] * 1.416), 2.4)          # scaleOf(b, 0.03, 0.05, 2.4)
    low = S * b[3] * 1.416 / 0.5 <= 0.5                               # a short picture sits above the Play button (idle())
    cx, cy = b[0] + b[2] / 2, b[1] + b[3] / 2
    left = (0.5 + S * (fb[0] - cx)) * 100
    top = (0.25 + S * (fb[1] - cy) * 1.416) / 0.5 * 100 - (18 if low else 0)
    return 'left:%.3f%%;top:%.3f%%;width:%.3f%%' % (left, top, S * fb[2] * 100)

def only_parts(c):
    """A chapter that plays only some of the reader's parts ("parts", counted from 1: her 25 Dec 20:38, keep only what is
    needed): the settings keep the reader's own part numbers, the page gets them renumbered. Nothing is deleted."""
    if not c.get('parts'): return c, ''
    new = {n - 1: i for i, n in enumerate(c['parts'])}; c = dict(c)
    for k in ('pic', 'cam', 'lights', 'popcam', 'popwide'):
        out = {}
        for key, v in (c.get(k) or {}).items():
            m = re.match(r'(\d+):(\d+)$', key)
            if not m: out[key] = v
            elif int(m.group(1)) in new: out['%d:%s' % (new[int(m.group(1))], m.group(2))] = v
        c[k] = out
    c['again'] = [[new[n - 1] + 1, t] for n, t in c['again']]
    return c, '&amp;clips=' + ','.join(map(str, c['parts']))

def build(name):
    c, clips = only_parts(CHAP[name])
    src = io.open(os.path.join(here, 'open-pages-1227', name + '.html'), encoding='utf8').read()
    out = os.path.join(root, 'learn', name + '.html')
    now = io.open(out, encoding='utf8').read()
    robots = re.search(r'<meta charset="utf-8">(.*?)<link rel="canonical"', now, re.S).group(1)      # held or open: as it stands now
    def grab(a, b, start=0):
        i = src.index(a, start); j = src.index(b, i); return src[i:j + len(b)]
    header = grab('<header class="pbh">', '</header>')
    hd = grab('<div class="hd">', '</h1></div></div>')
    prt = grab('<div class="prt">', '</div>', src.index('Print it'))
    note = grab('<p class="note">', '</p>')
    title = re.search(r'<title>(.*?)</title>', src).group(1)
    share = re.search(r'</style>(<meta name="description".*?)<script async', src, re.S).group(1)
    if c.get('h1') and c['h1'] != H.unescape(title.split(' | ')[0]):
        share = share.replace('content="' + title + '"', 'content="' + H.escape(c['h1']) + ' | Piano Butler"'); title = H.escape(c['h1']) + ' | Piano Butler'
    if c.get('desc'): share = re.sub(r'(<meta (?:name|property)="(?:og:)?description" content=")[^"]*', lambda m: m.group(1) + H.escape(c['desc']), share)
    css1 = re.findall(r'<style[^>]*>(.*?)</style>', src, re.S)
    mini_css = css1[1][css1[1].index('.hd{'):css1[1].index('.prt{')]
    prt_css = css1[1][css1[1].index('.prt{'):]
    drill = re.search(r'<iframe id="dr" src="([^"]+)"', src).group(1)
    if c.get('drill'): drill = '../' + c['drill'] if drill.startswith('../') else c['drill']
    more = DRILLS.get(c['key'], [])   # drills.json: the chapter's own drill's short name first, then the others as [name, address]
    pre = '../' if drill.startswith('../') else ''
    adr = lambda u: (pre + 'drills.html?drill=%s&tab=drill&level=%s%s' % (u[0], u[1], u[2] if len(u) > 2 else '')).replace('&', '&amp;')
    picks = ('<div class="pick" id="drpick" role="group" aria-label="Choose a drill">' + ''.join('<button type="button" aria-pressed="%s" data-src="%s">%s</button>' % ('false' if i else 'true', adr(m[1]) if i else drill.replace('&amp;', '&').replace('&', '&amp;'), H.escape(m[0])) for i, m in enumerate(more)) + '</div>') if len(more) > 1 else ''
    if c.get('h1'): hd = re.sub(r'(<h1[^>]*>).*?(</h1>)', lambda m: m.group(1) + H.escape(c['h1']) + m.group(2), hd, flags=re.S)
    plain = H.unescape(re.sub(r'</?b>', '', src))
    assert c['hook_from'] in plain, name + ": the Butler's line must be the open page's own words"
    assert all(w.lower() in c['hook_from'].lower() for w in re.findall(r"[A-Za-z']+", c['hook'])), name + ': the short line may only leave words out'
    assert c['next'][0] in src and ('hb-' + name + '.pdf') in prt and ('wb-' + name + '.pdf') in prt
    figs = [dict({'p': f['p'], 'b': f['b'], 'src': '%s-%s.webp' % (c['key'], f['n'])}, **{k: f[k] for k in ('snap', 'names') if f.get(k)}) for f in c['figs']]
    pf = c['figs'][c['poster']['fig']]
    prev = ('<a class="all pv" href="%s">‹ %s</a>' % (c['prev'][0], H.escape(c['prev'][1]))) if c.get('prev') else ''
    assert not c.get('prev') or c['prev'][0] in src
    cfg = {'key': c['key'], 'hook': c['hook'], 'pass': c['pass'], 'next': {'href': c['next'][0], 'title': c['next'][1]},
           'again': [{'n': n, 't': t} for n, t in c['again']], 'figs': figs, 'pic': c.get('pic') or {}, 'popcam': c.get('popcam') or {}, 'cam': c.get('cam') or {}}
    if c.get('labels'): cfg['labels'] = True
    if c.get('lights'): cfg['lights'] = c['lights']
    if c.get('popwide'): cfg['popwide'] = c['popwide']
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">{robots}<link rel="canonical" href="https://thepianobutler.com/learn/{name}.html"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<script>/* the screen is drawn by lesson-screen.js; if that file does not arrive, the reader shows as it always did */document.documentElement.classList.add('scr-wait');setTimeout(function(){{var r=document.documentElement,f=document.getElementById('rl');if(!r.classList.contains('scr-wait'))return;r.classList.remove('scr-wait');if(!window.pbLessonScreen&&f){{f.style.height='900px';addEventListener('message',function(e){{var d=e.data||{{}};if(d.pb==='read-h'&&e.source===f.contentWindow)f.style.height=Math.max(500,d.h+2)+'px'}})}}}},6000);</script>
<style>
{CSS}
{mini_css}{prt_css}
</style>{share}<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');function pbEv(n,p){{p=p||{{}};try{{if(/noindex/.test((document.querySelector('meta[name=robots]')||{{}}).content||''))p.held=true;p.page='{name}';gtag('event',n,p)}}catch(e){{}}}}</script><link rel="stylesheet" href="/lib/pb-header.css?v=1223b">
</head><body>
{header}
<main>{hd}
<section id="listen"><div class="scrbox"><div class="ph" aria-hidden="true"><img src="scr/{c['key']}-{pf['n']}.webp" alt="" style="{poster_css(pf['b'], c['poster'].get('box'))}"></div><iframe id="rl" class="player" src="../books/read/index-preview.html?embed=1{clips}#{c['key']}" title="{H.escape(c['screen_title'])}"></iframe></div></section>
<section id="idea"><div class="lab"><h2>The idea</h2></div><div class="cb def"><p>{H.escape(c['idea'])}</p></div></section>
<section id="drill"><div class="lab"><h2>Drill</h2></div><div class="nb"><p>{H.escape(c.get('drill_line') or 'Ten quick questions. Right here, no new page.')}</p>{picks}<p class="wait" id="drwait">Getting the questions…</p><iframe id="dr" class="drill off" title="{H.escape(c['drill_title'])}" data-src="{drill.replace('&amp;', '&').replace('&', '&amp;')}"></iframe><div class="res" id="drres" hidden></div></div></section>
<section id="print"><div class="lab"><h2>Print it</h2></div>{prt}{note}</section>
<nav class="ft" aria-label="More lessons"><a class="nx" href="{c['next'][0]}"><span><small>Next</small>{H.escape(c['next'][1])}</span><span aria-hidden="true">›</span></a>{prev}<a class="all" href="index.html">All lessons</a></nav>
</main>
<script>window.PB_LESSON={json.dumps(cfg, ensure_ascii=False, separators=(',', ':'))};</script>
<script src="lesson-screen.js?v={STAMP}"></script>
</body></html>
'''
    io.open(out, 'w', encoding='utf8').write(page)
    io.open(os.path.join(root, c['out']), 'w', encoding='utf8').write(MOVED % ((name,) * 3))
    print('wrote', out, len(page))

for n in (args or list(CHAP)): build(n)
