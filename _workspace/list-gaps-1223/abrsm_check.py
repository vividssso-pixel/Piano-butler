"""Every word and number of each ABRSM title and composer against the syllabus text (pdftotext -layout). abrsm_check.py <repo> <ab.txt>"""
import re,sys,unicodedata,collections,html
r,ab=sys.argv[1:3]
n=lambda s:re.findall(r'[a-z0-9]+',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ł','l').replace('’',"'").replace('ø','o')) if not unicodedata.combining(c)).replace("'",''))
L=open(ab,errors='replace').read().split('\n')
heads=[i for i,l in enumerate(L) if re.match(r'\s+(INITIAL GRADE|GRADE [1-8])\s*$',l)]
G=['Initial']+['G%d'%i for i in range(1,9)]
print('heads',len(heads))
for k,(g,h) in enumerate(zip(G,heads)):
    sec=[l for l in L[h:(heads[k+1] if k+1<len(heads) else h+330)]]
    secw=[n(l) for l in sec]
    a=open(f'{r}/ABRSM/{g}/data_abrsm_{g.lower()}.js').read(); b=open(f'{r}/ABRSM/{g}/piano-repertoire_abrsm_{g.lower()}.html').read()
    rows=[(m[1],m[2],m[3]) for m in re.finditer(r'"l":"(.)","c":"([^"]*)","t":"((?:[^"\\]|\\.)*)"',a)]
    for l,c,t in rows:
        tw=n(t); cw=n(c); best=None
        for i in range(len(sec)):
            w=set(sum(secw[max(0,i-1):i+4],[]))
            miss=[x for x in tw+[y for y in cw if len(y)>2] if x not in w]
            if best is None or len(miss)<len(best): best=miss
        best=[x for x in best if x not in('arr','flat','sharp','bb','the')]
        if best: print(g,l,c,'|',t,'| not found:',best)
    names=collections.Counter(c for _,c,_ in rows)
    s=re.search(r'Composers with the most pieces: (.*?)\. (\d+) composers in all',b)
    print('==',g,len(rows),'composers',len(names),names.most_common(4),'| page:',s and s[0])
