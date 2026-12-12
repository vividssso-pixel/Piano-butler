# her 12 Dec 13:45 (claude/idea-queue.md, Chords book): (3) No. 4's primary chords in all twelve major keys, the Scales book's way,
# and (4) one page "Built on the scale" before "Three chords, one place". Exec'd by clean.py (CHORDS_1212) with clean() and spage().
# Every note name is computed here from the key (kb2.spell), never typed; the asserts check each chord against the key's own major scale.
import sys; sys.path.insert(0,'/tmp/claude-0/sc')
from kb2 import kb2 as _k2, spell as _sp, pc_of as _pc, LET as _L, PC as _PC
_N,_R='#26296b','#e4572e'
KEYS12=['C','D','E','F','G','A','B','D♭','E♭','G♭','A♭','B♭']   # the Scales book's order: the seven white keys, then the black-key family
_MAJ=[0,2,4,5,7,9,11]
def _scale(k): return [_sp(k,_MAJ[d],d) for d in range(7)]
# left hand, moved close, as on p. 11: I = 1 3 5 (5 3 1); IV = 1 4 6 (5 2 1); V7 = 7 4 5 below and around the home note (5 2 1)
_CH=[('I','Tonic',[0,4,7],[0,2,4],[5,3,1]),('IV','Subdominant',[0,5,9],[0,3,5],[5,2,1]),('V7','Dominant',[-1,5,7],[-1,3,4],[5,2,1])]
def _name(k,rn): return {'I':k,'IV':_sp(k,5,3),'V7':_sp(k,7,4)+'7'}[rn]
def _notes(k,steps,degs): return [_sp(k,s,d) for s,d in zip(steps,degs)]
def _check():
    for k in KEYS12:
        sc=_scale(k)
        assert len(set(x[0] for x in sc))==7, (k,sc)                       # seven letters, each once
        for rn,_,st,dg,f in _CH:
            nn=_notes(k,st,dg); assert all(x in sc for x in nn),(k,rn,nn,sc)   # every note is in the key's scale
        # chord roots: IV on note 4, V7 on note 5
        assert _name(k,'IV')==sc[3] and _name(k,'V7')[:-1]==sc[4],(k,)
_check()
def _pic(k,st,dg,f,H=96,root=None):
    # the keyboard starts one white key below the home note's letter, so V7's lowest note (note 7) fits
    base=_L[(_L.index(k[0])-1)%7]; off=(_pc(k)-_PC[base])%12
    return _k2(base,f,[x+off for x in st],[x+1 for x in dg],W=24,H=H,nw=8,mode='fingers',root=root)   # her 12 Dec 19:28: the ring on the chord's root
_TON='<span style="display:block;font-family:CV,cursive;font-size:21px;font-weight:700;color:#e4572e;line-height:1.05;margin-top:2px">{}</span>'
def _pair(k1,k2):
    # two keys side by side, each a column of I, IV, V7 as on p. 11 (three rows, the same height, spread to the foot)
    cell=lambda k,rn,sub,st,dg,f: f'<div class="cc"><b>{_name(k,rn)} · {rn}{_TON.format(sub)}</b>{_pic(k,st,dg,f,root=_name(k,rn).rstrip("7"))}</div>'
    head=f'<div class="grp">{k1} major</div><div class="grp">{k2} major</div>'
    rows=''.join(cell(k1,*c)+cell(k2,*c) for c in _CH)
    return f'<div class="k12p">{head}{rows}</div>'
TW_CSS=('<style>.k12p{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:auto repeat(3,1fr);column-gap:56px;align-items:center;margin:0 0 8px}'
        '.k12p .cc svg{max-height:none!important;width:100%!important;height:auto!important}.k12p .grp{margin:6px 0 0}</style>')
def twelve_pages(clean,spage,title='Three chords, one place'):
    out=[]
    for i in range(0,12,2):
        top=f'<div class="ftab">10 <span>· continued</span></div><h1 class="sh" style="font-size:30px">{title}</h1>'
        if i==0: top+='<div class="tryl">In every major key <span class="hand2" style="font-size:20px">(left hand: I 5 3 1 · IV 5 2 1 · V7 5 2 1)</span><br><span class="hand2" style="font-size:20px">the pale ring marks the chord’s root</span></div>'
        out.append(clean(spage(TW_CSS+top+_pair(KEYS12[i],KEYS12[i+1]),0,'SCALES AND CHORDS · BOOK')))
    return out
