import os as _os
CDL=_os.environ.get('CDL_SCORE', _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
FB=[3,4,4,3, 3,3,3,3,2, 2,2,2,2,2, 2,2,2,2,2, 2,2,2,2,2, 3,4,2,2,3]
PAGES=[(14,4),(15,5),(16,5),(17,5),(18,5),(19,5)]   # printed page, systems
loc={}; b=1; sysn=0
for pg,ns in PAGES:
    for s in range(1,ns+1):
        n=FB[sysn]; sysn+=1
        for k in range(n): loc[b+k]=(pg,s,sysn)
        b+=n
NOTE={
1:'ok. Fromont prints r8 r8 in RH; the F4-A♭4 quaver is the LH chord beamed up to the RH (LH holds it: tie to the dotted minim). Ours prints one RH rest.',
2:'LH spelled G♭4 + A♮4 in Fromont (Mutopia B𝄫) - respelled.',
3:'ok (duplets "2", lower B♭4 dotted minim).',4:'ok (tie C5 into b5).',5:'ok.',6:'ok (A♮3-C4).',7:'ok; clef change to bass.',8:'ok (duplet E♭3-A♭2 tied into b9).',
9:'F3-A♭3 is on the LH beam (ledger lines from the upper staff, no RH rest); Mutopia also gave the RH a crotchet F3-A♭3 - removed (sounded twice).',
10:'ok.',11:'ok (zoomed: RH D♭5+D♭4 / A♭4 crotchet).',12:'ok.',13:'tie F5 (last duplet chord) to b14 missing in Mutopia - added (Fromont + Schirmer). Hairpin ok.',
14:'ok after the tie; hairpin > ok.',15:'ok; tenutos on all chords (zoomed).',16:'ok; tenutos ok.',
17:'Fromont prints "m.d." over the LH staff (RH plays the B♭2) - added. Tenuto only on the first RH chord in Fromont; none in the LH - removed the others (Schirmer has them on all; noted).',
18:'RH chord on beat 2 has C5 under B♭5-C6 (Fromont + Schirmer) - Mutopia lacked it - added. No tenutos in Fromont or Schirmer (dashes are ledger lines) - removed.',
19:'ok (6 notes over the bar; "peu à peu cresc. et animé").',20:'bass spelled A♮ in Fromont (Mutopia B𝄫) - respelled; tenutos ok in RH (LH dashes ambiguous: kept).',
21:'ok.',22:'ok.',23:'ok.',24:'no tenutos in Fromont or Schirmer - removed (Mutopia had them on every chord).',
25:'"dim. molto" (Mutopia "diminuendo molto") - changed; LH slur 25-26 added; 8va ok; tenutos ok.',
26:'beat-3 chords have no tenuto (both sources) - removed.',27:'ok ("un poco mosso", lower case in Fromont).',28:'ok; RH quaver A♭4 shares the LH note head.',
29:'ok.',30:'ok; G4 shared between LH arpeggio and RH inner line.',31:'ok (p, hairpin).',32:'ok.',33:'ok (4 melody quavers over 6 semiquavers).',34:'ok.',
35:'ok ("cresc.").',36:'beat 3 written in sharps in Fromont (G♯, B, E) to lead into C♯ minor; Mutopia spells C♭/F♭/A♭ - respelled.',
37:'ok; no 8va in Fromont (notes written with ledger lines) - ottava removed.',38:'ok; no 8va - removed.',
39:'LH last two semiquavers: Fromont (and Schirmer) C♯7 (the head shared with the RH quaver) then C♯6; Mutopia C♯6, C♯5 - corrected.',
40:'ok; no 8va.',41:'ok (f); no 8va.',42:'ok (dim.).',43:'ok (Calmato, pp).',44:'ok.',45:'ok.',46:'ok.',47:'ok; Fromont keeps the bass clef with ledger lines (we print treble - display only).',
48:'ok.',49:'ok; no 8va in Fromont - removed.',50:'LH: no tie G♭4-G♭4 in Fromont (bar 49 has one); Schirmer and Mutopia tie - followed Fromont, flagged.',
51:'ok (a Tempo 1°, ppp, 8va starts).',52:'ok.',53:'Fromont (and Schirmer) has no separate lower B♭ dotted minim (Mutopia copied bar 3) - removed with its tie into 54.',
54:'ok (8va ends).',55:'ok (arpeggiated chord).',56:'ok.',57:'ok.',58:'ok.',
59:'Fromont: RH rests (crotchet + quaver), "pp", the F3-A♭3 chord on the LH beam, bass D♭2-A♭2 with hollow heads (held). Mutopia: RH crotchet F3-A♭3, no pp, bass quaver - corrected.',
60:'ok.',61:'ok.',62:'ok (Schirmer adds an editorial "(B♭.)" - not taken).',63:'ok.',64:'bass E♭2 is a dotted minim (Mutopia: a 3-quaver note drawn as a dotted minim) - corrected.',
65:'ok (duplet, LH crosses to A♭5).',66:'"pp morendo jusqu\'à la fin" (Mutopia ppp) - corrected.',67:'ok.',68:'ok.',69:'ok; no 8va - removed.',
70:'ok; no 8va - removed (Schirmer adds "(A♭.)" - not taken).',71:'ok.',72:'ok (arpeggios both staves, rests, final bar line).'}
rows=['# Check log: Mutopia encoding (m.ly) against the Fromont first edition, bar by bar','',
'Fromont = IMSLP #83536 (Paris: E. Fromont, 1905, plate E. 1404 F., first edition; Clair de lune = printed pp. 14-19, PDF pp. 18-23). IMSLP #02907 named in the brief no longer exists on IMSLP ("nonexistant file Debussy-L075.pdf", checked 16 Dec 2026); #83536 is the first-edition scan of the same plates.',
'Second source = IMSLP #962690 (New York: G. Schirmer, ca. 1920, plate 45008, re-engraving).','',
'**How each bar was checked.** The Fromont PDF was rendered with pdf.js in a new tab of Chrome (2600 px page width, about 270 dpi), each system shown as its two halves stacked, captured as a screenshot (about 150 dpi on screen; images in `scans/`), and read note by note against `work/mlist.txt` (Mutopia\'s MIDI listed bar by bar: onset, length, pitch, voice). Unclear spots were zoomed (files `scans/fromont-zoom-*`). Items: every pitch of every chord in both hands and octave, accidentals, rhythm and tuplets, ties, rests, clefs, 8va, key changes, slurs (main phrase slurs only, not every arc tip), dynamics, hairpins, words, arpeggio signs, tenuto/accent. The Schirmer was then read at every place where Fromont and Mutopia differ, and its six pages were looked at whole. After the corrections, `work/clist.txt` (our MIDI) was diffed against `mlist.txt`: only the intended changes differ.','',
'Hands in the cross-staff arpeggio bars (27-36, 37-42, 49-58, 66-71): Fromont draws every semiquaver group as ONE beam hanging from the lower staff, with no "m.d."; so the left hand plays all of them, also the notes printed in the upper staff. Exceptions where Fromont shares one note head between the arpeggio and a right-hand note: b28 A♭4, b30 G4, b36 G♯5, b39 C♯7 (right hand). b1 F4-A♭4 and b9/b59 F3-A♭3: left hand. b17 B♭2: right hand ("m.d.").','',
'| bar | Fromont page / system | scan image | checked | result |','|---|---|---|---|---|']
import glob,os
for b in range(1,73):
    pg,s,n=loc[b]
    f=[os.path.basename(x) for x in glob.glob(CDL+'/scans/fromont-sys%02d-*'%n)]
    rows.append('| %d | p. %d, system %d | %s | ✓ | %s |'%(b,pg,s,f[0] if f else '-',NOTE[b]))
open(CDL+'/check-log.md','w').write('\n'.join(rows)+'\n')
print(len(rows))
