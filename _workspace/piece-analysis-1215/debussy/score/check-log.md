# Check log: Mutopia encoding (m.ly) against the Fromont first edition, bar by bar

Fromont = IMSLP #83536 (Paris: E. Fromont, 1905, plate E. 1404 F., first edition; Clair de lune = printed pp. 14-19, PDF pp. 18-23). IMSLP #02907 named in the brief no longer exists on IMSLP ("nonexistant file Debussy-L075.pdf", checked 16 Dec 2026); #83536 is the first-edition scan of the same plates.
Second source = IMSLP #962690 (New York: G. Schirmer, ca. 1920, plate 45008, re-engraving).

**How each bar was checked.** The Fromont PDF was rendered with pdf.js in a new tab of Chrome (2600 px page width, about 270 dpi), each system shown as its two halves stacked, captured as a screenshot (about 150 dpi on screen; images in `scans/`), and read note by note against `work/mlist.txt` (Mutopia's MIDI listed bar by bar: onset, length, pitch, voice). Unclear spots were zoomed (files `scans/fromont-zoom-*`). Items: every pitch of every chord in both hands and octave, accidentals, rhythm and tuplets, ties, rests, clefs, 8va, key changes, slurs (main phrase slurs only, not every arc tip), dynamics, hairpins, words, arpeggio signs, tenuto/accent. The Schirmer was then read at every place where Fromont and Mutopia differ, and its six pages were looked at whole. After the corrections, `work/clist.txt` (our MIDI) was diffed against `mlist.txt`: only the intended changes differ.

Hands in the cross-staff arpeggio bars (27-36, 37-42, 49-58, 66-71): Fromont draws every semiquaver group as ONE beam hanging from the lower staff, with no "m.d."; so the left hand plays all of them, also the notes printed in the upper staff. Exceptions where Fromont shares one note head between the arpeggio and a right-hand note: b28 A♭4, b30 G4, b36 G♯5, b39 C♯7 (right hand). b1 F4-A♭4 and b9/b59 F3-A♭3: left hand. b17 B♭2: right hand ("m.d.").

| bar | Fromont page / system | scan image | checked | result |
|---|---|---|---|---|
| 1 | p. 14, system 1 | fromont-sys01-b01-03.jpg | ✓ | ok. Fromont prints r8 r8 in RH; the F4-A♭4 quaver is the LH chord beamed up to the RH (LH holds it: tie to the dotted minim). Ours prints one RH rest. |
| 2 | p. 14, system 1 | fromont-sys01-b01-03.jpg | ✓ | LH spelled G♭4 + A♮4 in Fromont (Mutopia B𝄫) - respelled. |
| 3 | p. 14, system 1 | fromont-sys01-b01-03.jpg | ✓ | ok (duplets "2", lower B♭4 dotted minim). |
| 4 | p. 14, system 2 | fromont-sys02-b04-07.jpg | ✓ | ok (tie C5 into b5). |
| 5 | p. 14, system 2 | fromont-sys02-b04-07.jpg | ✓ | ok. |
| 6 | p. 14, system 2 | fromont-sys02-b04-07.jpg | ✓ | ok (A♮3-C4). |
| 7 | p. 14, system 2 | fromont-sys02-b04-07.jpg | ✓ | ok; clef change to bass. |
| 8 | p. 14, system 3 | fromont-sys03-b08-11.jpg | ✓ | ok (duplet E♭3-A♭2 tied into b9). |
| 9 | p. 14, system 3 | fromont-sys03-b08-11.jpg | ✓ | F3-A♭3 is on the LH beam (ledger lines from the upper staff, no RH rest); Mutopia also gave the RH a crotchet F3-A♭3 - removed (sounded twice). |
| 10 | p. 14, system 3 | fromont-sys03-b08-11.jpg | ✓ | ok. |
| 11 | p. 14, system 3 | fromont-sys03-b08-11.jpg | ✓ | ok (zoomed: RH D♭5+D♭4 / A♭4 crotchet). |
| 12 | p. 14, system 4 | fromont-sys04-b12-14.jpg | ✓ | ok. |
| 13 | p. 14, system 4 | fromont-sys04-b12-14.jpg | ✓ | tie F5 (last duplet chord) to b14 missing in Mutopia - added (Fromont + Schirmer). Hairpin ok. |
| 14 | p. 14, system 4 | fromont-sys04-b12-14.jpg | ✓ | ok after the tie; hairpin > ok. |
| 15 | p. 15, system 1 | fromont-sys05-b15-17.jpg | ✓ | ok; tenutos on all chords (zoomed). |
| 16 | p. 15, system 1 | fromont-sys05-b15-17.jpg | ✓ | ok; tenutos ok. |
| 17 | p. 15, system 1 | fromont-sys05-b15-17.jpg | ✓ | Fromont prints "m.d." over the LH staff (RH plays the B♭2) - added. Tenuto only on the first RH chord in Fromont; none in the LH - removed the others (Schirmer has them on all; noted). |
| 18 | p. 15, system 2 | fromont-sys06-b18-20.jpg | ✓ | RH chord on beat 2 has C5 under B♭5-C6 (Fromont + Schirmer) - Mutopia lacked it - added. No tenutos in Fromont or Schirmer (dashes are ledger lines) - removed. |
| 19 | p. 15, system 2 | fromont-sys06-b18-20.jpg | ✓ | ok (6 notes over the bar; "peu à peu cresc. et animé"). |
| 20 | p. 15, system 2 | fromont-sys06-b18-20.jpg | ✓ | bass spelled A♮ in Fromont (Mutopia B𝄫) - respelled; tenutos ok in RH (LH dashes ambiguous: kept). |
| 21 | p. 15, system 3 | fromont-sys07-b21-23.jpg | ✓ | ok. |
| 22 | p. 15, system 3 | fromont-sys07-b21-23.jpg | ✓ | ok. |
| 23 | p. 15, system 3 | fromont-sys07-b21-23.jpg | ✓ | ok. |
| 24 | p. 15, system 4 | fromont-sys08-b24-26.jpg | ✓ | no tenutos in Fromont or Schirmer - removed (Mutopia had them on every chord). |
| 25 | p. 15, system 4 | fromont-sys08-b24-26.jpg | ✓ | "dim. molto" (Mutopia "diminuendo molto") - changed; LH slur 25-26 added; 8va ok; tenutos ok. |
| 26 | p. 15, system 4 | fromont-sys08-b24-26.jpg | ✓ | beat-3 chords have no tenuto (both sources) - removed. |
| 27 | p. 15, system 5 | fromont-sys09-b27-28.jpg | ✓ | ok ("un poco mosso", lower case in Fromont). |
| 28 | p. 15, system 5 | fromont-sys09-b27-28.jpg | ✓ | ok; RH quaver A♭4 shares the LH note head. |
| 29 | p. 16, system 1 | fromont-sys10-b29-30.jpg | ✓ | ok. |
| 30 | p. 16, system 1 | fromont-sys10-b29-30.jpg | ✓ | ok; G4 shared between LH arpeggio and RH inner line. |
| 31 | p. 16, system 2 | fromont-sys11-b31-32.jpg | ✓ | ok (p, hairpin). |
| 32 | p. 16, system 2 | fromont-sys11-b31-32.jpg | ✓ | ok. |
| 33 | p. 16, system 3 | fromont-sys12-b33-34.jpg | ✓ | ok (4 melody quavers over 6 semiquavers). |
| 34 | p. 16, system 3 | fromont-sys12-b33-34.jpg | ✓ | ok. |
| 35 | p. 16, system 4 | fromont-sys13-b35-36.jpg | ✓ | ok ("cresc."). |
| 36 | p. 16, system 4 | fromont-sys13-b35-36.jpg | ✓ | beat 3 written in sharps in Fromont (G♯, B, E) to lead into C♯ minor; Mutopia spells C♭/F♭/A♭ - respelled. |
| 37 | p. 16, system 5 | fromont-sys14-b37-38.jpg | ✓ | ok; no 8va in Fromont (notes written with ledger lines) - ottava removed. |
| 38 | p. 16, system 5 | fromont-sys14-b37-38.jpg | ✓ | ok; no 8va - removed. |
| 39 | p. 17, system 1 | fromont-sys15-b39-40.jpg | ✓ | LH last two semiquavers: Fromont (and Schirmer) C♯7 (the head shared with the RH quaver) then C♯6; Mutopia C♯6, C♯5 - corrected. |
| 40 | p. 17, system 1 | fromont-sys15-b39-40.jpg | ✓ | ok; no 8va. |
| 41 | p. 17, system 2 | fromont-sys16-b41-42.jpg | ✓ | ok (f); no 8va. |
| 42 | p. 17, system 2 | fromont-sys16-b41-42.jpg | ✓ | ok (dim.). |
| 43 | p. 17, system 3 | fromont-sys17-b43-44.jpg | ✓ | ok (Calmato, pp). |
| 44 | p. 17, system 3 | fromont-sys17-b43-44.jpg | ✓ | ok. |
| 45 | p. 17, system 4 | fromont-sys18-b45-46.jpg | ✓ | ok. |
| 46 | p. 17, system 4 | fromont-sys18-b45-46.jpg | ✓ | ok. |
| 47 | p. 17, system 5 | fromont-sys19-b47-48.jpg | ✓ | ok; Fromont keeps the bass clef with ledger lines (we print treble - display only). |
| 48 | p. 17, system 5 | fromont-sys19-b47-48.jpg | ✓ | ok. |
| 49 | p. 18, system 1 | fromont-sys20-b49-50.jpg | ✓ | ok; no 8va in Fromont - removed. |
| 50 | p. 18, system 1 | fromont-sys20-b49-50.jpg | ✓ | LH: no tie G♭4-G♭4 in Fromont (bar 49 has one); Schirmer and Mutopia tie - followed Fromont, flagged. |
| 51 | p. 18, system 2 | fromont-sys21-b51-52.jpg | ✓ | ok (a Tempo 1°, ppp, 8va starts). |
| 52 | p. 18, system 2 | fromont-sys21-b51-52.jpg | ✓ | ok. |
| 53 | p. 18, system 3 | fromont-sys22-b53-54.jpg | ✓ | Fromont (and Schirmer) has no separate lower B♭ dotted minim (Mutopia copied bar 3) - removed with its tie into 54. |
| 54 | p. 18, system 3 | fromont-sys22-b53-54.jpg | ✓ | ok (8va ends). |
| 55 | p. 18, system 4 | fromont-sys23-b55-56.jpg | ✓ | ok (arpeggiated chord). |
| 56 | p. 18, system 4 | fromont-sys23-b55-56.jpg | ✓ | ok. |
| 57 | p. 18, system 5 | fromont-sys24-b57-58.jpg | ✓ | ok. |
| 58 | p. 18, system 5 | fromont-sys24-b57-58.jpg | ✓ | ok. |
| 59 | p. 19, system 1 | fromont-sys25-b59-61.jpg | ✓ | Fromont: RH rests (crotchet + quaver), "pp", the F3-A♭3 chord on the LH beam, bass D♭2-A♭2 with hollow heads (held). Mutopia: RH crotchet F3-A♭3, no pp, bass quaver - corrected. |
| 60 | p. 19, system 1 | fromont-sys25-b59-61.jpg | ✓ | ok. |
| 61 | p. 19, system 1 | fromont-sys25-b59-61.jpg | ✓ | ok. |
| 62 | p. 19, system 2 | fromont-sys26-b62-65.jpg | ✓ | ok (Schirmer adds an editorial "(B♭.)" - not taken). |
| 63 | p. 19, system 2 | fromont-sys26-b62-65.jpg | ✓ | ok. |
| 64 | p. 19, system 2 | fromont-sys26-b62-65.jpg | ✓ | bass E♭2 is a dotted minim (Mutopia: a 3-quaver note drawn as a dotted minim) - corrected. |
| 65 | p. 19, system 2 | fromont-sys26-b62-65.jpg | ✓ | ok (duplet, LH crosses to A♭5). |
| 66 | p. 19, system 3 | fromont-sys27-b66-67.jpg | ✓ | "pp morendo jusqu'à la fin" (Mutopia ppp) - corrected. |
| 67 | p. 19, system 3 | fromont-sys27-b66-67.jpg | ✓ | ok. |
| 68 | p. 19, system 4 | fromont-sys28-b68-69.jpg | ✓ | ok. |
| 69 | p. 19, system 4 | fromont-sys28-b68-69.jpg | ✓ | ok; no 8va - removed. |
| 70 | p. 19, system 5 | fromont-sys29-b70-72.jpg | ✓ | ok; no 8va - removed (Schirmer adds "(A♭.)" - not taken). |
| 71 | p. 19, system 5 | fromont-sys29-b70-72.jpg | ✓ | ok. |
| 72 | p. 19, system 5 | fromont-sys29-b70-72.jpg | ✓ | ok (arpeggios both staves, rests, final bar line). |
