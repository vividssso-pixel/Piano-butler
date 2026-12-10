#!/usr/bin/env python3
# Opens the READY single pages (inventory.json, no "hold"): python3 open-ready.py <repo root> [--go]
# Without --go it only prints what it would do. ONLY ON HER YES. It does not push.
# 1. each READY page: robots noindex -> index, follow   2. printables.html: shows the Single pages heading, line and shelf;
# the HOLD cards get hidden   3. sitemap.xml: one <url> for each READY page   4. scales.html: its one-page versions.
import json, os, re, sys
ROOT=sys.argv[1]; GO='--go' in sys.argv; HERE=os.path.dirname(os.path.abspath(__file__)); INV=json.load(open(os.path.join(HERE,'inventory.json')))
ready=[s for s in INV['singles'] if not s.get('hold')]; hold=[s for s in INV['singles'] if s.get('hold')]
def w(p,t):
    if GO: open(p,'w').write(t)
for s in ready:
    p=os.path.join(ROOT,'printables',s['page']+'.html'); t=open(p).read()
    t2=re.sub(r'<meta name="robots" content="noindex, nofollow">(<!--[^>]*-->)?','<meta name="robots" content="index, follow">',t,1)
    assert t2!=t or 'index, follow' in t, p; w(p,t2); print('open ',s['page'])
p=os.path.join(ROOT,'printables.html'); t=open(p).read()
for a in ['<h2 class="shh" hidden data-held>Single pages</h2>','<p class="sub" hidden data-held>','<div class="shelf sheets" hidden data-held>']:
    assert t.count(a)<=1; t=t.replace(a,a.replace(' hidden data-held',''))
for s in hold:
    a='<a class="sh" href="/printables/%s.html?from=print">'%s['page']; assert t.count(a)<=1
    t=t.replace(a,a[:-1]+' hidden data-held>'); print('keep ',s['page'],'(',s['hold'],')')
w(p,t)
p=os.path.join(ROOT,'sitemap.xml'); t=open(p).read(); add=''
for s in ready:
    u='https://thepianobutler.com/printables/%s.html'%s['page']
    if u not in t: add+='  <url>\n    <loc>%s</loc>\n    <changefreq>monthly</changefreq>\n    <priority>0.6</priority>\n  </url>\n'%u
t=t.replace('</urlset>',add+'</urlset>'); w(p,t); print('sitemap +',add.count('<loc>'))
p=os.path.join(ROOT,'printables/scales.html'); t=open(p).read()
if 'scale-fingering-chart.html' not in t:
    a='<p class="also">'; assert t.count(a)==1
    t=t.replace(a,'<p class="also">One page to keep on the piano: <a href="scale-fingering-chart.html?from=scales">the fingers of all 24 scales →</a> · <a href="key-signatures-chart.html?from=scales">key signatures →</a></p>\n    <p class="also" style="margin-top:10px;border-top:0;padding-top:0">',1); w(p,t); print('scales.html: two one-page links')
print('DONE' if GO else 'dry run: nothing written')
