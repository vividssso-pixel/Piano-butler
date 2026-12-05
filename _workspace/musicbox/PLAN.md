# The Piano Butler's Music Box: the plan (decided 26 Nov 2026)

Read this before touching any Music Box file. Everything here was decided by Sohyun on 26 Nov 2026
(her words in CLAUDE-history.md rows 1138 onward). Nothing is public; never push.

## The goal
A ladder from a complete beginner to (a) playing real classical pieces from normal notation and
(b) making a pretty accompaniment for any melody, the way the "Twinkle, ten ways" page does.
"Too simple" accompaniment is not the destination.

## Decisions
1. Six books: The Piano Butler's Music Box 1 to 6. Books 1-3 = "I can play it"; 4-6 = "I can make it beautiful".
2. Left-hand patterns are named and carried from the very first book. Names (hers):
   Roots · Block chord (all keys of the chord at once) · Waltz style (bottom key, then the top two) ·
   Broken chord (one key at a time, bottom-middle-top) · Zigzag (bottom and top rocking) ·
   Alberti bass · then Seventh chords, wide arpeggio with pedal, Minor colours, inversions and Walking bass,
   right-hand fills, Secondary dominants, Borrowed chords. Jazz ballad is at most an appendix.
3. Pace: not radical, plenty of time. A new pattern is the main pattern for THREE songs in a row
   (easy / chords change more often / new key or metre). While a pattern is new, reading does not step up;
   when reading steps up, the left hand is a pattern already known.
4. Every song page: the song's pattern is named; "Same tune, another left hand" shows one bar of this song
   in an older pattern and one bar of an older song in today's pattern (already built in Music Box 2).
5. Twinkle returns at the end of every UNIT as variations in the patterns learnt so far. Book 6 can end
   with an easy variation from Mozart's K. 265.
6. Growing songs: about six pieces come back across the books in a richer left hand each time, ending
   close to the original. The rule "never reuse a song" is lifted for these (and Twinkle) only.
   Candidates: Twinkle · Ode to Joy · Pachelbel's Canon · Für Elise · Minuet in G (graduates in Book 3) ·
   Brahms' Lullaby or Silent Night. When one returns, the left page shows one bar "last time" and one "this time".
7. Repertoire is mostly classical. Each pattern's third song should be a real piece that uses that pattern
   as written (Alberti: Mozart K. 545 or a Clementi sonatina; Waltz style: a Brahms or Chopin waltz,
   Satie's Gymnopédie; Broken chord: Bach Prelude in C, Moonlight first movement; Zigzag: Mountain King,
   Burgmüller). Folk songs and carols only where a pattern is first met. Each book: 4-5 growing songs
   in new clothes + 6-8 new songs.
8. Certain songs only: every melody is checked note by note against an open score before it goes in
   (Mutopia, Nottingham Music Database, Essen; see verify2.py, verify3.py, conv.py). If it cannot be checked,
   it is left out. The piece names above are candidates, not yet checked, except those already in the books.
9. Notation: letters in boxes -> faint shadow notes -> letters in note heads -> staff with letters ->
   letters fade (beat-box lines fade with them) -> plain notes -> bass staff -> lead sheet.
   Wherever there is a staff: key signature on every line, time signature on the first, final double barline,
   naturals where needed. Every line runs to the right edge. Clean pages.
10. A dotted note shows its one and a half boxes: the next box is split by a dashed line, hold in the first half,
    the short note in the second; tails never leave their box.

## The six books
| Book | Left hand | Reading | At the end you can play |
|---|---|---|---|
| 1 | Roots -> Block chord | letters -> shadow notes | a famous theme, one line, three chords |
| 2 | Waltz style -> Broken chord | letters in note heads -> staff | Minuet in G, the first section of Für Elise |
| 3 | Zigzag -> Alberti bass -> choosing a pattern | plain notes, bass staff, lead sheet | the opening of Mozart K. 545, Bach's Prelude in C |
| 4 | Seventh chords -> wide arpeggio and pedal -> Minor colours | normal notation | Gymnopédie, Moonlight opening, an easy Chopin prelude |
| 5 | inversions and Walking bass -> right-hand fills -> Secondary dominants | normal notation | Bach's Air, a Schubert song |
| 6 | Borrowed chords -> arranging on your own | lead sheets | a new melody, arranged by you |

## Where things stand
- Music Box 1: 27-page draft, old plan (18 songs + Twinkle). Two songs she will name still to fix. Not yet re-paced.
- Music Box 2: 38-page draft (13 songs + Twinkle), patterns named, examples built. Still on the old pacing:
  Waltz style and Zigzag get one song each. Mountain King (Zigzag) and Canon (ground bass) move to Book 3.
