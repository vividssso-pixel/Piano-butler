# Generate clair.ly, clair-fromont-breaks.ly and work/clair-midi.ly from work/body.ly (+ pedal.json if present)
import os as _os
CDL=_os.environ.get('CDL_SCORE', _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import json, os
D=CDL+''
body=open(D+'/work/body.ly').read().replace('\\myExplicitPageBreak','')
defs=r'''\version "2.24.0"
\include "english.ly"
oflat = { \once\override Beam.damping = #3 }
cu = { \change Staff = "upper" }
cl = { \change Staff = "lower" }
lu = {\once \override NoteColumn.ignore-collision = ##t }
'''
header=r'''\header {
  title = "Clair de lune"
  subtitle = "Claude Debussy · from Suite bergamasque"
  tagline = ##f
}
\paper {
  #(set-paper-size "a4")
  top-margin = 12\mm bottom-margin = 12\mm left-margin = 14\mm right-margin = 14\mm
  ragged-last-bottom = ##t
  system-system-spacing.basic-distance = #14
  print-page-number = ##t
  max-systems-per-page = 5
}
#(set-global-staff-size 18)
'''
FROMONT_BARS=[3,4,4,3, 3,3,3,3,2, 2,2,2,2,2, 2,2,2,2,2, 2,2,2,2,2, 3,4,2,2,3]
PAGE_AFTER={4,9,14,19,24}   # page ends after these system indexes (1-based count of systems)
def pedal_voice():
    p=D+'/pedal.json'
    if not os.path.exists(p): return ''
    rng=json.load(open(p))
    # events in quavers
    ev=[]
    for a,b in rng:
        ev.append((round(a*3*4)/4,'on')); ev.append((round(b*3*4)/4,'off'))
    ev.sort(key=lambda e:(e[0], 0 if e[1]=='off' else 1))
    out=[]; t=0.0; first=True
    i=0
    while i<len(ev):
        q,k=ev[i]
        if q>t: out.append('s8*%s'%fmt(q-t)); t=q
        if k=='off' and i+1<len(ev) and ev[i+1][0]-q<0.26 and ev[i+1][1]=='on':
            gap=ev[i+1][0]-q
            out.append('\\sustainOff'); 
            if gap>0: out.append('s16*%s'%fmt(gap*2)); t+=gap
            out.append('\\sustainOn'); i+=2; continue
        if k=='on':
            if first:
                out.append('\\sustainOn_\\markup\\small\\italic"Pedal: (our suggestion)"'); first=False
            else: out.append('\\sustainOn')
        else: out.append('\\sustainOff')
        i+=1
    # attach marks to spacers: LilyPond needs a note/spacer before the articulation -> rebuild as spacer-with-event list
    seq=[]; pend=[]
    t=0.0
    for a,b in [(e[0],e[1]) for e in ev]: pass
    return ev
def fmt(x):
    from fractions import Fraction
    f=Fraction(x).limit_denominator(16)
    return str(f.numerator) if f.denominator==1 else '%d/%d'%(f.numerator,f.denominator)
def pedal_music():
    import json
    from fractions import Fraction as F
    spec=json.load(open(D+'/work/pedal-spec.json'))['changes']
    pts=sorted(set(F(b-1)*9+F(str(c).rstrip('h')) for b,c in spec))
    end=F(72*9)
    res=[]
    for i,q in enumerate(pts):
        nxt=pts[i+1] if i+1<len(pts) else end
        mark='\\sustainOn_\\markup\\tiny\\italic"pedal: (our suggestion)"' if i==0 else '\\sustainOff\\sustainOn'   # the label from bar 1 (review 16 Dec)
        d=nxt-q
        if i+1<len(pts): res.append('s8*%s%s'%(fmt(d),mark))
        else: res.append('s8*%s%s s16\\sustainOff'%(fmt(d-F(1,2)),mark))
    return ' '.join(res)
def score(kind):
    ped=pedal_music() if kind!='midi' else ''
    breaks=''
    if kind=='fromont':
        parts=[]
        for k,n in enumerate(FROMONT_BARS,1):
            parts.append('s8*%d %s'%(9*n, '\\pageBreak' if k in PAGE_AFTER else ('' if k==len(FROMONT_BARS) else '\\break')))
        breaks='\\new Devnull { '+' '.join(parts)+' }'
    if kind=='midi':
        return r'''
\score {
  \new PianoStaff <<
    \new Staff = "upper" << \key df \major \time 9/8
      \new Voice = "red" { \removeWithTag #'layout \rhUp }
      \new Voice = "green" { \removeWithTag #'layout \rhDown } >>
    \new Staff = "lower" << \key df \major \time 9/8
      \new Voice = "blue" { \removeWithTag #'layout \lhUp }
      \new Voice = "grey" { \removeWithTag #'layout \lhDown } >>
  >>
  \midi {
    \tempo 4. = 60
    \context { \Staff \remove "Staff_performer" }
    \context { \Voice \consists "Staff_performer" }
  }
}
'''
    layout_extra = r'''\layout {
    \context { \Score \override SpacingSpanner.common-shortest-duration = #(ly:make-moment 1/16) }
  }''' if kind=='ours' else r'''\layout {
    \context { \Score \override SpacingSpanner.common-shortest-duration = #(ly:make-moment 1/16) \override NonMusicalPaperColumn.line-break-permission = ##f }
  }'''
    return r'''
\score {
  \new PianoStaff <<
    \accidentalStyle Score.piano
    \set PianoStaff.printKeyCancellation = ##f
    \override PianoStaff.DynamicLineSpanner.staff-padding = #2
    \new Staff = "upper" << \key df \major \time 9/8
      \override PianoStaff.PhrasingSlur.height-limit = #5
      \new Voice = "red" { \removeWithTag #'midi \rhUp }
      \new Voice = "green" { \removeWithTag #'midi \rhDown }
      %BREAKS%
    >>
    \new Staff = "lower" << \key df \major \time 9/8
      \new Voice = "blue" { \removeWithTag #'midi \lhUp }
      \new Voice = "grey" { \removeWithTag #'midi \lhDown \bar "|." }
      %PEDAL%
    >>
  >>
  %LAYOUT%
}
'''.replace('%BREAKS%',breaks).replace('%PEDAL%', ('\\new Voice = "pedal" { \\set Staff.pedalSustainStyle = #\'bracket \\override Staff.SustainPedalLineSpanner.staff-padding = #3 '+ped+' }') if ped else '').replace('%LAYOUT%',layout_extra)
open(D+'/clair.ly','w').write(defs+header+body+score('ours'))
open(D+'/clair-fromont-breaks.ly','w').write(defs+header.replace('subtitle = "Claude Debussy · from Suite bergamasque"','subtitle = "Claude Debussy · from Suite bergamasque"\n  subsubtitle = "System breaks as in the Fromont first edition (1905)"')+body+score('fromont'))
open(D+'/work/clair-midi.ly','w').write(defs+body+score('midi'))
print('written')
