#!/usr/bin/env python3
"""Recount "most often X (n), Y (n), Z (n)" in each list page's intro from its data file. intro_counts.py <repo> [--write]"""
import sys,re,subprocess,os,collections
repo=sys.argv[1]; W='--write' in sys.argv
D={'g5':'G5/data_g5_1.js','g6':'G6/data_g6_comp.js'}
NAT=r'"?\bnat"?\s*:\s*"([^"]*)"'
for f in subprocess.check_output(['git','-C',repo,'ls-files','*repertoire_*.html'],text=True).split():
    if 'preview' in f: continue
    p=os.path.join(repo,f); t=open(p,encoding='utf-8',newline='').read()
    k=f.split('repertoire_')[1][:-5]; d=D.get(k) or os.path.dirname(f)+'/data_'+k+'.js'
    c=collections.Counter(re.findall(NAT,open(os.path.join(repo,d),encoding='utf-8').read()))
    lei=d.replace('.js','_leisure.js').replace('_1_l','_l').replace('_comp_l','_l')
    c2=c+(collections.Counter(re.findall(NAT,open(os.path.join(repo,lei),encoding='utf-8').read())) if os.path.exists(os.path.join(repo,lei)) else collections.Counter())
    pg=collections.Counter(re.findall(NAT,t))
    if pg!=c2: print('  page/data differ',f,dict(pg-c2),dict(c2-pg))
    m=re.search(r'most often ([^.]*?)\.',t)
    if not m: continue
    old=re.findall(r'([\w-]+) \((\d+)\)',m[1]); rank=[o[0] for o in old]
    top=sorted((x for x in c.items() if x[0] not in('Unknown','International','Traditional','')),key=lambda x:(-x[1],rank.index(x[0]) if x[0] in rank else 9,x[0]))[:len(old)]
    new=', '.join(f'{a} ({b})' for a,b in top)
    if new!=m[1]:
        print(f,'|',m[1],'->',new)
        if W: open(p,'w',encoding='utf-8',newline='').write(t.replace(m[0],'most often '+new+'.',1))
