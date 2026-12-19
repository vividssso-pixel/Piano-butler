#!/usr/bin/env python3
# One template for every single page's own page: python3 make-pages.py <repo root>
# Reads inventory.json (next to this file) and the PDFs in printables/pdf/sheets; writes printables/<page>.html, all noindex (held).
# To open a page later: _workspace/open-page.py printables/<page>.html (her yes first).
import json, html, os, subprocess, sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pdf-viewer-1215'))
from route import route   # PDF links open the site's viewer (her 15 Dec 13:26)
ONLY=set(filter(None,os.environ.get('ONLY','').split(',')))   # slugs; empty = all
ROOT=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__))
INV=json.load(open(os.path.join(HERE,'inventory.json'))); e=html.escape
def npages(slug):
    o=subprocess.run(['pdfinfo',os.path.join(ROOT,'printables/pdf/sheets',slug+'.pdf')],capture_output=True,text=True).stdout
    return int([l for l in o.split('\n') if l.startswith('Pages')][0].split()[1])
BOW='<svg viewBox="0 0 40 24" width="30" height="18" aria-hidden="true"><path d="M2 3 L18 12 L2 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><path d="M38 3 L22 12 L38 21 Z" fill="none" stroke="#26296b" stroke-width="2" stroke-linejoin="round"/><circle cx="20" cy="12" r="2.6" fill="#e4572e"/></svg>'
CSS=''':root{--paper:#fffefa;--navy:#26296b;--navy-soft:#4a4d86;--muted:#6d6f9c;--line:#cfcfe2;--coral:#e4572e}
*{box-sizing:border-box} body{margin:0;background:#fff;color:var(--navy);font-family:Inter,-apple-system,'Segoe UI',sans-serif;line-height:1.6}
a{color:inherit} a:focus-visible{outline:2px solid var(--coral);outline-offset:3px;border-radius:6px}
.wrap{max-width:1040px;margin:0 auto;padding:22px 20px 64px}
.crumb{font-size:13px;color:var(--muted);display:flex;flex-wrap:wrap;align-items:center;gap:6px} .crumb a{text-decoration:none} .crumb a:hover{color:var(--navy)} .crumb svg{margin-right:4px}
.top{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:40px;align-items:center;margin-top:20px}
.topic{font-size:13px;font-weight:800;color:#c0431f;letter-spacing:.08em;text-transform:uppercase}
h1,h2{font-family:'Playfair Display',Georgia,serif;margin:0} h1{font-size:clamp(32px,4.6vw,48px);font-weight:900;line-height:1.08;margin:6px 0 14px}
h2{font-size:26px;font-weight:900;margin:0 0 14px}
.lead{font-size:18px;color:var(--navy-soft);margin:0 0 20px}
.facts{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px;padding:0;list-style:none} .facts li{font-size:13px;font-weight:700;border:1.4px solid var(--line);border-radius:999px;padding:4px 12px}
.btn{display:inline-flex;align-items:center;gap:8px;text-decoration:none;background:var(--coral);color:#fff;font-weight:800;font-size:17px;border-radius:999px;padding:13px 26px} .btn:hover{background:#c8461f}
.small{font-size:13px;color:var(--muted);margin:10px 0 0}
.deeper{margin:26px 0 0;padding:14px 18px;border-left:4px solid var(--coral);background:var(--paper);border-radius:0 12px 12px 0;font-size:16px;color:var(--navy-soft)} .deeper a{font-weight:800;color:#c0431f;text-decoration:none} .deeper a:hover{text-decoration:underline}
.sheet{display:block;background:#fff;border:1px solid #d9d5c7;box-shadow:0 2px 3px rgba(38,41,107,.08),0 10px 24px rgba(38,41,107,.12)} .sheet img{display:block;width:100%;height:auto}
.sec{margin-top:40px;padding-top:22px;border-top:1.5px solid var(--navy)}
.pages{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px}
ul.on{margin:0;padding-left:20px} ul.on li{margin:6px 0}
.tip,.exam{border-left:4px solid var(--coral);background:var(--paper);border-radius:0 12px 12px 0;padding:14px 18px;font-size:16px;color:var(--navy-soft);margin:0 0 12px} .exam{border-left-color:var(--navy)} .tip b,.exam b{color:var(--navy);display:block;font-size:12px;letter-spacing:.1em;text-transform:uppercase;margin-bottom:2px}
dl.qa{margin:0} dl.qa dt{font-weight:800;font-size:17px;margin-top:16px} dl.qa dt:first-child{margin-top:0} dl.qa dd{margin:4px 0 0;color:var(--navy-soft)}
.minis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px} .mini{text-decoration:none;display:flex;flex-direction:column;gap:8px;font-weight:700;font-size:14px;line-height:1.3} .mini img{width:100%;height:auto;border:1px solid #d9d5c7;background:#fff;transition:transform .2s} .mini:hover img{transform:translateY(-4px)}
.mini.all{justify-content:center;align-items:center;text-align:center;border:1.6px dashed var(--line);border-radius:10px;padding:14px;color:#c0431f;font-weight:800}
.note{margin-top:44px;padding-top:16px;border-top:1px solid var(--line);font-size:13px;color:var(--muted)}
@media(max-width:760px){.top,.two{grid-template-columns:1fr;gap:26px} .minis{grid-template-columns:repeat(2,minmax(0,1fr));gap:14px} .top .sheet{max-width:420px} .pages{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px} .btn{width:100%;justify-content:center}}

/* 10 Dec (her ask): the closing note sits at the bottom of the window when the page is short */
html{height:100%}body{min-height:100%;display:flex;flex-direction:column}.wrap{flex:1 0 auto;width:100%}.wrap>.note{position:sticky;top:100vh}'''
made=[]
# her 15 Dec 10:36: these pages name no exam or exam board (no 'For exams' box, no affiliation sentence)
NO_BOARD={'key-signatures-chart','music-signs-and-symbols','italian-music-terms','music-signs-dynamics-touch-pedals','italian-words-for-touch-and-mood'}
AFF=' Piano Butler is independent and is not affiliated with AMEB, ABRSM or Trinity College London.'
for s in INV['singles']:
    slug,page,h1,item=s['slug'],s['page'],s['h1'],s['item']
    if ONLY and slug not in ONLY: continue
    n=npages(slug); pg='One page' if n==1 else '%d pages'%n
    url='https://thepianobutler.com/printables/%s.html'%page
    desc=s['text'] if len(s['text'])<=165 else s['text'][:s['text'].rfind(' ',0,160)].rstrip(',;:')+'.'
    img='https://thepianobutler.com/printables/img/sheets/%s-page-1.jpg'%page
    alt='%s: the free printable page'%h1
    ld={"@context":"https://schema.org","@type":"LearningResource","name":h1,"description":desc,"learningResourceType":"Reference sheet","isAccessibleForFree":True,"inLanguage":"en","url":url,"image":img,"publisher":{"@type":"Organization","name":"Piano Butler","url":"https://thepianobutler.com/"}}
    pdf='pdf/sheets/%s.pdf'%slug
    pub={b['page'] for b in INV['books'] if b['public']}
    if s.get('book') in pub:   # a held book is not linked from a page that may open before it
        bn,bt=INV['booklines'][s['book']]
        deeper='<p class="deeper">Want to go deeper? <a href="%s.html?from=%s">%s →</a> %s.</p>'%(s['book'],item,e(bn),e(bt[0].upper()+bt[1:]))
    else:
        deeper='<p class="deeper">More to print: <a href="/printables.html?from=%s">all the free books and single pages →</a></p>'%item
    if s.get('goes'):   # one quiet line to the sheets that belong together (her 19 Dec 16:23, 16:28)
        by={x['slug']:x for x in INV['singles']}
        deeper+='<p class="small">Goes with: %s</p>'%' · '.join('<a href="%s.html?from=%s">%s</a>'%(by[g]['page'],item,e(by[g]['card'])) for g in s['goes'])
    more=''
    if s.get('points'):
        use='<p class="tip"><b>Try this</b>%s</p>'%e(s['tip'])+('<p class="exam"><b>For exams</b>%s</p>'%e(s['exam']) if s.get('exam') and page not in NO_BOARD else '')
        more+='<div class="sec two"><div><h2>On the page</h2><ul class="on">%s</ul></div><div><h2>How to use it</h2>%s</div></div>'%(''.join('<li>%s</li>'%e(p) for p in s['points']),use)
    if s.get('qa'):
        more+='<div class="sec"><h2>Quick answers</h2><dl class="qa">%s</dl><p class="small">Every answer is on the sheet.</p></div>'%''.join('<dt>%s</dt><dd>%s</dd>'%(e(q),e(a_)) for q,a_ in s['qa'])
        ld=[ld,{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a_}} for q,a_ in s['qa']]}]
    rel=''
    if s.get('related'):
        by={x['slug']:x for x in INV['singles']}
        rel='<div class="sec"><h2>More single pages</h2><div class="minis">%s<a class="mini all" href="/printables.html?from=%s">All books and sheets →</a></div></div>'%(''.join('<a class="mini" href="%s.html?from=%s"><img src="img/sheets/%s.jpg" alt="%s: the free printable page" loading="lazy" width="606" height="858"><span>%s</span></a>'%(by[r]['page'],item,r,e(by[r]['h1']),e(by[r]['card'])) for r in s['related'] if r in by and not by[r].get('hold')),item)
    pages=''
    if n>1:
        pages='<div class="sec"><h2>Every page</h2><div class="pages">'+''.join('<a class="sheet" href="%s" data-pb-item="%s" target="_blank" rel="noopener"><img src="img/sheets/%s-page-%d.jpg" alt="%s, page %d of %d" loading="lazy" width="909" height="1287"></a>'%(pdf,item,page,i,e(h1),i,n) for i in range(1,n+1))+'</div></div>'
    h=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="robots" content="noindex, nofollow"><!-- held: her own check, then her yes to open (10 Dec) -->
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="color-scheme" content="light only">
<title>{e(s['title'])} | Piano Butler</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:url" content="{url}"><meta property="og:title" content="{e(s['title'])}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{img}"><meta property="og:image:alt" content="{e(alt)}"><meta property="og:site_name" content="Piano Butler"><meta name="twitter:card" content="summary_large_image">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Playfair+Display:wght@700;800;900&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<style>
{CSS}
</style>
</head>
<body><div class="wrap">
<div class="crumb">{BOW}<a href="/">Piano Butler</a> › <a href="/printables.html">Books &amp; Sheets</a> › {e(s['card'])}</div>
<div class="top">
  <div>
    <div class="topic">Free printable · {pg}</div>
    <h1>{e(h1)}</h1>
    <p class="lead">{e(s['text'])}</p>
    <ul class="facts"><li>{pg}</li><li>A4 PDF</li><li>Colour or black and white</li></ul>
    <a class="btn" href="{pdf}" data-pb-item="{item}" target="_blank" rel="noopener">Download the PDF <span aria-hidden="true">↓</span></a>
    {deeper}
  </div>
  <a class="sheet" href="{pdf}" data-pb-item="{item}" target="_blank" rel="noopener"><img src="img/sheets/{page}-page-1.jpg" alt="{e(alt)}" width="909" height="1287"></a>
</div>
{more}
{pages}
{rel}
<div class="note">© 2026 Piano Butler. All rights reserved.{'' if page in NO_BOARD else AFF}</div>
</div>
<script src="/lib/pb-measure.js?v=1208" defer></script></body></html>
'''
    assert '—' not in h
    out=os.path.join(ROOT,'printables',page+'.html')
    if os.path.exists(out) and not any('data-pb-%s="%s"'%(k,item) in open(out).read() for k in ('item','view')): sys.exit('refusing to overwrite a page this script did not make: '+out)
    open(out,'w').write(route(h,page)); made.append(page)
print(len(made),'pages:',' '.join(made))
