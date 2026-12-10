#!/usr/bin/env python3
# Points each single-page card on printables.html at the sheet's own page (from=print), and gives Chords its one-page version line.
# python3 update-shelf.py <repo root>   (safe to run again)
import json, os, re, sys, subprocess
ROOT=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__)); INV=json.load(open(os.path.join(HERE,'inventory.json')))
p=os.path.join(ROOT,'printables.html'); s=open(p).read(); n=0
for x in INV['singles']:
    pat=re.compile(r'<a class="sh" href="[^"]*"(?: data-pb-item="%s")?(?: target="_blank" rel="noopener")?>(<span class="pg"><img src="/printables/img/sheets/%s\.jpg" alt=")[^"]*(")'%(x['item'],x['slug']))
    s,k=pat.subn(lambda m:'<a class="sh" href="/printables/%s.html?from=print">%s%s'%(x['page'],m.group(1),m.group(2)),s); n+=k
    o=subprocess.run(['pdfinfo',os.path.join(ROOT,'printables/pdf/sheets',x['slug']+'.pdf')],capture_output=True,text=True).stdout
    pg=int([l for l in o.split('\n') if l.startswith('Pages')][0].split()[1]); lab='One page' if pg==1 else ['','','Two','Three'][pg]+' pages'
    s=re.sub(r'(<b>%s</b><span>)[^<]*( · PDF</span>)'%re.escape(x['card'].replace("&","&amp;")),lambda m:m.group(1)+lab+m.group(2),s)
assert n==len(INV['singles']),n
open(p,'w').write(s)
c=os.path.join(ROOT,'printables/chords.html'); t=open(c).read()
if 'chords-chart.html' not in t:
    a='<p class="also">Hear any key on screen:'
    assert t.count(a)==1
    t=t.replace(a,'<p class="also">The one-page version to keep on the piano: <a href="chords-chart.html?from=chords">Chords chart →</a></p>\n    '+a.replace('class="also"','class="also" style="margin-top:10px;border-top:0;padding-top:0"'))
    open(c,'w').write(t)
print('cards',n)
