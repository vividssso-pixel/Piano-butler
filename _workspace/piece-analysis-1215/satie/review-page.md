# Page review: Satie, Gymnopédie No. 1

Computed from score.py and eng/heads.json; pages viewed at 390 and 1280 px, still and while playing.

## Blockers (7)
**B1. The rhythm pictures show the chord on beat 2 as "hold".** Grids for bars 1, 5 and 6: the left hand's beat 2 is striped, and the legend says "Stripes: hold the note". The words beside it say "Chord on 2". A child will not play on 2. Cause: in `lib.py` `grid()`, the held low note overwrites the new chord in the same cell. Fix: a new note must win over a held one.

**B2. Piece 5:** "It ends like piece 4: E, D, B and a long D." Piece 4 ends **D, C♮, B** and a long D (bars 24-25). Fix: "It ends almost like piece 4. There it was D, C, B and a long D. Here it is E, D, B and a long D."

**B3. Piece 8, More detail:** "the hairpins are one bar shorter here: the growing stops after bar 45, not in bar 47." Bar 7 corresponds to bar **46**, not 47. Only the growing sign is shorter; the softer sign starts earlier, in bar 46. Fix: "In the old print the growing stops at the end of bar 45. The first time it went on into bar 7, which would be bar 46. So the softer sign also comes earlier."

**B4. About the score:** "Three slurs that the old print breaks at the end of a line are drawn as one here". All **ten** slurs cross a line end. Fix: "The old print breaks its long slurs at the ends of its lines. We count each as one slur." (See P1 first: our own lines break them too.)

**B5. Signs that are not as printed,** while the page says "We typed every note and sign from it". The slur and the closing hairpin of bars 52-58 go to bar 59; the slur of bar 5 goes to the start of bar 9. See proof.md 1-3. Fix score.py and rebuild (the hairpin also changes the loudness in notes.json), or say what was changed.

**B6. At the piano:** "Move early. Play late." "Play late" teaches playing behind the beat. Fix: "Move early. Then wait above the keys, and play exactly on beat 2."

**B7. Piece 6:** "Bar 37 is the only new rhythm for the left hand". Bars 38 and 39 are new too: one chord on beat 1, held for three beats. Fix: "Bar 37 has a new rhythm for the left hand: a low E, then B, then E."

## Points: score pictures and layout
**P1. Slurs close at the end of every line.** On the page each line has its own complete slur, from its first to its last note. Bars 13-16 and 17-19 look like two phrases at 1280; on a phone every two bars look like one. On a phone the last note even loses its slur when it is the only slurred note on its line: bars 19, 26, 38, 58 and 65. "Join all the notes under the slur. Make one long line" then teaches lifts. Fix: leave slurs open at line ends (as in print), and draw the end piece over a single note.

**P2. The site pages are older than the sources.** HTML 05:16:40, content.py and page.py 05:17:16. Still old: piece 6 ("plays the soft crotchets under it"), the grid text for bar 37 ("So does the right hand, under its long F♯") and one sentence in "What does the name mean?". Rebuild.

**P3. Map, both widths:** the one-bar blocks at bars 21 and 60 are too narrow for "C♮ and F♮"; only a cut-off "C" shows. Fix: no text in a block this small, or start the block at bar 22. (Bar 21 has only F♮, no C♮.)

**P4. The f of bars 9 and 48** is printed over the stem of the chord. Move it down or left.

**P5. The chord's rest touches the tune's note** in bars 8, 16, 47 and 55 (A) and 20 and 59 (E). Bars 22 and 61 are very close. Move the rest down one or two steps.

**P6. Bars 20 and 59:** the tie runs through the chord's G. Draw the tie below the E, or higher.

**P7. Bars 73 and 75:** the naturals are very crowded; in bar 73 the naturals of the tune's C and the chord touch. A little more space on beat 2.

**P8. Phone:** the floating "↑ Map" button covers words and the ends of the note pictures (seen in pieces 1-6 and 12). While the whole plays, the score window covers the second row of the map (A, B′), so it cannot be tapped without scrolling.

No sideways page scroll and no script errors at either width. The title "Lent et douloureux" goes 2-5 px outside its picture box but is not visibly cut. (The note pictures slide on purpose.)

## Points: facts
**P9. Know 1:** "you can see that he changed his mind: he crossed out the month “April”, and one whole line of music." The cancelled line has the tune and bass of bars 32-37: he jumped ahead and left out bars 27-31. That is a slip, not a change of mind. Fix: "In his own handwriting you can see him correct himself: he crossed out the month “April”. He also crossed out a whole line of music. He had jumped ahead by mistake!" (The jump is our reading of the scan.)

**P10. Know 1:** "He wrote it in Paris, in February 1888." Henle gives February to early April for the set. Safer: "His own copy says: Paris, February 1888."

**P11. Know 3:** "In 1895 Satie printed the piece himself" sounds as if he worked the press. Fix: "In 1895 Satie published the piece himself. It was printed in red ink." Title: "He published it himself".

