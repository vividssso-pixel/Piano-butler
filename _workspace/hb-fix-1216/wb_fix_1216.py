# 16 Dec 2026 (nightly rooms run, Director's note 15:10; her 15:09): Workbook fixes at the source.
# Starts from wb-jan-src-1210.tgz's claude-0/st/*.pre-story.html (copied to /tmp/claude-0/st). Exact-once replacements.
import sys
ST='/tmp/claude-0/st/'
def rep(part, old, new):
    p=ST+part+'.pre-story.html'; s=open(p).read()
    n=s.count(old); assert n==1,(part,n,old[:80])
    open(p,'w').write(s.replace(old,new))

# ---- p. 66 Q1 Clean or muddy: three rows, three different answers (was clean, muddy, a gap, clean)
rep('expression',
 '<div class="row"><b>a change after every new chord</b><span class="tf"><b class="done2 ringd">clean</b>  ·  muddy  ·  a gap</span></div><div class="row"><b>the pedal held from C-E-G into F-A-C</b><span class="tf">clean  ·  muddy  ·  a gap</span></div><div class="row"><b>the pedal lifted before the new notes</b><span class="tf">clean  ·  muddy  ·  a gap</span></div><div class="row"><b>a change just after the new notes</b><span class="tf">clean  ·  muddy  ·  a gap</span></div>',
 '<div class="row"><b>the pedal held from C-E-G into F-A-C</b><span class="tf">clean  ·  <b class="done2 ringd">muddy</b>  ·  a gap</span></div><div class="row"><b>a change just after the new notes</b><span class="tf">clean  ·  muddy  ·  a gap</span></div><div class="row"><b>the pedal lifted before the new notes</b><span class="tf">clean  ·  muddy  ·  a gap</span></div>')
rep('expression','<tr><td>p. 66</td><td>Clean or muddy: clean, muddy, a gap, clean. ',
                 '<tr><td>p. 66</td><td>Clean or muddy: clean, a gap. ')

# ---- p. 114 Q4: play the motif the child found in 1 (C D E), not a different one
rep('shape','<p class="how">Play the motif C E D (crotchet, crotchet, minim), then the same shape starting on D, then on E. Tick a circle each day you do it.</p>',
 '<p class="how">Play the tune in 1 slowly. Then play its motif again starting on F, then on G. Tick a circle each day you do it.</p>')

# ---- p. 115 Q4: say that the answer starts on G again (the key: G F E D C)
rep('shape','<p class="how">The question is C D E F | G. Write the answer: step down from G, one note at a time, home to C.</p>',
 '<p class="how">The question is C D E F | G. Write the answer: start on G again, then step down one note at a time, home to C.</p>')

