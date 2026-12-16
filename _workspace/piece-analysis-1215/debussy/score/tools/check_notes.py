# Automatic check: notes.json vs LilyPond's own MIDI of the engraving file clair.ly (staff-level tracks)
import os as _os
CDL=_os.environ.get('CDL_SCORE', _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import json, sys
sys.path.insert(0,CDL+'/tools')
from midilist import load
from collections import Counter, defaultdict
N=json.load(open(CDL+'/notes.json'))
E=load(CDL+'/work/clair-check.midi')
tracks=sorted({e[4] for e in E}); staff={tracks[0]:'upper',tracks[-1]:'lower'} if len(tracks)>=2 else {}
# engraving events (by onset+pitch, any staff). Same pitch+onset in two voices sounds once -> set
eng=set((round(s*2)/2 if abs(s*2-round(s*2))<0.02 else round(s,2), p) for s,d,p,v,t,n in E)
mine=set((round(b*3*2)/2 if abs(b*3*2-round(b*3*2))<0.02 else round(b*3,2), p) for b,l,p,v,h in N)
known=set((round(b*3*2)/2 if abs(b*3*2-round(b*3*2))<0.02 else round(b*3,2), p) for b,p in json.load(open(CDL+'/work/tie-drop.json')))   # tied-to heads shared with another voice: not struck again (make_notes.py 2b)
# bar 51: the hidden LH A-flat6 has the same onset+pitch as the RH A-flat6, so the set already counts it once
extra_eng=sorted(eng-mine-known); extra_mine=sorted(mine-eng)
perbar=defaultdict(lambda:[0,0,0,0])
for q,p in eng:
    if (q,p) in known: continue
    perbar[int(q//9)+1][0]+=1
for b,l,p,v,h in N:
    perbar[int(b*3//9)+1][1]+=1
    perbar[int(b*3//9)+1][2 if h==0 else 3]+=1
lines=['bar | onsets+pitches in LilyPond MIDI of clair.ly | notes in notes.json (RH, LH) | match']
bad=0
for b in range(1,73):
    e,m,r,l=perbar[b]; ok='ok' if e==m else 'DIFF'
    if e!=m: bad+=1
    lines.append('%d | %d | %d (%d, %d) | %s'%(b,e,m,r,l,ok))
open(CDL+'/work/check-counts.txt','w').write('\n'.join(lines)+'\n')
print('bars differing:',bad,'| in engraving not in notes.json:',extra_eng[:10],'| in notes.json not in engraving:',extra_mine[:10])
print('total engraving events',len(eng)-len(known&eng),'notes.json',len(N))