- Music Box 3: 27-page draft (8 folk songs + Twinkle) on the old plan; to be rebuilt with classical pieces.
- Books 4-6: not started.
- Not done anywhere: pattern card page, Twinkle variations at unit ends, shelf (index) entries for Books 2-3,
  listening page and recordings (so no QR in Books 2-3), finger numbers and a brace in Book 3.

## Next steps, in order
1. A full song list for all six books as candidates, for her to choose from, before any score is checked.
2. Re-pace Book 1, then Book 2, then rebuild Book 3; then Books 4-6.

## Files
lesson.py (renderer; GRID2 is Music Box 2+), mbox.py (Book 1 data), mbox2.py + mbfront2.py (Book 2),
conv.py + mbox3.py + mbfront3.py (Book 3), verify2.py / verify3.py (+ reports), layout.js, align.js, build.sh.
Build: `bash build.sh mcN` (Book 2), `mdN` (Book 3); every page must give overflow 0, clash 0, alignment 0, layout 0.

## Decisions of 27 Nov (afternoon)

### The story thread (her 27 Nov 14:40). All three are DRAFT until she confirms the wording.
1. First page of each book: one line and a torn piece of the letter. The lower staff is empty. The notes on the upper staff are
   placeholders, never the letter's real notes.
2. Last page of each book: the pattern card, "Returned: Roots." and so on, as a revision table.
3. Chord words where a minor chord is met. ACE only where A, C, E lie in that order (Book 2, Greensleeves). BEG and FAD always
   with "turn the letters round" (Book 2, Daisy Bell and Twinkle, Now). FACE and CAGE only in the seventh-chord book (Book 4).
Not used: a caption on Song 1; the "Not yet, Miss Clara" lines (on hold until the Pitch trial); "the tune steps down into the
King's rooms"; the letter's score or words anywhere, also not as a last song; a birthday concert; the pawn-to-queen plot.
The student is always "you". Clara is a character the student meets.
All of it lives in one file, mbstory.py, so a wording change or a removal is one edit. Run mball.sh to regenerate everything.

### Reserved place for the letter's left hand
When the letter is confirmed, its two-note shapes on G, C and D go into Book 2, where G first becomes home
(now Song 6, Good King Wenceslas: G, C and D chords). Nothing is printed there yet.

### Last song of every book
Happy Birthday, not tied to the letter. The unit-end variation tune (Canon or Twinkle) is still open.

### Book 1, Song 16 Goin' Home
Pitches match two transcriptions. The rhythm was even crotchets and is now long-short as in the Largo theme. Pattern tag: Zigzag (slow).

### Book 1, re-paced: a second version to compare (her 27 Nov 15:03, 'build it by your own decisions and show me')
music-box-1-repaced-draft.pdf, made by mbook1.py (ids me0..me20). The current book (mb*.json) is untouched until she chooses.
Unit 1 Roots: Songs 1-11 (the old 1-10 and Old MacDonald). End of Unit 1: Canon, one root under every note.
Unit 2 Block chord (two keys): Camptown Races, Go Tell Aunt Rhody, Long, Long Ago, Ode to Joy again.
Unit 3 the left hand joins the tune: Yankee Doodle, Amazing Grace. Last song: Happy Birthday. Then the pattern card.
Moved out for later books: Goin' Home and This Old Man (Book 3, Zigzag), The Blue Danube (Book 2, Waltz style), Twinkle, Now.
28 pages. The target of 36-40 needs about four more songs.

### Book 2, Song 11 Canon: bass corrected
The bass ran at half speed. In the score the cello plays one note on every beat; now four bass notes a bar.

### Book 1 re-paced: Happy Birthday twice (her 27 Nov 17:34 and 18:22)
Happy Birthday closes Unit 1 with Roots (Song 13) and closes the book with Block chord (Song 20, "Happy Birthday, Again").
The whole tune is in the right hand (thumb on G); the old shared-hands version is not in the re-paced book. Canon stays as Song 12.
20 songs, 29 pages.

### Book 1 re-paced: two more Block chord songs (27 Nov 21:41)
All My Little Ducklings (Song 14) and Oh! Susanna (Song 17), the same checked tunes as Music Box 2 Songs 1 and 2, now in letters
with the two-key left hand. When Book 2 is re-paced, these two leave Book 2. 22 songs, 31 pages.

