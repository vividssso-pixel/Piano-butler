# print notes.json per bar (pitch names with accidentals) and compare letters+octaves with the notehead reader
import json, re, difflib, sys
N=json.load(open('notes.json'))
SH=['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B']
def nm(m): return SH[m%12]+str(m//12-1)
def letter(name): return name[0]+name[-1]
# spelling-insensitive letter for comparing with reader: map midi to possible letters
LET={0:'CB',1:'CD',2:'D',3:'ED',4:'EF',5:'FE',6:'FG',7:'G',8:'AG',9:'A',10:'BA',11:'BC'}
def cands(m):
    o=m//12-1; out=[]
    for L in LET[m%12]:
        oo=o
        if m%12==11 and L=='C': oo=o+1
        if m%12==0 and L=='B': oo=o-1
        out.append(L+str(oo))
    return out
R={}
for line in open('heads_out.txt'):
    m=re.match(r'bar\s+(\d+) R:(.*)',line)
    if m: b=int(m.group(1)); R[b]={'R':[t.split(':')[1] for t in m.group(2).split()]}
    m=re.match(r'\s+L:(.*)',line)
    if m and line.startswith('       L:'): R[b]['L']=[t.split(':')[1] for t in m.group(1).split()]
for b in range(1,68):
    out=[]
    for h,H in ((0,'R'),(1,'L')):
        ns=[n for n in N if n[4]==h and 4*(b-1)-1e-6<=n[0]<4*b-1e-6]
        seq=[n[2] for n in ns]
        ours=[nm(m) for m in seq]
        rd=R.get(b,{}).get(H,[])
        # greedy match: ours note ok if reader has a candidate in sequence
        ok=0; j=0; miss=[]
        for m in seq:
            c=cands(m); k=j
            while k<len(rd) and rd[k] not in c: k+=1
            if k<len(rd): ok+=1; j=k+1
            else: miss.append(nm(m))
        flag='' if not miss else '  <-- reader lacks '+' '.join(miss)
        out.append(f"  {H}: {' '.join(ours)}{flag}")
    print(f"bar {b}"); print('\n'.join(out))
