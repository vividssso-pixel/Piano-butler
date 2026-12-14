# Fresh review: Styles through time, Baroque 1 "The little signs: ornaments" (14 Dec 2026)

Read: pages.py (P1, P2), build_audio.py (CLIPS), SOURCES.md, PLAN.md, x/p-1.png, x/p-2.png.
Re-opened this run: CCARH Explication, CPEB1 (§1), CPEB5 (§5), CPE Bach §30 (Pralltriller), Mutopia BWV 772 .ly (bars 1-5),
Henle 1592 preface, DIRST excerpt, NBS, PENN. All dates, ages and names check out. Note sequences check out
(octaves computed from `\relative c'`): bar 1 = C4 D4 E4 F4 D4 E4 C4 | G4 C5 B4(prall) C5; bar 5 = A4 D4 C5.(mordent) D5 B4 A4 G4 F#4.
Trillo D C D C D C, Mordant C B C and Cadence D C B C match EXP, in the figure, the text and the audio.

Verdict: no BLOCKER. 7 FIX, several NOTEs.

## 1. Facts against the sources

**FIX 1: Scheibe goes past DIRST.** The page and audio both say: "Bach wrote his ornaments out in full notes, and this, Scheibe said, hid the beauty of the melody."
DIRST actually says "thick counterpoint and written-out ornaments obscured the beauty and perfection of a more natural art". It does not say "of the melody". "Little natural melody" is a separate complaint.
Replace with: "One complaint: Bach wrote his ornaments out in full notes. This, with his thick counterpoint, hid the beauty of the music, Scheibe said." Make the same change in the audio, and in SOURCES row 13.

**FIX 2: The magazine title.** "*Der critische Musikus*" should be "*Der critische Musicus*", the spelling BPMD gives ("Critische Musicus"). Also fix SOURCES row 12.
Optional, from DIRST ("anonymous letter … Scheibe himself"): "wrote, in an unsigned letter in his magazine, …".

**FIX 3: The table's title is presented as a quotation but is not the source's wording.** The page has *"Explanation of various signs, showing how to play certain ornaments nicely"*. The CCARH gloss reads "**suggesting** how to play". Use "suggesting", or drop the italics and paraphrase.

**FIX 4: "written out beside it".** CCARH says the sign is in the upper staff and the realisation is "in the lower" staff.
- Page: "with the notes to play written out beside it" → "with the notes to play written out below it".
- Audio: "…written out beside it" → "…written out below it".

**FIX 5: An unsourced generalisation in Background.** "…a kind of shorthand, and the player knew what each sign meant." No source supports this. Bach writing a table for his son suggests the signs had to be learned.
Replace with: "Composers of Bach's time marked ornaments with little signs, a kind of shorthand." Audio: delete "The player knew what each sign meant."

**FIX 6: The audio drops "probably".** The audio says "A few years later, early versions of his Inventions went into the same little book." Henle says "probably entered around 1722/23".
Replace with: "Probably a few years later, early versions of his Inventions went into the same little book." Henle also supports "early versions" ("an early textual layer … that differs from A2"), so that part is fine.

**NOTE: "Near the front".** This rests only on a UNT search-result contents list, which was not opened. Open it, or cut to "In it he wrote a table: …" (page and audio).

**NOTE: "always" is attributed, so it is fine.** "C. P. E. Bach wrote that a trill always begins on the note above" is correct: CPEB5 says "allezeit".
The house rule "So in Bach, start a trill on the upper note" is fair, but bar 1 itself is the special case (see FIX 7). Consider adding a short clause there.

**NOTE: CPEB1 paraphrase.** "indispensable … connect the notes, bring them to life, give them weight where needed" matches "indispensable", "connect the notes, animate them", "emphasis and weight … if needed". OK.

**NOTE: Book dates and places.** 22 Jan 1720, "Cöthen" (PENN), Yale (PENN, Henle) and Friedemann aged nine (born 22 Nov 1710) are all OK.
The Minuet: NBS supports "copied … from an extensive suite by Christian Petzold", "confidant", "long been attributed". OK.
For diploma readers you could add "(BWV Anh. 114)" after "Minuet in G major".