# (4) Built on the scale: the C major scale on the keys, numbered 1 to 7, a three-note chord stacked on each note; I, IV and V (V7) picked out
def _built_svg():
    W=88; H=150; x0=6; n=7; top=230; bh=40; gap=7
    o=f'<svg viewBox="0 0 {n*W+12} {top+H+8}" style="width:100%;height:auto;display:block">'
    sc=_scale('C'); pick={0:('I','Tonic'),3:('IV','Subdominant'),4:('V7','Dominant')}
    for d in range(7):
        cx=x0+d*W+W/2; hot=d in pick
        stack=[sc[(d+2*j)%7] for j in range(3)]+([sc[(d+6)%7]] if d==4 else [])
        for j,nm in enumerate(stack):
            y=top-10-(j+1)*(bh+gap)+gap
            seventh=(j==3)
            if seventh: o+=f'<rect x="{cx-W*0.36}" y="{y}" width="{W*0.72}" height="{bh}" rx="7" fill="#fff" stroke="{_R}" stroke-width="2" stroke-dasharray="5 4"/><text x="{cx}" y="{y+bh*0.68}" text-anchor="middle" font-family="AH" font-size="21" font-weight="800" fill="{_R}">{nm}</text>'
            elif hot: o+=f'<rect x="{cx-W*0.36}" y="{y}" width="{W*0.72}" height="{bh}" rx="7" fill="{_N}"/><text x="{cx}" y="{y+bh*0.68}" text-anchor="middle" font-family="AH" font-size="21" font-weight="800" fill="#fff">{nm}</text>'
            else: o+=f'<rect x="{cx-W*0.36}" y="{y}" width="{W*0.72}" height="{bh}" rx="7" fill="#fff" stroke="#c9cbe0" stroke-width="1.6"/><text x="{cx}" y="{y+bh*0.68}" text-anchor="middle" font-family="AH" font-size="21" font-weight="700" fill="#8f91b5">{nm}</text>'
        if hot:
            rn,sub=pick[d]; h=len(stack)
            ly=top-10-h*(bh+gap)+gap-14
            o+=f'<text x="{cx}" y="{ly}" text-anchor="middle" font-family="PF,serif" font-size="27" font-weight="700" fill="{_R}">{rn}</text>'
    # the keyboard: C to B, the scale's seven notes numbered on their keys
    for d in range(7):
        x=x0+d*W; o+=f'<rect x="{x}" y="{top}" width="{W}" height="{H}" fill="#fff" stroke="{_N}" stroke-width="1.6"/>'
    for d in range(6):
        if 'CDEFGAB'[d] in 'CDFGA': o+=f'<rect x="{x0+(d+1)*W-W*0.3}" y="{top}" width="{W*0.6}" height="{H*0.58}" rx="3" fill="{_N}"/>'
    for d in range(7):
        cx=x0+d*W+W/2; hot=d in pick
        o+=f'<circle cx="{cx}" cy="{top+H*0.74}" r="15" fill="{_N if hot else "#fff"}" stroke="{_N}" stroke-width="1.8"/><text x="{cx}" y="{top+H*0.74+6}" text-anchor="middle" font-family="AH" font-size="17" font-weight="800" fill="{"#fff" if hot else _N}">{d+1}</text>'
        o+=f'<text x="{cx}" y="{top+H-12}" text-anchor="middle" font-family="AH" font-size="15" font-weight="700" fill="{_N}">{sc[d]}</text>'
    return o+'</svg>'
def built_page(clean,spage):
    css=('<style>.bscale{flex:1;display:flex;flex-direction:column;justify-content:center;margin:0 0 8px}.bscale .bnames{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:26px 0 0}'
         '.bscale .bnames>div{border:2px solid #26296b;border-radius:10px;padding:12px 14px;background:#f6f5fa}.bscale .bnames b{display:block;font:800 19px AH,sans-serif;color:#26296b}'
         '.bscale .bnames span{display:block;font-family:CV,cursive;font-size:24px;font-weight:700;color:#e4572e;line-height:1.1}.bscale .bnames p{margin:4px 0 0;font-size:16px;color:#26296b}</style>')
    sc=_scale('C'); tri=lambda d: ' '.join(sc[(d+2*j)%7] for j in range(3))
    names=''.join(f'<div><b>{rn}</b><span>{sub}</span><p>{notes}</p></div>' for rn,sub,notes in (('I','Tonic',tri(0)),('IV','Subdominant',tri(3)),('V7','Dominant',tri(4)+' '+sc[3])))
    body=(f'<div class="ftab">10 <span>· the scale</span></div><h1 class="sh">Built on the scale</h1>'
          '<p class="do">On every note of the C major scale, stack a chord: <b>play one, skip one, play one</b>. The chords on notes <b>1</b>, <b>4</b> and <b>5</b> are the three you will use most. V7 adds one more note on top.</p>'
          f'{css}<div class="bscale">{_built_svg()}<div class="bnames">{names}</div></div>')
    return clean(spage(body,0,'SCALES AND CHORDS · BOOK'))
