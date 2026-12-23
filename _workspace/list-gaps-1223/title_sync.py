#!/usr/bin/env python3
"""LMusA / AMusA: the page's own rows take the data file's title (the page had lost its flats, sharps and accents). title_sync.py <repo> [--write]"""
import sys,re,difflib,unicodedata
repo=sys.argv[1]; W='--write' in sys.argv
A=lambda s:re.sub(r'[♭♯–—-]','',''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))).lower()
R=re.compile(r'("c":"([^"]*)","t":")((?:[^"\\]|\\.)*)"')
for g in('lmusa','amusa'):
    d=f'{repo}/{"LMusA" if g=="lmusa" else "AMusA"}/data_{g}.js'; p=d.replace('data_','piano-repertoire_').replace('.js','.html')
    D=[(m[2],m[3]) for m in R.finditer(open(d,encoding='utf-8').read())]; t=open(p,encoding='utf-8').read(); i=[0]; ch=[]; comp=[]
    P=len(R.findall(t)); assert P==len(D),(P,len(D))
    def f(m):
        c,x=D[i[0]]; i[0]+=1
        r=difflib.SequenceMatcher(None,A(x),A(m[3])).ratio(); assert r>.6 and A(c).replace('scr','skr').split(',')[0][:3]==A(m[2]).replace('scr','skr').split(',')[0][:3],(c,x,m[2],m[3],r)
        if x!=m[3]: ch.append((r,m[3],x))
        if c!=m[2]: comp.append((m[2],c))
        return m[1]+x+'"'
    t=R.sub(f,t); print(g,len(ch),'titles; lowest:'); [print('  %.2f %s -> %s'%q) for q in sorted(ch)[:6]]; print('  key changed:',[ (a,b) for r,a,b in ch if re.search('[♭♯]',b) and not re.search('[♭♯]',a)][:60]); print('  composers differ',sorted(set(comp))[:200])
    if W: open(p,'w',encoding='utf-8').write(t)
