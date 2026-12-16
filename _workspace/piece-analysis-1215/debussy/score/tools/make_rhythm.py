import os as _os
CDL=_os.environ.get('CDL_SCORE', _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import json, sys
sys.path.insert(0,CDL+'/tools')
from midilist import load
N=json.load(open(CDL+'/notes.json'))
raw=load(CDL+'/work/clair-midi.midi')
tr=sorted({r[4] for r in raw}); V={tr[0]:'RH upper',tr[1]:'RH lower',tr[2]:'LH upper',tr[3]:'LH lower'}
NAMES=['C','D♭','D','E♭','E','F','G♭','G','A♭','A','B♭','C♭']   # D-flat major spelling (B = C♭)
def nm(p,bar=None):
    if bar is not None and 37<=bar<=42 or bar==36:
        return ['C','C♯','D','D♯','E','F','F♯','G','G♯','A','A♯','B'][p%12]+str(p//12-1)
    n=NAMES[p%12]; o=p//12-1
    if n=='C♭': o+=1
    return n+str(o)
def q(x): return round(x*3*2)/2
# floating: RH notes starting off a big beat, held over the next big beat (bars 1-8, 51-58)
floating=[]
for b,l,p,v,h in N:
    if h!=0: continue
    s=q(b); bar=int(s//9)+1
    if not (1<=bar<=8 or 51<=bar<=58): continue
    pos=s-(bar-1)*9
    if abs(pos/3-round(pos/3))<1e-6: continue
    nxt=(int(s//3)+1)*3
    if s+q(l)>nxt+1e-6:
        floating.append({'bar':bar,'pos_quavers':pos,'len_quavers':q(l),'pitch':nm(p),'midi':p,
                         'held_over_big_beat': int((nxt-(bar-1)*9)//3)+1 if nxt-(bar-1)*9<9 else '1 of bar %d'%(bar+1)})
# merge chords
fl={}
for f in floating:
    k=(f['bar'],f['pos_quavers'],f['len_quavers'])
    fl.setdefault(k,dict(f,pitch=[] ,midi=[]))
    fl[k]['pitch'].append(f['pitch']); fl[k]['midi'].append(f['midi'])
floating=list(fl.values())
# duplets: per voice, a big beat whose onsets are exactly {0, 1.5} quavers from the beat
from collections import defaultdict
on=defaultdict(set)
for s,d,p,v,t,n in raw: on[(V[t],int(round(s,4)//3))].add(round(s-int(round(s,4)//3)*3,4))
dup=[]
for (voice,beat),ons in sorted(on.items(),key=lambda x:(x[0][1],x[0][0])):
    if ons=={0.0,1.5} or ons=={1.5}:
        bar=beat//3+1
        dup.append({'bar':bar,'big_beat':beat%3+1,'voice':voice,'hand':'RH' if voice.startswith('RH') else 'LH',
                    'first_of_pair_is_rest_or_tied': ons=={1.5}})
dup.append({'bar':18,'big_beat':2,'voice':'RH upper','hand':'RH','first_of_pair_is_rest_or_tied':False,'note':'added by hand: the grace note (E♭) hides it from the automatic search'})
dup.sort(key=lambda d:(d['bar'],d['big_beat'],d['voice']))
NOTATION={19:'printed as one group of 6 quavers over the bar (Fromont); three duplets',21:'group of 6 quavers (Fromont); three duplets',
          23:'group of 6 quavers (Fromont); three duplets',30:'RH lower line written as two dotted quavers',
          33:'melody written as 4 quavers over two big beats (Fromont); Schirmer prints them as duplets'}
for d in dup:
    d['printed']=NOTATION.get(d['bar'],'"2" duplet sign (two quavers in the time of three)')
# arpeggio: big beats where one hand plays 6 semiquavers (or 5 + a quaver)
arp=defaultdict(list)
for (voice,beat),ons in on.items():
    if voice.startswith('LH') and len([o for o in ons if abs(o*2-round(o*2))<1e-6])>=5 and 0.5 in ons:
        arp[beat//3+1].append(beat%3+1)
arp={b:sorted(set(v)) for b,v in sorted(arp.items())}
out={
 'units':'bars 1-72; positions in quavers 0-8 inside a 9/8 bar; big beat = dotted crotchet = 3 quavers',
 'compound':{
   'what':'9/8: three big beats in a bar, each a dotted crotchet that splits into three quavers',
   'plainest':[{'bars':[27,28],'hand':'LH','why':'the left hand\'s low notes fall on each big beat (D♭, F, A♭ in bar 27), one dotted crotchet each, while six semiquavers flow above'},
               {'bars':[20],'hand':'RH','why':'a quaver rest, then eight quaver chords: you can hear the quavers in threes, 1-2-3, 4-5-6, 7-8-9'},
               {'bars':[45,46],'hand':'RH','why':'the lower line moves in plain quavers in two groups of three (D♭ B♭ D♭, B♭ C E♭)'}],
   'examples':[[27,28],[43,44]]},
 'floating':{'what':'right-hand notes that start between big beats and are held over the next big beat',
   'items':floating,'examples':[[1,2],[3,4]]},
 'duplets':{'what':'two notes in the time of three quavers (one big beat cut in two)','items':dup,'examples':[[3,3],[15,16]]},
 'arpeggio':{'what':'flowing left-hand semiquavers, 6 to a big beat (sometimes 5 and a quaver)','grouping':'6 semiquavers per big beat',
   'bars_with_6_semiquavers_in_a_LH_big_beat':arp,'main_spans':[[27,36],[37,42],[66,71]],'examples':[[27,28],[66,67]]},
}
json.dump(out,open(CDL+'/rhythm.json','w'),ensure_ascii=False,indent=1)
print(len(floating),'floating;',len(dup),'duplet beats;',list(arp)[:40])
for f in floating: print(f['bar'],f['pos_quavers'],f['len_quavers'],f['pitch'],f['held_over_big_beat'])
