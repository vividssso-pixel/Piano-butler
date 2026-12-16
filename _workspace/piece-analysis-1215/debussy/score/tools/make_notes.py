# notes.json from LilyPond's MIDI of the midi-only version of clair.ly (work/clair-midi.ly)
# [beat, length, midi, loudness 0-1, hand]  beat = dotted-crotchet beats from bar 1 beat 0; hand 0 = right, 1 = left
import os as _os
CDL=_os.environ.get('CDL_SCORE', _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import json, sys
sys.path.insert(0,CDL+'/tools')
from midilist import load
W=CDL+'/work/'
raw=load(W+'clair-midi.midi')          # (start_q, len_q, midi, vel, track, name), quavers
names={}
for s,d,p,v,t,n in raw: names[t]=n
# track -> voice: LilyPond writes one track per Voice in score order: red, green, blue, grey
order=sorted(names)
voice={order[0]:'red',order[1]:'green',order[2]:'blue',order[3]:'grey'}
HAND={'red':0,'green':0,'blue':1,'grey':1}
notes=[dict(q=round(s,4),d=round(d,4),p=p,v=voice[t],h=HAND[voice[t]]) for s,d,p,v,t,n in raw]
log=[]
def bar(q): return int(q//9)+1
# 1) hidden LH note in bar 51 (Mutopia's slur end point, not played)
keep=[]
for n in notes:
    if bar(n['q'])==51 and n['v']=='blue' and n['p']==92 and abs(n['q']%9-3)<1e-6:
        log.append('bar 51: dropped hidden LH Ab6 (engraving only)'); continue
    keep.append(n)
notes=keep
# 2) same pitch, same onset in two voices = one key played once
from collections import defaultdict
g=defaultdict(list)
for n in notes: g[(n['q'],n['p'])].append(n)
out=[]
for k,ns in sorted(g.items()):
    if len(ns)==1: out.append(ns[0]); continue
    hands={n['h'] for n in ns}
    b=bar(k[0])
    if hands=={0,1}:
        # bar 1: the cross-staff F4-Ab4 quaver is drawn in the RH beam but the LH plays and holds it (Fromont: tie in the LH)
        pick_h = 1 if b==1 else 0
        cand=[n for n in ns if n['h']==pick_h]
        why='LH holds it' if pick_h==1 else 'RH melody note shares the LH arpeggio note head'
    else:
        cand=ns; why='two voices of one hand share the note head'
    best=max(cand,key=lambda n:n['d'])
    out.append(best)
    log.append('bar %d q%.2f midi %d: %d copies -> kept %s (%s)'%(b,k[0]%9,k[1],len(ns),'RH' if best['h']==0 else 'LH',why))
notes=sorted(out,key=lambda n:(n['q'],n['p']))
# 2b) a tie is ONE note-on (her 16 Dec 20:59 "타이도 플레이할 때 첫번째음빼고 들리면 안돼"): LilyPond joins a tie inside one
#     voice, but where another voice shares the tied-to head (b33 RH G-flat5, b49 LH G-flat4) that voice's note would
#     strike the key again. Every engraved tie (tools/ties.ly) -> the note at the tied-to head is dropped and the note
#     that started the tie is held to the end of the chain. Listed in work/tie-drop.json (check_notes.py allows them).
sys.path.insert(0, _os.path.join(CDL, '..', '..', 'tools'))
from ties import ties_of
TIES = ties_of(CDL+'/clair.ly', 1/8)          # in quavers, as q
targets = {(round(b, 3), p) for a, b, p in TIES}
nxt = {(round(a, 3), p): round(b, 3) for a, b, p in TIES}
dropped = []
keep = []
for n in notes:
    if (round(n['q'], 3), n['p']) in targets:
        dropped.append([round(n['q'] / 3, 4), n['p']]); log.append('bar %d q%.2f midi %d: tied-to head, not struck again' % (bar(n['q']), n['q'] % 9, n['p'])); continue
    keep.append(n)
for n in keep:                                  # hold the first note to the end of its tie chain
    k = (round(n['q'], 3), n['p'])
    if k in nxt:
        e = nxt[k]
        while (e, n['p']) in nxt: e = nxt[(e, n['p'])]
        n['d'] = max(n['d'], round(e - n['q'], 4) + min(x['d'] for x in notes if round(x['q'], 3) == e and x['p'] == n['p']) if any(round(x['q'], 3) == e and x['p'] == n['p'] for x in notes) else n['d'])
notes = keep
json.dump(dropped, open(W + 'tie-drop.json', 'w'))
# 3) loudness from the printed dynamics (our mapping, see check-notes.md)
def dyn(q):
    b=q/9+1  # bar as real number
    pts=[(1,.30),(12.99,.30),(13.33,.36),(14,.34),(14.99,.28),(15,.30),(19,.32),(24.99,.62),(25,.60),(26.99,.36),
         (27,.30),(29,.30),(29.99,.42),(30.99,.36),(31,.40),(32.99,.42),(34.99,.46),(36.99,.60),(37,.62),(40.99,.78),
         (41,.80),(41.99,.80),(42.99,.48),(43,.30),(50.99,.30),(51,.22),(58.99,.24),(59,.28),(65.99,.28),(66,.27),(73,.12)]
    for (b0,v0),(b1,v1) in zip(pts,pts[1:]):
        if b0<=b<=b1: return v0+(v1-v0)*(b-b0)/(b1-b0) if b1>b0 else v1
    return .3
VOICE_ADJ={'red':.06,'green':-.03,'blue':-.04,'grey':.0}
res=[]
for n in notes:
    l=dyn(n['q'])+VOICE_ADJ[n['v']]
    res.append([round(n['q']/3,4), round(n['d']/3,4), n['p'], round(max(.05,min(1,l)),3), n['h']])
json.dump(res,open(CDL+'/notes.json','w'),separators=(',',':'))
open(W+'dedupe-log.txt','w').write('\n'.join(log)+'\n')
print(len(raw),'midi notes ->',len(res),'notes;', len(log),'log lines')