# ---- p. 87 Q4: made simple for 8-10, with the keys counted, and a model answer in the key
W,H,BW,BH=17,50,10.5,30
WH='CDEFGAB'; BL={0:'C♯',1:'D♯',3:'F♯',4:'G♯',5:'A♯'}
def kb(start, chord, label, kind, done=True):
    # white keys from `start` (a letter) for 9 keys; chord = 3 letters (in order, upwards)
    i0=WH.index(start); keys=[]  # semitone positions
    whites=[(i0+k)//7*12+[0,2,4,5,7,9,11][(i0+k)%7] for k in range(9)]
    names={}
    for k,p in enumerate(whites): names[p]=('w',k)
    for k in range(8):
        a=(i0+k)%7
        if a in BL: names[whites[k]+1]=('b',k)
    # chord semitones
    cs=[]; last=-1
    for c in chord:
        p=[q for q,(t,k) in names.items() if t=='w' and WH[(i0+k)%7]==c and q>last][0]; cs.append(p); last=p
    between=set(range(cs[0]+1,cs[1]))|set(range(cs[1]+1,cs[2]))
    cnt={}
    for g,(a,b) in enumerate([(cs[0],cs[1]),(cs[1],cs[2])]):
        for n,q in enumerate(range(a+1,b)): cnt[q]=(n+1)
    o=[f'<svg viewBox="-2 -16 {9*W+4} {H+20}" style="width:100%;height:auto">']
    for k,p in enumerate(whites):
        x=k*W; on=p in cs
        o.append(f'<rect x="{x}" y="0" width="{W}" height="{H}" fill="{"#e4572e" if on else "#fff"}" stroke="#26296b" stroke-width="1"/>')
        if on: o.append(f'<text x="{x+W/2}" y="{H-6}" font-size="10" font-weight="700" text-anchor="middle" fill="#fff" font-family="AH,Arial">{WH[(i0+k)%7]}</text>')
        if p in cnt: o.append(f'<text x="{x+W/2}" y="{H-6}" font-size="10" font-weight="700" text-anchor="middle" fill="#26296b" font-family="AH,Arial">{cnt[p]}</text>')
    for p,(t,k) in names.items():
        if t!='b': continue
        x=(k+1)*W-BW/2
        o.append(f'<rect x="{x}" y="0" width="{BW}" height="{BH}" fill="#26296b" stroke="#26296b" stroke-width="1" rx="1"/>')
        if p in cnt: o.append(f'<text x="{x+BW/2}" y="{BH-6}" font-size="9" font-weight="700" text-anchor="middle" fill="#fff" font-family="AH,Arial">{cnt[p]}</text>')
    # brackets over the two gaps
    def xc(p):
        t,k=names[p]; return k*W+W/2 if t=='w' else (k+1)*W
    for (a,b),n in zip([(cs[0],cs[1]),(cs[1],cs[2])],[cs[1]-cs[0]-1,cs[2]-cs[1]-1]):
        x1,x2=xc(a)+3,xc(b)-3
        o.append(f'<path d="M{x1} -4 V-8 H{x2} V-4" fill="none" stroke="#26296b" stroke-width="1"/>')
        o.append(f'<text x="{(x1+x2)/2}" y="-10" font-size="10" font-weight="700" text-anchor="middle" fill="#26296b" font-family="AH,Arial">{n}</text>')
    o.append('</svg>')
    n1,n2=cs[1]-cs[0]-1,cs[2]-cs[1]-1
    return (f'<div style="flex:1 1 0;min-width:0;text-align:center">{"".join(o)}'
            f'<div style="font-size:14px;margin-top:3px;line-height:1.35"><b>{" ".join(chord)}</b>: <b style="color:#e4572e">{n1} + {n2}</b><br><b>{kind}</b></div></div>'), (n1,n2)
k1,c1=kb('C','CEG','','major'); k2,c2=kb('D','DFA','','minor'); k3,c3=kb('A','BDF','','diminished')
assert (c1,c2,c3)==((3,2),(2,3),(2,2)),(c1,c2,c3)
# the other four, checked by the same counting
for st,ch,want in [('F','FAC',(3,2)),('G','GBD',(3,2)),('E','EGB',(2,3)),('A','ACE',(2,3))]:
    assert kb(st,ch,'','')[1]==want,(ch,kb(st,ch,'','')[1])
OLDQ4=('<div class="ex2" data-u="x-H3-3" data-op="0"><div class="eh"><span class="en">7</span><b>Say it</b><span class="el">★<span class="so">★★</span></span></div>'
 '<p class="how">Why are three chords in a major key major, three minor and one diminished? Hint: count the keys between.</p>'
 '<span class="wl" style="display:block;width:100%;height:30px"></span><span class="wl" style="display:block;width:100%;height:30px"></span><span class="wl" style="display:block;width:100%;height:30px"></span></div>')
NEWQ4=('<div class="ex2" data-u="x-H3-3" data-op="0"><div class="eh"><span class="en">7</span><b>Count the keys</b><span class="el">★★<span class="so">★</span></span></div>'
 '<p class="how">Every triad in C major is a note, skip one, a note, skip one, a note, on white keys only. Count every key in between, black and white: three different counts make three kinds of chord.</p>'
 f'<div style="display:flex;gap:26px;margin:14px 6px 4px">{k1}{k2}{k3}</div>'
 '<p class="how" style="margin-top:8px!important">Now count F A C, G B D, E G B and A C E. Write each one in its row. The first of each row is done.</p>'
 '<table class="ht bld"><colgroup><col style="width:34%"/><col style="width:22%"/><col style="width:22%"/><col style="width:22%"/></colgroup>'
 '<thead><tr><th>Kind</th><th>Chord</th><th>Chord</th><th>Chord</th></tr></thead><tbody>'
 '<tr><td><b>major</b> (3 + 2)</td><td><b class="done2">C E G</b></td><td><span class="al"></span></td><td><span class="al"></span></td></tr>'
 '<tr><td><b>minor</b> (2 + 3)</td><td><b class="done2">D F A</b></td><td><span class="al"></span></td><td><span class="al"></span></td></tr>'
 '<tr><td><b>diminished</b> (2 + 2)</td><td><b class="done2">B D F</b></td><td></td><td></td></tr></tbody></table>'
 '<p class="how" style="margin-top:10px!important">Why do the counts change? There is no black key between E and F, or between '
 '<span class="wl" style="width:44px"></span> and <span class="wl" style="width:44px"></span>.</p></div>')
rep('chords',OLDQ4,NEWQ4)
rep('harmony','<tr><td>p. 87</td><td>V and vii°: A C♯ E · B D F · F♯ A C. Check it: T, F, T, T.</td></tr>',
 '<tr><td>p. 87</td><td>V and vii°: A C♯ E · B D F · F♯ A C. Check it: T, F, T, T. Count the keys: major F A C, G B D · minor E G B, A C E (either order). No black key between B and C. Model answer: the keys between the notes are not always the same, because there is no black key between E and F or between B and C, so three triads count 3 + 2 (major), three count 2 + 3 (minor) and B D F counts 2 + 2 (diminished).</td></tr>')
print('ok')
