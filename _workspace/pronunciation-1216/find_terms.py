import json,re,collections,sys
sys.path.insert(0,'.'); from terms import EXTRA,NAMES
SAY=json.load(open('say.json')); IT=json.load(open('itwords.json'))
ONE=['non legato','legato','pianoforte','senza sordino','sostenuto','rubato','una corda','trillo']
def keyname(k): return re.sub(r'\s*\(.*\)$','',k).lower()
guide={}
for k,v in SAY.items():
    base=keyname(k); guide[base]=v
    m=re.search(r'\((.*)\)',k)
    if m and ' ' in m.group(1) and not '.' in m.group(1): guide[m.group(1).lower()]=v  # mano destra etc
terms=set(guide)|{w.lower() for w in IT}|set(EXTRA)|set(ONE)
terms={t.replace("'", "’") for t in terms}
music=sorted(terms,key=len,reverse=True)
names=sorted(NAMES,key=len,reverse=True)
RX=re.compile(r"(?<![\w’-])("+'|'.join(re.escape(t) for t in music)+r")(?![\w-])",re.I)
NX=re.compile(r"(?<![\w’-])("+'|'.join(re.escape(t) for t in names)+r")(?:’s)?(?![\w-])",re.I)
rows=json.load(open('lines.json')); occ=[]
for r in rows:
    for m in RX.finditer(r['text']): occ.append(dict(r,term=m.group(1),kind='music'))
    for m in NX.finditer(r['text']): occ.append(dict(r,term=m.group(1),kind='name'))
json.dump(occ,open('occ.json','w'),ensure_ascii=False)
c=collections.Counter((o['kind'],o['term'].lower()) for o in occ)
print(len(occ),'occurrences',len(c),'distinct')
for (k,t),n in sorted(c.items()): print(k,t,n)
json.dump(guide,open('guide.json','w'),ensure_ascii=False)
