#!/usr/bin/env python3
"""Page rows whose era differs from the data file's row for the same piece take the data file's era. era_sync.py <repo> [--write]"""
import sys,re,os,collections
repo=sys.argv[1]; W='--write' in sys.argv
P={'AMusA/piano-repertoire_amusa.html':['AMusA/data_amusa.js'],'LMusA/piano-repertoire_lmusa.html':['LMusA/data_lmusa.js'],'G3/piano-repertoire_g3.html':['G3/data_g3.js','G3/data_g3_leisure.js'],
'G5/piano-repertoire_g5.html':['G5/data_g5_1.js','G5/data_g5_leisure.js'],'G6/piano-repertoire_g6.html':['G6/data_g6_comp.js','G6/data_g6_leisure.js']}
un=lambda s:re.sub(r'\\u([0-9a-f]{4})',lambda m:chr(int(m[1],16)),s)
def key(o):
    g=lambda k:un(re.search(r'"?\b'+k+r'"?\s*:\s*"((?:[^"\\]|\\.)*)"',o)[1])
    try: return re.split(r'[, ]',g('c'))[0].upper()+'|'+re.sub(r'[^a-z0-9]','',g('t').lower())[:22],re.search(r'"?\bera"?\s*:\s*"([^"]*)"',o)[1]
    except TypeError: return None,None
rd=lambda f:open(os.path.join(repo,f),encoding='utf-8',newline='').read()
for f,ds in P.items():
    m=collections.defaultdict(set)
    for d in ds:
        for o in re.findall(r'\{[^{}]*\}',rd(d)):
            k,e=key(o)
            if k: m[k].add(e)
    n=[]
    def sub(x):
        k,e=key(x[0])
        if not k or e in m.get(k,{e}): return x[0]
        if len(m[k])!=1: n.append('?? '+k); return x[0]
        new=next(iter(m[k])); n.append(f'{k}: {e} -> {new}'); return re.sub(r'("?\bera"?\s*:\s*")[^"]*"',lambda y:y[1]+new+'"',x[0])
    t=re.sub(r'\{[^{}]*\}',sub,rd(f)); print(f,len(n)); print('   '+'; '.join(n))
    if W: open(os.path.join(repo,f),'w',encoding='utf-8',newline='').write(t)