## 2. Page vs audio
- These match: the trill, mordent and turn spoken and played; bar 1; bar 5; Try it (TR, then TRC on C); the true-or-not.
- The differences are FIX 4, FIX 5 and FIX 6 above. Apply each fix to both.
- NOTE: The audio's viva line folds questions 1 and 2 into one ("Name each sign, say where you found out…"). That is fine.

## 3. Musical correctness

**FIX 7: The bar-1 trill re-strikes the C.** The page has "Start on the C above: **C B C B**, then on to C." The audio has `TRILL = … G4/2 C5/2 C5/8 B4/8 C5/8 B4/8 C5*1.5`.
The note just before the B is already C5. The upper-note start therefore re-strikes the same C at once, which sounds like a stutter. Most teachers and editions would not play it that way.
C. P. E. Bach's half trill (Pralltriller), Versuch I/2/3 §30 (https://versuch.cpebach.org/v-html/part-I/chapter-2/section-3/I-2-3-p30.html), shows the half trill with ties: "every note has to be played with the exception of the second G and the last F". The tied upper note is held, not struck again.
Suggested page text: "The C before it is already the note above, so hold it on into the trill: (C) **B C B**, then on to C."
Suggested sound: `TRILL = 'R/4 C4/4 D4/4 E4/4 F4/4 D4/4 E4/4 C4/4 G4/2 C5*0.625 B4/8 C5/8 B4/8 C5*1.5'`. This is one held C, then B C B C.
Add a CPEB30 row to SOURCES. If you would rather not add a source, at least keep the sound and the text the same, and say "the trill starts on the C above (the C you have just played)".
Four quick notes for a short trill in a quaver is a reasonable choice.

**FIX (small): "A long C" in bar 5.** The C is a dotted quaver, so "long" is misleading. Use "A dotted C with a mordent sign: C B C, quickly, then hold the C." The audio's "a long C carries…" becomes "a dotted C carries…".
The sound BAR5 (C5/8 B4/8 C5/2 = a dotted quaver, then D5 B4 A4 G4 F#4 in semiquavers) is correct.

**NOTE: Try it.** "start it on C, and listen to the difference" is a good ear task. TRC is C D C D C (5 notes vs 6), which is fine.

## 4. Fun and tone
- Warm, short lines, British English ("programme", "bar", "told off"). Clara's lines are natural. "He did. And so do we." works well.
- The Scheibe story is fun and on topic. Clara's "So when the notes are written out, I just play them?" turns it neatly back to practice.
- NOTE: "sparkles" / "That sparkle is an ornament" is Clara's word for a sound rather than a teaching metaphor. It is acceptable, but if the no-new-metaphors rule is strict, change it to "The second one has extra notes, on the B!" / "Those extra notes are an ornament."
- NOTE: On page 2, "Yes. And where Bach writes a sign, use his table." stands alone after Clara's line with no speaker. Readers may not see that it is the Butler's answer.

## 5. Say it in your own words and viva
- The model answer is accurate and examinable, because it cites the composer's table and a treatise of the time. This is exactly the AMEB "performance conventions of the time" point. It answers "why" with evidence, which is right for a viva.
- Viva questions 1 to 3 are useful. Question 3 (programme note) suits Trinity FTCL and ABRSM LRSM Unit 2, as PLAN says.
- NOTE: In the question 1 outline, adding "say where it starts (upper note) and how many notes" would make the answer more concrete.
- NOTE: In question 3, "the player's decoration" is unsourced wording. It is harmless, but "a few quick notes around the main note" (the episode's own wording) is safer.
- PLAN syllabus claims (AMEB p. xii, ABRSM Unit 2, Trinity ATCL/LTCL/FTCL) are consistent with SOURCES. Not re-opened.

## 6. Layout (renders)

**FIX: The turn ("Cadence") sign is unclear.** It is drawn as a single tilde, which looks almost the same as the trill's wavy line. It needs to read as a lying S with curled ends (∽), or use a music-font glyph.

NOTES:
- The mordent's vertical stroke sits slightly left of the wave's centre. Centre it.
- The figure caption is in the large handwriting font and wraps to two lines, so it is bigger than the panel labels. Use the plain caption size, or shorten it: "Three signs from Bach's table, on C (coral: start here)".
- Page 1 has some empty space at the bottom. That is acceptable.
- Page 2 is clean: the table, boxes and links all fit and nothing is clipped.