**P12. Speed text:** "the print says only “slow”". It says "slow and sad" (Lent et douloureux). Fix: "the print gives no number, only the words “slow and sad”." Could add in a fold: the manuscript says "Très lent", very slow.

**P13. "We compared every note with Satie’s manuscript"** leaves out the one difference. Add: "In the manuscript, the left hand’s last chord in each half is an octave lower."

**P14. Piece 12, More detail:** "only the last chord is different, D minor for D major" reads as if bars 72-76 were the same. Fix: "Bar 77 is the same chord as bar 38. Then bar 78 is D minor, where bar 39 was D major."

**P15. Piece 4, More detail:** "The widest chords (bars 24-26) span a ninth". So do bars 29-31. Add them, and 63-65 and 68-70.

**P16. Piece 6:** "plays two soft chords" - the first is only A and D, but the card says a chord is "Three or more notes". Fix: "plays two soft groups of notes under it". Bar 19 also has only G and B in the left hand.

**P17. Check yourself:** "One low note on beat 1. A chord on beat 2, held to the end of the bar." Add "in almost every bar" (72 of 78).

## Points: teaching
**P18. Piece 2:** "Bar 9 says f: loud. But the tune is only holding. So let the chords grow." The f is at beat 2, under the chord. "Grow" sounds like a crescendo, and there is none. Fix: "Bar 9 says f: loud. The f stands under the chord. So play these chords fuller, with a warm sound."

**P19. Piece 2:** "It plays the key that the right hand is holding." A child will not know what to do; the answer is hidden in the fold, where "it" is unclear too. Fix in the words: "Look out: both hands need the same F♯. Let the right hand go just before the left hand plays it. The pedal keeps the sound."

**P20. Piece 3:** "three long notes ... Each is a dotted minim: three beats", then "The ties hold the E for three bars". Fix: "Each is a dotted minim: three beats. But the E is tied, so it lasts nine beats."

**P21. Piece 5:** "Grow to the top" - the sign goes on two beats past the A, to the end of bar 28. Fix: "Grow all through bars 27 and 28."

**P22. Help for small hands is only in piece 4.** Bar 36 is a four-note octave chord (A C♯ F♯ A) straight after a low E; bars 25, 26 and 29-31 are ninths. Add to piece 6: "The chord in bar 36 is big. The right hand may take the top A." To piece 4: "Do the same in bars 25 and 26."

**P23. At the piano:** "Press it after each low note. Change it at the next low note." Not clear that "change" means up and down. Fix: "Play the low note. Then press the pedal. At the next low note, let it up and press again."

## Points: words
**P24. "piece" has two meanings.** Inside Piece 5, "the highest note of the piece" seems to mean piece 5; "belongs to the next piece" sounds like another composition. Fix: "of the whole music"; "belongs to piece 5" / "belongs to piece 6".

**P25. "That one key changes everything"** and "The big difference is one key": "key" can also mean D major / D minor, named in the next sentence. Fix: "That one note changes everything"; "one note".

**P26. Jargon without a card:** "phrase" (slur card, "over every phrase of the tune"); "hairpins" (pieces 8 and 10, adult folds, and the cresc/dim cards); B′ on the map and in "A B, then A B′". Fix: say "each long line of the tune"; "growing sign"; and once "B′ (say: B dash) means: B with a new ending".

**P27. Piece 6:** "Remember this F♯ in bar 33." It comes after bars 38-39, so "this" is unclear. Put it after the first sentence: "Remember the F♯ in bar 33."

**P28. Know 3:** "Two years later the composer Claude Debussy’s version for orchestra was played in Paris." Fix: "Claude Debussy was a famous composer. He wrote this music out for orchestra. It was played in Paris two years later."

**P29. Slide text:** "There the bar before is cut in two: its last note stands at the start of the next piece, while the left hand still holds its chord." Too long. Fix: "Their first note comes from the bar before. The left hand is still holding its chord there."

**P30. Rest card:** "right hand, beat 1 of bars 5, 13, 44 and 52" - but nearly every bar shows a rest on beat 1, for the chord. Add: "The other small rests belong to the chords: they wait for beat 2."

## Checked and right
Bars 40-71 = 1-32 (first difference: bar 72); pieces 7-11 = 1-5; bars 13-16 = 5-8; 72 of 78 bars with low note + held chord; seven new bars, of which 77 = 38. F♯ twelve beats; E three bars; low D in 23-31 and 62-70; low E in 71-76; highest note A in 5, 13, 28 and again in 44, 52, 67; F♯ to E nine notes. All chord names and bass lists in the folds; first F♮ bar 21, first C♮ bar 22; all bar lists on the pp, p, f, tie, pickup and pedal point cards; hand claims. 1895, red ink, 6 rue Cortot, "avril" crossed out, "février 1888" at both ends: seen on the scans. The magazine, the poem, Debussy 1897 and the dedication agree with the facts given to me; I did not open the Henle or BnF pages.
