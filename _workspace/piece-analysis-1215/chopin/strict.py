# stricter cross-check: reader letter+octave -> pitch with the key signature (Bb Eb Ab Db); list notes where ours != reader
import json, re
N=json.load(open('notes.json'))
SH=['C','Db','D','Eb','E','F','Gb','G','Ab','A','Bb','B']
def nm(m): return SH[m%12]+str(m//12-1)
BASE={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def kp(n):
    L=n[0]; o=int(n[1:]); p=12*(o+1)+BASE[L]
    if L in 'BEAD': p-=1
    return p
R={}
for line in open('heads_out.txt'):
    m=re.match(r'bar\s+(\d+) R:(.*)',line)
    if m: b=int(m.group(1)); R[b]={'R':[t.split(':')[1] for t in m.group(2).split()]}
    if line.startswith('       L:'): R[b]['L']=[t.split(':')[1] for t in line[9:].split()]
for b in range(1,68):
    for h,H in ((0,'R'),(1,'L')):
        seq=[n[2] for n in N if n[4]==h and 4*(b-1)-1e-6<=n[0]<4*b-1e-6]
        rd=[kp(x) for x in R.get(b,{}).get(H,[])]
        bad=[]; j=0
        for m in seq:
            k=j
            while k<len(rd) and rd[k]!=m: k+=1
            if k<len(rd): j=k+1
            else: bad.append(nm(m))
        if bad: print(b,H,'ours:',' '.join(nm(m) for m in seq),'| reader(key):',' '.join(nm(p) for p in rd),'| unmatched:',' '.join(bad))
