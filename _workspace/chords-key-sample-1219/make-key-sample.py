"""One SAMPLE page of a Chords book arranged by key (plan 3, claude/director-queue-2026-12-18.md). A sketch: no book file is changed.
   python3 make-key-sample.py <sc folder of scale-chord-src-2026-12-12c.tgz> <out folder> [key]
   Keyboards: the Chords book's own kb2.py. Fonts and page frame: its cleanbook-chords.html. Note names are computed from the key."""
import sys,re,os
sc,out=sys.argv[1],sys.argv[2]; K=sys.argv[3] if len(sys.argv)>3 else 'C'
sys.path.insert(0,sc)
import kb2 as k
h=open(os.path.join(sc,'cleanbook-chords.html')).read()
fonts=''.join(re.findall(r'@font-face\{.*?\}',h,re.S))
MAJ=[0,2,4,5,7,9,11]; scale=[k.spell(K,MAJ[d],d) for d in range(7)]
assert len({n[0] for n in scale})==7
NUM=['I','ii','iii','IV','V','vi','vii°']; NAME=['Tonic','Supertonic','Mediant','Subdominant','Dominant','Submediant','Leading note']
KIND={(4,7):('major',''),(3,7):('minor','m'),(3,6):('diminished','°')}
def steps(d,n=3): return [(MAJ[(d+2*j)%7]+12*((d+2*j)//7))-MAJ[d] for j in range(n)]
cells=''; kinds=[]
for d in range(7):
    st=steps(d); kind,suf=KIND[tuple(st[1:])]; kinds.append(kind); root=scale[d]
    notes=[scale[(d+2*j)%7] for j in range(3)]
    assert notes==[k.spell(root,s,g) for s,g in zip(st,(0,2,4))],(root,notes)
    pic=k.kb2(root,[1,3,5],st,[0,2,4],nw=5 if len(root)==1 else 6,H=94)
    cells+=f'<div class="c{" hot" if d in (0,3,4) else ""}"><div class="lb"><b>{root}{suf}</b><i>{NUM[d].replace("°","<em>°</em>")}</i></div><div class="nm">{NAME[d]}</div>{pic}</div>'
assert kinds==['major','minor','minor','major','major','minor','diminished']
g=lambda q:' · '.join(NUM[d] for d in range(7) if kinds[d]==q)
cells+=f'<div class="c key"><p><b>Major</b>{g("major")}</p><p><b>Minor</b>{g("minor")}</p><p><b>Diminished</b>{g("diminished")}</p></div>'
# the left hand, moved close: the Chords book No. 4 (chords1212.py _CH): I 5 3 1, IV 5 2 1, V7 5 2 1
base=k.LET[(k.LET.index(K[0])-1)%7]; off=(k.pc_of(K)-k.PC[base])%12
CH=[(K,'I',[0,4,7],[0,2,4],[5,3,1]),(scale[3],'IV',[0,5,9],[0,3,5],[5,2,1]),(scale[4]+'7','V7',[-1,5,7],[-1,3,4],[5,2,1])]
three=''
for nm,rn,st,dg,f in CH:
    nn=[k.spell(K,s,x) for s,x in zip(st,dg)]; assert all(n in scale for n in nn)
    three+=(f'<div class="c hot"><div class="lb"><b>{nm}</b><i>{rn}</i><span>{" ".join(nn)}</span></div>'
            +k.kb2(base,f,[x+off for x in st],[x+1 for x in dg],W=24,H=92,nw=8,mode='fingers',root=nm.rstrip('7'))+'</div>')
line=lambda a:'<div class="ln">'+''.join(f'<span>{x}<small>{n}</small></span>' for x,n in a)+'</div>'
I,IV,V=('I',K),('IV',scale[3]),('V7',scale[4]+'7')
v7=[scale[4],scale[6],scale[1],scale[3]]
lines=line([I,V,I])+line([I,IV,V,I])+f'<p>{scale[4]}7 is {" ".join(v7)}.<br>The {v7[2]} is left out.</p>'
# the arpeggio, one octave: the Chords book No. 5 (its rule: middle note white = LH 4, black = LH 3). The book has the seven white keys only.
assert len(K)==1,'No arpeggio fingering for black-key keys in the Chords book: needs a source she names'
third=scale[2]; lh=[5,3 if len(third)>1 else 4,2,1]; rh=[1,2,3,5]
arp=''.join(f'<div class="c"><div class="lb"><span class="h">{t}</span></div>{k.kb2(K,f,[0,4,7,12],[0,2,4,7],H=74,nw=8,mode="fingers",root=K)}</div>' for t,f in (('Left hand',lh),('Right hand',rh)))
css='''*{box-sizing:border-box}@page{size:A4;margin:0}body{margin:0;background:#fff;color:#26296b;font-family:AH,sans-serif}
.pg{width:794px;height:1122px;padding:42px 58px 0;position:relative;overflow:hidden;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;font-size:9.5px;font-weight:700;letter-spacing:.16em;color:#6d6f9c}.rule{height:5px;border-top:1.5px solid #26296b;border-bottom:.6px solid #26296b;margin:7px 0 14px}
h1{font:700 38px/1.1 PF,serif;margin:0 0 16px}.main{flex:1;display:flex;flex-direction:column;justify-content:space-between;margin-bottom:64px}
h2{font:700 18px AH;margin:0 0 12px;padding-top:9px;border-top:1.5px solid #26296b}h2 span{font-weight:400;font-size:15px;color:#4a4d86;margin-left:8px}
.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px 24px}.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.g2{display:grid;grid-template-columns:1fr 1fr;gap:40px}
.lb{display:flex;align-items:baseline;gap:8px;line-height:1.2}.lb b{font-size:19px}.lb i{font:700 19px PF,serif;color:#4a4d86}.hot .lb i{color:#e4572e}.lb em{font:700 19px AH}.lns p{margin:0 0 0 auto;font-size:15px;line-height:1.4;align-self:center}.lb span{margin-left:auto;font-size:15px;font-weight:700}.lb .h{margin:0}
.nm{font-size:14px;color:#4a4d86;margin:0 0 5px}.c svg{display:block;width:100%;height:auto}.g3 .lb,.g2 .lb{margin-bottom:6px}
.key{border-left:3px solid #e4572e;padding-left:14px;display:flex;flex-direction:column;justify-content:center;gap:7px}.key p{margin:0;font-size:16px}.key b{display:block;font-size:14px}
.lns{display:flex;gap:30px;margin-top:16px}.ln{display:flex;gap:8px}.ln span{border:1.6px solid #26296b;border-radius:8px;min-width:58px;text-align:center;font:700 19px/1.2 PF,serif;padding:4px 8px}.ln small{display:block;font:700 14px AH}
.foot{position:absolute;left:58px;right:58px;bottom:28px;text-align:center;font-size:13px;color:#4a4d86}'''
page=f'''<section class="pg"><div class="top"><span>THE PIANO BUTLER</span><span>CHORDS</span></div><div class="rule"></div><h1>The chords in {K} major</h1><div class="main">
<div><h2>A chord on every note<span>right hand 1 3 5 · left hand 5 3 1</span></h2><div class="g4">{cells}</div></div>
<div><h2>The three main chords<span>left hand, close together · the numbers are the fingers</span></h2><div class="g3">{three}</div><div class="lns">{lines}</div></div>
<div><h2>The {K} major arpeggio<span>one octave</span></h2><div class="g2">{arp}</div></div></div>
<div class="foot">The pale ring marks the note each chord is named after.</div></section>'''
slug=K.replace('♭','-flat').replace('♯','-sharp').lower()
open(f'{out}/chords-in-{slug}-major.html','w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The chords in {K} major</title><style>{fonts}{css}</style></head><body>{page}</body></html>')
print(scale,[(c[1],c[0],c[4]) for c in CH],lh,rh)
