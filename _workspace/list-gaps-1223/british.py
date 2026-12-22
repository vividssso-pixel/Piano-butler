#!/usr/bin/env python3
"""One word for the nationality filter: English -> British (her 23 Dec 01:01 "맞춰줘"). british.py <repo> [--write]"""
import sys,re,subprocess,os
repo=sys.argv[1]; W='--write' in sys.argv
fs=subprocess.check_output(['git','-C',repo,'ls-files','Prelim/*','G?/*','CertP/*','AMusA/*','LMusA/*','ABRSM/*','Trinity/*','index.html','home-preview.html'],text=True).split('\n')
ERA=r'(?:Baroque|Classical|Romantic|Modern|Contemporary|Renaissance|Impressionist)'
ONE={'English':'British','German-British':'German','Italian-British':'Italian','British-NZ':'British','Australian-British':'Australian','Swedish/British':'Swedish'}
alt='|'.join(re.escape(k) for k in ONE); tot={}
def hit(a,b): tot[(a,b)]=tot.get((a,b),0)+1; return b
for f in fs:
    if not re.search(r'\.(js|html)$',f) or 'g8-preview' in f: continue
    p=os.path.join(repo,f); t=o=open(p,encoding='utf-8',newline='').read()
    # one composer, one word: Bax was "Irish" in Trinity, Norton "New Zealander" in ABRSM G2 (CLAUDE.md: English)
    for who,bad in (('BAX, A.','Irish'),('NORTON, Christopher','New Zealander'),('NORTON, C.','New Zealander')):
        t=re.sub(r'("'+re.escape(who)+r'"[^{}]*?"nat"\s*:\s*")'+bad+'"',lambda m:m[1]+hit(who+' '+bad,'British')+'"',t)
        t=re.sub(r'(<strong>'+re.escape(who)+r'</strong>[^\n]*'+ERA+', )'+bad+r'\)',lambda m:m[1]+hit(who+' '+bad,'British')+')',t)
    if f in('index.html','home-preview.html'):
        t=re.sub(r'(<strong>MILNE, E\.</strong>[^\n]*, )British\)',lambda m:m[1]+hit('MILNE British','Australian')+')',t)
    t=re.sub(r'("?\bnat"?\s*:\s*")('+alt+')"',lambda m:m[1]+hit(m[2],ONE[m[2]])+'"',t)
    t=re.sub(r'(\((?:<em>)?'+ERA+r', )('+alt+r')\)',lambda m:m[1]+hit(m[2],ONE[m[2]])+')',t)
    if t!=o:
        assert t.count('\n')==o.count('\n')
        if W: open(p,'w',encoding='utf-8',newline='').write(t)
        print(f)
for k,v in tot.items(): print(k,v)
