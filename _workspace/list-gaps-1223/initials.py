import re,sys
exec(open('_workspace/list-gaps-1223/compare.py').read().split("for kind,pdf,files in")[0])
S2=pages(S,1,99);L2=pages(L,1,99)
F={'PRELIMINARY':('Prelim','prelim'),**{f'GRADE {g}':(f'G{g}',f'g{g}') for g in range(1,9)}}
for kind,txt in (('COMP',S2),('LEIS',L2)):
    sec=split(txt,kind)
    for g,(d,k) in F.items():
        f=f'{d}/data_{k}'+('_leisure' if kind=='LEIS' else '')+'.js'
        if kind=='COMP' and g=='GRADE 5': f='G5/data_g5_1.js'
        if kind=='COMP' and g=='GRADE 6': f='G6/data_g6_comp.js'
        E=entries(sec[g]); 
        for p in load(f):
            if p['l']=='Collab': continue
            c=p['c'].replace(' (attrib.)','').replace('Attrib. ','')
            m=re.match(r"([^,(]+), *([A-Z])",c)
            if not m: continue
            t=n(re.split(r' \[| \(| from |,| No ',p['t'])[0])[:12]
            cand=[e for e in E if n(m[1])[:6] in n(e)[:40] and t in n(e)]
            if not cand: continue
            if not any(re.search(re.escape(m[1].split()[-1])[:5]+r"[^,]*, *"+m[2],e,re.I) for e in cand): print(kind,g,'|',p['c'],'|',p['t'][:50],'| syllabus:',cand[0][:70])
