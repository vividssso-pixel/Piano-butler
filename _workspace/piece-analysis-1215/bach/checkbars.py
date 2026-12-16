# Sanity check: every bar of body.ly, every hand and every voice inside << ... \\ ... >>, lasts exactly 4 crotchets.
# (LilyPond's own bar checks cover the main voice; this also checks each branch of a two-voice passage.)
import re
from fractions import Fraction as F
src=open('body.ly').read().split('% --- score ---')[0]
src=re.sub(r'%[^\n]*','',src); src=re.sub(r'\\bar "[^"]*"','',src)
def parts(name):
    m=re.search(name+r' = \{(.*?)\n\}' if False else name+r' = \{', src); i=m.end(); depth=1; j=i
    while depth:
        if src[j]=='{': depth+=1
        elif src[j]=='}': depth-=1
        j+=1
    return src[i:j-1]
NOTE=re.compile(r'(?:<[^>]*>|[a-g](?:es|is|eses|isis)?[\',]*!?|[rs])(\d+)?(\.*)')
def dur(seq, last=[F(1,4)]):
    # returns total length in whole notes of a flat sequence (handles \T{...}, <<{}\\{}>> -> max, with per-branch check)
    total=F(0); i=0; errs=[]
    while i<len(seq):
        if seq.startswith('\\T',i):
            k=seq.index('{',i); d=1; j=k+1
            while d:
                d+= {'{':1,'}':-1}.get(seq[j],0); j+=1
            t,e=dur(seq[k+1:j-1]); total+=t*F(2,3); errs+=e; i=j; continue
        if seq.startswith('<<',i):
            d=1; j=i+2
            while d:
                if seq.startswith('<<',j): d+=1; j+=2; continue
                if seq.startswith('>>',j): d-=1; j+=2; continue
                j+=1
            inner=seq[i+2:j-2]
            br=re.split(r'\\\\|\\new Voice',inner)
            ls=[dur(b)[0] for b in br]
            if len(set(ls))>1: errs.append(('branches differ',ls))
            total+=max(ls); i=j; continue
        if seq[i]=='\\':
            m=re.match(r'\\[A-Za-z]+',seq[i:]); w=m.group(0); i+=len(m.end().__str__()) if False else len(w)
            if w in ('\\clef','\\bar'):
                m2=re.match(r'\s*("[^"]*"|\w+)',seq[i:]); i+=m2.end()
            if w=='\\ornAcc':
                m2=re.match(r'\s*\\\w+',seq[i:]); i+=m2.end()
            continue
        m=NOTE.match(seq,i)
        if m and (i==0 or not seq[i-1].isalpha()):
            if m.group(1): last[0]=F(1,int(m.group(1)))*(2-F(1,2**len(m.group(2))))
            total+=last[0]; i=m.end(); continue
        i+=1
    return total,errs
bad=0
for hand in ('rh','lh'):
    bars=[b for b in parts(hand).split('|') if b.strip()]
    assert len(bars)==40,(hand,len(bars))
    for n,b in enumerate(bars,1):
        t,e=dur(b.replace('\\global',''))
        if t!=1 or e: bad+=1; print(hand,n,t,e)
print('bars checked: 2 x 40; problems:',bad)
