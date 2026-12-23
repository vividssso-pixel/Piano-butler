#!/usr/bin/env python3
"""Recount "By period: n Romantic, ..." in the list pages' intros, and compare page eras with the data file. intro_eras.py <repo> [--write]"""
import sys,re,subprocess,os,collections
repo=sys.argv[1]; W='--write' in sys.argv
D={'g5':'G5/data_g5_1.js','g6':'G6/data_g6_comp.js'}; ERA=r'"?\bera"?\s*:\s*"([^"]*)"'
rd=lambda f:open(os.path.join(repo,f),encoding='utf-8',newline='').read()
for f in subprocess.check_output(['git','-C',repo,'ls-files','*repertoire_*.html'],text=True).split():
    if 'preview' in f: continue
    t=rd(f); k=f.split('repertoire_')[1][:-5]; d=D.get(k) or os.path.dirname(f)+'/data_'+k+'.js'
    c=collections.Counter(re.findall(ERA,rd(d))); lei=os.path.dirname(f)+'/data_'+k+'_leisure.js'
    al=c+(collections.Counter(re.findall(ERA,rd(lei))) if os.path.exists(os.path.join(repo,lei)) else collections.Counter())
    pg=collections.Counter(re.findall(ERA,t))
    if pg and pg!=al: print('page/data differ',f,dict(pg-al),dict(al-pg))
    ns=collections.Counter(m for m in re.findall(r'<li><strong>[^\n]*\((?:<em>)?(Baroque|Classical|Romantic|Modern|Contemporary), |<li><strong>[^\n]*<em>\((Baroque|Classical|Romantic|Modern|Contemporary), ',t) for m in m if m)
    if ns!=al: print('  noscript/data',f,dict(ns-al),dict(al-ns))
    m=re.search(r'By period: ([^.]*)\.',t)
    if not m: continue
    old=re.findall(r'(\d+) (\w+)',m[1]); order=[e for _,e in old]
    top=sorted(c.items(),key=lambda x:(-x[1],order.index(x[0]) if x[0] in order else 9))[:len(old)]
    new=', '.join(f'{n} {e}' for e,n in top)
    if new!=m[1]:
        print(f.split('/')[-1],'|',m[1],'->',new)
        if W: open(os.path.join(repo,f),'w',encoding='utf-8',newline='').write(t.replace(m[0],'By period: '+new+'.',1))
