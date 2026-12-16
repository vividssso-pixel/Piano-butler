# tempo.json (with our rubato) and tempo-steady.json; beats = dotted crotchets, 3 per bar, 216 in all
import os as _os
CDL=_os.environ.get('CDL_SCORE', _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import json
BASE=42.0
# keyframes: (bar as real number, bpm) -- linear in between.  bar 1.0 = first beat, 73.0 = end
K=[(1,42),(14.5,42),(15,44),(18.5,43),(19,44),(24.5,54),(25,48),(26.9,42),
   (27,52),(36.9,54),(37,56),(40.9,60),(41,52),(42.9,46),(43,44),(48.9,44),(49,43),(50.9,39),
   (51,42),(58.9,41),(59,42),(64,41),(65.9,37),(66,40),(70,36),(73,28)]
def bpm_at(x):
    for (b0,v0),(b1,v1) in zip(K,K[1:]):
        if b0<=x<=b1: return v0+(v1-v0)*(x-b0)/(b1-b0)
    return K[-1][1]
# breaths (phrase ends) and stretches (high points): bar -> (beat 1-3, factor on that beat's tempo)
BREATH={2:[(3,.90)],4:[(3,.85)],6:[(3,.92)],8:[(3,.82)],10:[(3,.93)],12:[(3,.93)],14:[(3,.80)],
        16:[(3,.92)],18:[(3,.85)],22:[(3,.95)],26:[(2,.90),(3,.80)],28:[(3,.93)],30:[(3,.92)],32:[(3,.92)],
        34:[(3,.90)],36:[(3,.88)],38:[(3,.93)],40:[(3,.92)],
        41:[(1,.88),(2,.92)],42:[(3,.82)],44:[(3,.92)],46:[(3,.90)],48:[(3,.88)],50:[(3,.82)],
        52:[(3,.92)],54:[(3,.85)],56:[(3,.92)],58:[(3,.80)],60:[(3,.93)],62:[(3,.88)],65:[(3,.85)],
        25:[(1,.90),(2,.92)],24:[(3,.92)],72:[(1,.85),(2,.80),(3,.75)]}
# give-and-take inside each two-bar phrase (review 16 Dec: "With rubato" must be heard): a little held back at the start,
# moving on in the middle, easing at the end; factor on each beat's speed, bars paired 1-2, 3-4, ... (the breaths above
# come on top). The last bar keeps only its own slowing.
SWAY=[0.90,1.04,1.10,1.08,1.00,0.93]
def make(rubato):
    t=0.0; mp=[[0,0.0]]
    for k in range(216):
        bar=k//3+1; bt=k%3+1
        if rubato:
            v=bpm_at(bar+(bt-1)/3+1/6)
            for b,f in BREATH.get(bar,[]):
                if b==bt: v*=f
            if bar<72: v*=SWAY[((bar-1)%2)*3+bt-1]
        else: v=BASE
        t+=60.0/v
        mp.append([k+1, round(t,4)])
    return {'base_bpm':BASE,'map':mp}
r=make(True); s=make(False)
json.dump(r,open(CDL+'/tempo.json','w'))
json.dump(s,open(CDL+'/tempo-steady.json','w'))
print('rubato total %.1f s, steady %.1f s'%(r['map'][-1][1], s['map'][-1][1]))
# per-section average for tempo.md
secs=[(1,14),(15,18),(19,24),(25,26),(27,36),(37,40),(41,42),(43,50),(51,58),(59,65),(66,72)]
for a,b in secs:
    t0=r['map'][(a-1)*3][1]; t1=r['map'][b*3][1]
    print('bars %d-%d: %.1f s, avg %.1f beats/min'%(a,b,t1-t0, (b-a+1)*3*60/(t1-t0)))