### Book 1 re-paced: Grieg's Morning (her 28 Nov 10:32: 'make it from what you find online, I will correct it')
Song 19, Block chord, 6/8, left hand holds C+G throughout (the original holds its bass on the keynote).
NOT checked against a score file: letters from carvedculture.com, rhythm and bar lines written from the well-known theme,
last bar (a long C) added as an ending. Marked 'unchecked' in me19.json until she corrects it. 23 songs, 32 pages.
Her 28 Nov 11:15 gave the shape in sol-fa: A (sol mi re do re mi sol mi re do re mi re mi sol mi sol la mi la sol mi re do),
A an octave higher, B (A ending la mi la, si sol# fa# mi), A again, and an end. Built that way: 19 bars on two pages,
left hand C+G, E+B under the B G# F# E bar. Rhythm and the last long C are still ours; 'unchecked' stays until she confirms.
Her 28 Nov 12:26 sent a photo of a piano score (musescore, F major, 6/8). Morning now follows it, moved to C: even quavers
(not long-short), four bars a phrase, semiquavers D-E D-E in bar 2, F chord on beat 4 of bar 3, a quaver rest after the C,
second ending B G# F# E over E major. The close is the score's own (bar 1, bar 2, a long tonic). Checked; no longer 'unchecked'.

## Decision of 28 Nov 14:03: the letter story is ON HOLD
No sentence about the letter in any book; already-printed ones were taken out (first-page line and torn-letter picture,
"Returned:" on the pattern cards, the card's letter sentence). The books say plainly what they are: each first page has one
line saying what the book teaches. The pattern card stays as a plain revision table. The chord words (ACE, BEG, FAD) stay as a
word game, without draft marks. The reserved place for the letter's G, C, D shapes in Book 2 is dropped with the story.
music-box-story-pages-draft.pdf in this folder is out of date (kept, not deleted).

## 30 Nov: working without her (her 'OK' at 23:14)
- The re-paced Book 1 (mbook1.py, ids me*) is now THE Book 1. music-box-1-draft.pdf is the re-paced book; the old order is kept
  as music-box-1-old-order-draft.pdf (mb*.json untouched). The per-song PDFs in 'Books - latest/4 Music Box' still follow the
  old order; renaming or removing them waits for her (deleting needs her yes).
- CHECKLIST.md: the rules every song and page must pass, built from her corrections.
- Songs: two sources compared by script, or the song goes on the "her ear" list (below), never from memory.
- A separate reviewer checks each finished book's pages against CHECKLIST.md before it is called done.
- Work in batches of five songs; commit each batch; a weekly summary on Sunday evening: one PDF of changed pages + a decision list.
- Order: Book 1 finish -> Book 2 re-paced (Waltz style, Broken chord) -> Book 3 rebuilt -> Books 4-6; one renderer for all books.

### Her ear list (open)
- Book 1 Morning: high time ends B G# F# E one C higher (her swap) -- low or high?
- Book 1 Mary Had a Little Lamb bar 4: E G G (kept) or E E E (source).
- Book 1 Au Clair de la Lune B section: checked against an analysis only.
- Book 2 Deck the Halls last line: from memory, no second source.
- Happy Birthday pick-up: really dotted; the book has two even quavers.

### Timeline (her 30 Nov 23:20: "slowly, to January, if that is better")
The standard is kept; the date moves. December: Book 1 finished (her ear list + review), Book 2 re-paced and checked,
Book 3 rebuilt and checked, song lists for Books 4-6 and a Book 4 draft. January: Books 4-6 finished.
Week plan: Dec wk1 Book 1 finish + Book 2 songs checked; wk2 Book 2 built and reviewed; wk3 Book 3 songs and build;
wk4 Book 3 review, Books 4-6 song lists, Book 4 draft.
No weekly scheduled summary (she declined the scheduled task); summaries come in this chat when a batch is ready.

## Book 2 re-paced: song list (30 Nov, first step of December week 1)
Reading keeps the current Book 2 ladder (note heads -> staff -> bare staff). Left hand: Waltz style, then Broken chord.
Unit 1 Waltz style (3/4): The Blue Danube (from old Book 1, Mutopia), Brahms's Lullaby (NEW, checked below), The First Noel,
  Daisy Bell, Silent Night. Unit end: Brahms's Lullaby again with a fuller waltz (growing song).
Unit 2 Broken chord: Little Brown Jug, Good King Wenceslas, Greensleeves, Für Elise (22 bars), Minuet in G.
Last song: Happy Birthday, Broken chord. Then the pattern card.
Leaving Book 2: All My Little Ducklings, Oh! Susanna (now Book 1); Canon, In the Hall of the Mountain King (Book 3);
  Twinkle, Now (ends Book 1's old order only); Deck the Halls (last line has one source only: on hold until a second source).

### Brahms's Lullaby: checked
Primary source: Mutopia, Brahms Op. 49 No. 4 'Wiegenlied' (voice and piano, from the Indiana University score), E flat, 3/4.
Second source: Mutopia 'LullabyBrahms-C' (an arrangement, G). Pitches agree once both are moved to C, except three places where
the arrangement simplifies (bar 2 a minim for crotchet-and-rest; bar 12 E-G instead of a minim G; the last bar's ornament).
The book follows the original: pick-up E E | G. E E | G r E G | C' B. A | A G D E | F D D E | F r D F | B A G B | C' r C C |
C' A F | G E C | F G A | G C C | C' A F | G E C | F E D | C. Harmony from the original piano part: I, then V7, then I7 IV I V I.
Her 30 Nov 23:23: she is home until 5 January, then on holiday. Everything that needs her ear or her decision is brought to her
before 5 Jan: Books 1-3 confirmed, the her-ear list cleared, the song lists and pattern direction of Books 4-6 approved,
Book 4 draft heard. From 5 Jan: Books 4-6 drafted from checked sources; new her-ear items wait for her return. Work during the
holiday needs either her messages or a work schedule she approves (not set up).

## Book 2 re-paced: built (1 Dec), a second version beside the current Book 2
music-box-2-repaced-draft.pdf, made by mbook2.py (ids mf0..mf12); mc*.json untouched until she chooses. 11 songs, 33 pages.
Unit 1 Waltz style: The Blue Danube, The First Noel, Brahms's Lullaby, Silent Night, Daisy Bell.
Unit 2 Broken chord: Little Brown Jug, Good King Wenceslas, Minuet in G (a bass line), Greensleeves, Für Elise. Last: Happy Birthday.
The left hand is written from the chord names by one rule per pattern (lh() in mbook2.py); a script checks every left-hand note
is in its chord (Minuet excepted: Bach's bass). Two independent reviews of every page; their findings fixed (see history).

### Her ear list: added 1 Dec
- Book 2 Für Elise, middle part: Beethoven's notes need jumps of a seventh or an octave on quick notes (G to F', E to E').
  Keep the notes and mark the jumps, or simplify that passage for this book?
- Songs checked against one open score only (the rule is two sources, or the composer's own score):
  folk and popular tunes Daisy Bell (Nottingham), Little Brown Jug, The First Noel, Greensleeves, Happy Birthday.
  Blue Danube, Minuet in G, Für Elise, Brahms are composers' scores (accepted as one source). Second sources to be found.
- Daisy Bell: only the chorus is printed. Add the verse (needs a source), or keep the chorus only?
- Daisy Bell line 4 now A minor where the source has A7 (no new black key). Right?
- Font: Atkinson Hyperlegible prints zero with a slash (10, 1500s). Keep, or change? (all books, her brand decision)

## 4 Dec: full audit in stages (her 11:35 'check everything in detail, in stages, and report'; 12:08 'keep going, stop asking')
From now on decisions are made and reported, not asked, except the 'never without her' list in CHECKLIST.md.
- The re-paced Book 2 (mbook2.py, ids mf*) is now THE Book 2: music-box-2-draft.pdf. The old order is music-box-2-old-order-draft.pdf
  (mc*.json; superseded; its Song 10 still has one sharp close to a note head, left as it is).
  music-box-1-repaced-draft.pdf and music-box-2-repaced-draft.pdf are older copies of the current books (not deleted: needs her yes).
- Stage 1 automatic checks: all 86 page files pass. Stage 2 pixel check (new pixel.js): found pale nicks in every staff line at
  every beat (beat lines painted over the staff) and sharps under note heads (Greensleeves chorus, We Three Kings): fixed.
  Stage 3 music check (new content.py): 0 left-hand notes outside their chord in Books 1-3; 35 jumps with no time to move the
  hand listed in fingering-jumps.txt. Stage 4: independent review of Book 1 (first one): fixes in the history row.
- Still open from the Book 1 review, to settle while building on: Camptown right-hand fingering (lines 2 and 4 differ; high C has
  no finger); Morning is a big step for Book 1 (six beats, two black keys, a new chord); several Unit 1 bars where the root on
  beat 1 does not fit the tune note (a half-bar change would fix them); half-box syllables are very small; Yankee Doodle has no
  pattern tag; the old grid has no distinct final barline.

## Book 3 rebuilt on the plan (4 Dec, her "move on to the staff and keep developing")
New generator mbook3.py, ids mg0..mg11, 30 pages, beside the old Book 3 (md*, folk songs on the old plan, kept).
Unit 1 Zigzag and the bass staff: 1 This Old Man (one letter a bar) · 2 Goin' Home (plain notes) · 3 In the Hall of the Mountain King
(A minor) · 4 Minuet in G again, left hand on the bass staff.
Unit 2 Alberti bass: 5 Ode to Joy (one key a beat, left hand in notes) · 6 Twinkle (two keys a beat, quaver boxes) ·
7 Mozart, Sonata in C K. 545, bars 1-4 exactly as written, both hands in the treble clef.
Unit 3 Choosing a pattern (lead sheets): 8 Scotland the Brave · 9 Canon · 10 Twinkle, Yours. Then the pattern card.
Renderer (lesson.py): the left hand on a staff now draws quick pairs, beams, ties and rests like the right hand (rhrow with key='lp');
'lclef': 'treble' gives the left hand a treble clef; 'time' sets a time signature of its own (4/4 in quaver boxes); examples carry
their own time and beam. pixel.js: a long beam is no longer taken for a staff line.
K. 545 checked against two editions (Mutopia K545-1.ly; Humdrum, craigsapp/mozart-piano-sonatas sonata15-1.krn): same notes in both hands.
Minuet left hand written out from the Mutopia score (Music Box 2's letters do not say which D is meant).
All 12 files: overflow 0, clashes 0, layout 0, alignment 0, pixel 0; content.py: 0 left-hand notes outside their chord.
Open for her (her-ear list): Book 3 song list as a whole · This Old Man has one source · Goin' Home is only eight bars ·
K. 545 is four bars (stop there, or add bars 5-8 later) · Kuhlau Sonatina Op. 20 No. 1 (Mutopia, real Alberti, 8 bars) as a possible extra ·
Bach's Prelude in C moved to Book 4 (wide broken chord and pedal) · Scotland the Brave's table has Gm, Dm and A.
Not done yet: a brace joining the two staves, finger numbers for the left hand on the staff, independent page-by-page review of Book 3.

## 4 Dec, afternoon: Book 3 reviewed, Book 1 leftovers settled
Independent page-by-page review of the rebuilt Book 3 (reviewer had not seen the work). Fixed from it:
Minuet left hand bars 25-26 were an octave wrong (taken from a trumpet arrangement): now B D' B, C' E' C' as in the piano score ·
Zigzag is now the bottom and top of the chord as the hand holds it (F: C A, G: B G), so "low, high" is true in every bar and the
hand stays · Scotland the Brave's last bar had four beats in a three-beat bar · Mountain King: fingers and hand place for lines 3-4,
the natural sign explained, "from higher up" corrected (the answer is printed an octave below Grieg's) · Song 1 shows one letter a
bar (new 'show_once') · menu and pattern card agree (Waltz style on both) · Canon text and source note corrected · page 2's promises
about finger numbers and page counts corrected · two quick notes in one box keep separate ledger lines.
Reviewer points left as they are, for her: Mountain King is a full page of new things (A minor, signs, a hand jump) · Scotland the Brave
bar 7 has C over Gm (as in the source) · Canon's last high C is held over G · Minuet lines 5-8 and Songs 8-9 leave fingering to the student.
New in the renderer: a brace joins the two staves of every grand staff (Book 3 new and old); the last line of every Book 1 song
ends with a final barline.
Book 1 leftovers: Camptown fingering (same numbers in lines 2 and 4, the high C has finger 5) · Ode to Joy, Again lines 2 and 4 and
Long, Long Ago line 1 change chord on beat 3 of their last bar (the tune note clashed) · final barline. Decided to leave: in Unit 1
(Roots, one key a bar) passing notes over the held key stay, because one key a bar is that unit's whole rule; Yankee Doodle has no
pattern tag because its left hand is not one of the named patterns. Still open: half-box syllables are small; dotted boxes in Book 1.
All of Books 1, 2 and 3 (new) rebuilt: every page passes overflow, clash, layout, alignment and pixel checks; page numbers run on.

## Books 4-6: candidate song lists (4 Dec, for her to choose; nothing built yet)
Rule kept: a new pattern leads three songs (easy / chords change more often / a real piece that uses it as written); growing songs
return in richer clothes. "M" = an open score is already on disk (Mutopia clone, scratchpad/src/mut); others need a source first.
### Book 4 · Seventh chords -> wide arpeggio and pedal -> Minor colours (normal notation)
Unit 1 Seventh chords: Brahms's Lullaby again, with G7 (M) · Schubert, Heidenröslein D 257 (M) · Schumann, Melody Op. 68 No. 1, as written (M).
Unit 2 Wide arpeggio and pedal: Canon again, bass spread wide (M) · Bach, Prelude in C BWV 846, opening as written (M) ·
  Satie, Gymnopédie No. 1, opening (M) · Beethoven, Moonlight Sonata, opening (M; C sharp minor as written, or moved to A minor: her call).
Unit 3 Minor colours: Greensleeves again (needs a second source) · Tchaikovsky, Old French Song Op. 39 No. 16, as written (M) ·
  Für Elise again, longer (M) · Chopin, Prelude in E minor Op. 28 No. 4 as a stretch piece (M). End of book: Twinkle in a minor colour.
### Book 5 · inversions and Walking bass -> right-hand fills -> Secondary dominants (normal notation)
Unit 1 Inversions and Walking bass: Ode to Joy again, the bass walking · Bach, Air BWV 1068, opening (M) · Joplin, The Entertainer, first strain (M).
Unit 2 Right-hand fills: Amazing Grace again, with fills · Schubert, Wiegenlied D 498 (M) or An die Musik D 547 (M) ·
  Dvořák, Songs My Mother Taught Me Op. 55 No. 4 (M).
Unit 3 Secondary dominants: Brahms, Waltz in A flat Op. 39 No. 15 (M; usually played in A) · Chopin, Prelude in A Op. 28 No. 7, complete as written (M) ·
  Schumann, Träumerei Op. 15 No. 7 (M) as the stretch piece.
### Book 6 · Borrowed chords -> arranging on your own (lead sheets)
Unit 1 Borrowed chords: Gounod, Ave Maria over the Prelude in C from Book 4 (M) · Chopin, Nocturne Op. 9 No. 2, first phrase (M) ·
  Debussy, Clair de lune or Arabesque No. 1, opening (M) · Fauré, Après un rêve (M).
Unit 2 Arranging on your own (lead sheets only): Londonderry Air · Auld Lang Syne · Scarborough Fair · Shenandoah (all traditional; each needs two sources).
End: Twinkle with one easy variation from Mozart's K. 265 (needs a piano source; Mutopia has only a guitar version), then a blank page:
a new melody, arranged by you.
All composers died before 1955; traditional tunes only where no arrangement is copied.

## 4 Dec 16:56, her direction: Book 1 is too long; the staff from Book 2 on; from Book 2 songs longer, closer to the original
Done the same day:
- Book 1 is now 15 songs (21 pages): Hot Cross Buns, Mary Had a Little Lamb, Au Clair de la Lune, Ode to Joy, Jingle Bells, Twinkle,
  When the Saints, Happy Birthday | All My Little Ducklings, Camptown Races, Oh! Susanna, Long Long Ago, Ode to Joy Again |
  Amazing Grace, Happy Birthday Again. Resting (mbook1.py SPARE, data kept): Lightly Row, London Bridge, Are You Sleeping,
  Old MacDonald, Canon (in Book 3), Go Tell Aunt Rhody (now Book 2 Song 1), Morning (waits for Book 2 or 3), Yankee Doodle.
  The 23-song version is in git (commit 6bbe333) and mbook1.pre-trim.py.
- Book 2 is now 12 songs (36 pages), every one on five lines. Song 1 is Go Tell Aunt Rhody with Music Box 1's Block chord, so only
  the staff is new; the Waltz style starts with Song 2. (Before: Songs 1-3 were note heads without lines.) mbook2.pre-staff.py is the old order.
Next, songs to lengthen toward the original (each from a checked score, never from memory):
  Book 2: The Blue Danube (16 bars -> the whole first waltz) · Für Elise (first section -> with the middle section) ·
  Book 3: Goin' Home (8 bars -> the whole theme) · Mountain King (12 bars -> longer) · K. 545 (4 bars -> about 12) · Canon (more rounds).
  Books 4-6: whole pieces or whole sections as the default.

## 4 Dec 17:12-17:16, her direction: whole melodies in Book 2 (too long ones to Book 3); everything visible on the shelf
- The Blue Danube is complete now (the whole main theme, 34 bars, from the Mutopia score incl. its chords) and sits at the end of
  Book 2's Waltz unit as Song 6; The First Noel is the first Waltz style song. Book 2: 12 songs, 37 pages. The second half of the
  Danube has ONE source (the first half was checked earlier): her-ear list.
- Of the tunes that were in Book 1, still cut short: Jingle Bells (chorus only), Long, Long Ago (first half), Goin' Home, Canon, Morning.
  Plan: Jingle Bells and Long, Long Ago complete in Book 2 (need two sources each); Goin' Home whole theme (Mutopia, Dvořák Op. 95),
  Canon with more rounds, Mountain King longer, K. 545 about 12 bars in Book 3.
- Shelf (mbshelf3.py): Songbook opens to Music Box 1, 2, 3 and a fourth door, "Resting songs, older drafts": the eight songs taken
  out of Book 1 as pages of their own (ms1..ms8) and the three older whole drafts. Run mbshelf3.py after every book change.

## 4 Dec evening: whole melodies, second batch
- Book 2 (13 songs, 42 pages). Unit 2 now opens with two songs from Book 1, complete and an octave higher (so the right hand
  never meets the Broken chord): Song 7 Long, Long Ago (A A' B A', 16 bars; Broken chord is new here) and Song 8 Jingle Bells
  (verse and chorus, 32 bars). Little Brown Jug rests (mbook2.py REST2; it is still in the old-order Book 2 draft).
  Order: Rhody · First Noel · Brahms's Lullaby · Silent Night · Daisy Bell · Blue Danube | Long, Long Ago · Jingle Bells ·
  Good King Wenceslas · Minuet in G · Greensleeves · Für Elise | Happy Birthday.
- Book 3 (31 pages): Goin' Home is the whole cor anglais theme now (12 bars of the score = 24 here), from the Mutopia full score
  (woods.notesL.ily); lines 3-4 use A minor (C then A in the Zigzag).
- Decided not to lengthen in Book 3: K. 545 (bars 5-12 are semiquaver scales and a left hand that changes clef: it returns, longer,
  in Book 4 or 5); Canon (after four rounds the violin goes into semiquavers); Mountain King (the piece is that theme again and again).
- HER EAR, one source only: Long, Long Ago line 3 (the middle part; the Tune Archive version sung twice) · Jingle Bells verse ·
  The Blue Danube bars 18-34 · Goin' Home bars 5-12 of the score (one source, but it is the orchestral score itself).
- Still cut short anywhere: Morning (waiting for its place), Für Elise (first section only), Canon, K. 545.

## 4 Dec 21:05, her "let us make it and see": Book 4 begun
mbook4.py, ids mh0..mh3, 12 pages: Unit 1 Seventh chords. 1 Brahms's Lullaby again (G7 in the Waltz style, left hand in notes) ·
2 Schubert, Heidenröslein D 257 (the voice part complete; Schubert's bass and chords in the left hand; D7 and A7) ·
3 Schumann, Melody Op. 68 No. 1 (20 bars, both hands as written; the inner voice of bars 8 and 16 left out).
Renderer: chords on one stem in either hand (seconds split to both sides of the stem, flags, ledger lines); 'lhrow': 1 sends
left-hand chords through the same drawing as single notes; a sign before the second of two quick notes is set closer.
One source each for songs 2 and 3 (an edition of the score): her-ear list. No independent review of Book 4 yet.
Next: Unit 2 Wide arpeggio and pedal (Canon again · Bach, Prelude in C · Satie, Gymnopédie No. 1 · Moonlight opening),
Unit 3 Minor colours (Greensleeves again · Tchaikovsky, Old French Song · Für Elise longer), front pages, pattern card.

## 5 Dec morning: Book 4 Unit 2, Wide arpeggio and pedal (her "carry on making it")
mh4 Canon again (the Book 3 tune at half speed; left hand bottom-fifth-octave-fifth; pedal at every chord) ·
mh5 Bach, Prelude in C BWV 846, bars 1-19 as written (the two left-hand notes start together here) ·
mh6 Satie, Gymnopédie No. 1, bars 1-31 and the second ending, without the repeat (inner chords of the third-last bar left out;
two chords stretch a ninth: "leave out the lowest note if you cannot reach"). Book 4 is now 28 pages.
New: ly2notes.py compiles a Mutopia .ly with LilyPond to MIDI and lists the notes bar by bar; the Bach and Satie notes come from it
(it caught a wrong octave in the Gymnopédie bass). Renderer: a pedal line under the left hand ('ped': 'bar' or 'chord', or per bar 'pd');
a whole-bar rest; chords with a second keep clear of the barline; a sign leans into the box before only when that box has at most one head.
For her: Gymnopédie in Book 4 or later (the left-hand leap and the ninths) · Moonlight is not in yet.
Next: Unit 3 Minor colours (Greensleeves again · Tchaikovsky, Old French Song · Für Elise longer), the pattern card, an independent review of Book 4.

## 5 Dec, 10:00: Book 4 complete as a first draft (Unit 3 Minor colours, pattern card)
mh7 Greensleeves again (Book 2 tune; broken chords in notes, the middle note decides major or minor; pedal) ·
mh8 Tchaikovsky, Old French Song Op. 39 No. 16 (the tune complete, A A B A, read via MIDI; left hand = his bass and inner voice
on one stave) · mh9 Twinkle in C minor (the book's own; Alberti bass in minor; G major as V) · mh10 pattern card. Book 4: 9 songs, 40 pages.
A second Greensleeves edition (Mutopia GreensleevesAcc) agrees with ours except line 2 (B, G sharp, E): her ear.
Chopin's E minor Prelude and Für Elise's middle section need triplets / demisemiquavers the renderer cannot draw yet: Book 5.
An independent review of Book 4 is running.

## 5 Dec: independent review of Book 4, and fixes
No wrong pitches (Bach, Satie and Tchaikovsky match the MIDI readings note for note). Fixed: Old French Song bars 7 and 15 rhythm
(now a tie) · short last lines were stretched (the grand-staff margin rule overrode the line width; since 4 Dec) · ties start at the
note they hold over · a sign is not repeated in its bar (rule added to Book 2's sign list and Book 3's Mountain King) · quick pairs
share one size in a song ('kpair') · a chord's sign has room after the barline · pick-up bars drawn short (Lullaby, Old French Song) ·
bar numbers at every line in Book 4 ('barno') · texts: "as he wrote it" with the change named (Schumann, Bach), Greensleeves' black
keys and line ends, Twinkle's flats, Gymnopédie naturals and ninths, Heidenröslein bars 6-12 and A sharp, Schumann's G7 claim,
"seventh letter", step 2 only where chord names are printed, pattern card.
Left for her: Heidenröslein after Schumann? (2/4, semiquavers and high ledger lines at once) · Gymnopédie in Book 4? · repacking
half-empty pages (about 8 pages) once the content is settled · Greensleeves 6/8 right hand not beamed in groups of three.
All four books rebuilt: 21, 42, 31 and 40 pages; every page passes the automatic checks. rebuild_all.sh rebuilds and checks everything.

## Music Box 5, first draft (5 Dec)

Her 'yes' (5 Dec): triplets and demisemiquavers first, then Chopin and Für Elise. Book 5 = real pieces in normal notation, both hands from open scores.

How the notes get in: `ly2ev.py` runs LilyPond on the Mutopia score with a small logging engraver and writes every printed note with its spelling and length; `ev2tok.py` turns those notes into Music Box boxes. Repeats are played out with `\unfoldRepeats`, then folded back into the score's own first and second time bars. No notes typed by hand.

Pieces in the draft (ids mi1..mi6; mi0 is the plan page):
- Unit 1 · Walking bass and inversions: Bach, Air BWV 1068 (his first-violin line and continuo, complete, 19 bars, repeats); Joplin, The Entertainer (introduction, A A B B A as printed, 54 bars).
- Unit 2 · Right-hand fills: Brahms, Waltz in A-flat, Op. 39 No. 15 (complete, 44 bars).
- Unit 3 · Secondary dominants: Chopin, Preludes Op. 28 Nos. 7 and 4 (complete); Beethoven, Für Elise (complete, 105 bars with repeats).
- Still to come: Ode to Joy with a walking bass, Amazing Grace with fills (her arrangements to approve), Dvořák Songs My Mother Taught Me, the pattern card, an independent review.

Renderer, new for this book: semiquaver boxes (demisemiquavers as pairs); triplets of notes, chords or a rest; 8va; a left hand that changes to the treble clef for a few bars (small clef in the bar); repeat signs and first/second time bars; signs side by side in a chord; quavers and semiquavers beamed together; minims and semibreves in semiquaver boxes; ties inside a bar kept when the merged length cannot be written; each line only as tall as its notes (long pieces); lines per page set by hand where needed.

For her ear: Für Elise leaves out two grace notes and one small note; the Air leaves out two grace notes and the trill; Joplin's "Repeat 8va" on the second strain is mentioned, not printed; the Entertainer stops after the first strain's return (C and D strains later?).

## 5 Dec, 14:13-14:36: Book 5 rebuilt as an accompaniment book (her "that's right, do it")
Her 14:13: the long pieces made the book far too long (the first draft: 61 pages). Her 14:34: the series is an accompaniment book,
for making pretty accompaniments in many shapes, so whole pieces read from the page do not belong. Her 14:36: yes to the plan below.
Each unit: one pattern -> put on two known tunes (melodies already checked in Books 1-4; the left hands are this book's own) ->
"Where it lives": 2-8 bars of a real piece that uses the pattern as written -> Twinkle with the pattern at the end.
Unit 1 Inversions and a walking bass: Ode to Joy, Inversions (C E G / B D G / B F G as minims) · When the Saints (walking bass 1-3-5-6,
  C E G A / G B D E / F A C D) · Where it lives: Bach, Air, bars 1-2 (first violins and continuo) · Where it lives: Joplin,
  The Entertainer, bars 5-8 (stride; E G C, F G B) · Twinkle, Walking. Built 5 Dec night (mi0-mi5).
Unit 2 Right-hand fills: Silent Night (a third or sixth under the long notes) · Brahms's Lullaby (filling the gaps at phrase ends) ·
  Where it lives: Brahms, Waltz Op. 39 No. 15, bars 1-8 · Twinkle, Filled. Next, after she hears Unit 1.
Unit 3 Secondary dominants: Oh! Susanna (D7 before G) · Daisy Bell · Where it lives: Chopin, Prelude in A, bars 9-16 (F sharp 7 to B minor) ·
  Twinkle with D7, E7 and A7 · the pattern card.
Für Elise leaves Book 5 (no accompaniment pattern to show; it grows in Books 2 and 4): taken as the default, she may overrule.
The first draft is kept: mbook5-draft1.py, draft1/ (its sixth song), and music-box-5-first-draft.pdf on the shelf's older drafts.
The scores read with LilyPond for it stay in scores/ (the excerpts use them).
Renderer since the first draft: 'zoom' (a song drawn smaller, for long lines), 'pages' / 'plast' (lines per song page), smaller heads
for two columns of chord signs; layout.js and pixel.js measure zoomed songs at their own scale.
Her listening list for Books 1-5, in one place: HER-EAR.md (to clear before 5 Jan).
