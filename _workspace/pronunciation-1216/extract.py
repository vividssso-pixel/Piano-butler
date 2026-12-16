import re,json,collections,sys
s=open(sys.argv[1]).read()
i=s.find('const CH = ')+len('const CH = ')
ch,_=json.JSONDecoder().raw_decode(s[i:])
rows=[]
for c in ch:
    for ci,cl in enumerate(c.get('clips',[])):
        for li,l in enumerate(cl.get('l',[])):
            if l.get('who') in ('B','P','C','Q','K','D','G','S','J') and l.get('text'):
                rows.append(dict(ch=c['k'],chap=c['t'],clip=ci+1,clipt=cl['t'],f=cl['f'].split('?')[0],li=li,t0=l['t0'],t1=l['t1'],who=l['who'],text=l['text']))
json.dump(rows,open('lines.json','w'),ensure_ascii=False)
print(len(ch),'chapters',len(rows),'lines', collections.Counter(r['who'] for r in rows))
