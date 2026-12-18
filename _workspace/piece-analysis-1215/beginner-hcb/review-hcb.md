# Review: analysis/hot-cross-buns.html (held page)

Reviewer: fresh eyes, 2026-12-18. No files edited.
Method: read the page text, the generators and the inline script; viewed shots/part-390-*, part-1280-*; ran my own Playwright pass at 390 (iPhone 13, touch, DPR 3) and 1280. I logged every `lit` class change against time while Listen first played, then tested the practice keyboard, the stars (with a reload), Clap along, font sizes and sideways scroll. My shots are in /tmp/rv/.

## Summary

The music is right. The notes, rhythm, fingers, lyrics, ledger line, hollow minims and paired beams all check out. Playback lighting is exact. Sources check out against the Ballad Index entry (Opie no. 84, Poor Robin's Almanack 1733, Christmas Box 1797). There are no page errors, no sideways scroll, and no internal words or HTML comments.

There are 3 blockers, all about words that clash with what the child sees on the staff ("line", "bar", "time signature"). There are also about 16 points.

---

## 1. Music (engraving and data)

Checked and correct:
- Tune: E D C- | E D C- | C C C C D D D D (quavers) | E D C-, in 4/4. notes.json adds up to 16 beats.
- Notes sit in the right places. E is on the bottom line. D hangs below the staff. C is on a ledger line (middle C). All stems point up.
- Minims are hollow. Quavers are beamed in pairs (C-C C-C D-D D-D).
- Lyrics sit under the right notes. "pen-ny" has a hyphen. "One" is under the first C, "ny," under the fourth C, and "two" under the first D.
- Fingers: 3 2 1 on E D C, and 1 1 1 1 2 2 2 2 in line 3. They match in the scores, under "Fingers:", on the keyboard and in the cards.
- Counts and say-words match the rhythm: 1 2 "3 4" ta ta ta-a, and 1 + 2 + 3 + 4 + with ti on each quaver.

**BLOCKER 1: "four lines" does not match the whole score.** The page says "This is the whole song: four lines" and "Each line of this song is one bar". But the whole score (#wholeTop) shows two staff lines of two bars each. A child told to point to "line 3" will find it halfway along the second staff line. On a staff, "line" also means the five staff lines ("from a line to the next space").
Fix: engrave whole.svg as four systems, one bar each, numbered 1-4 like the map. That matches the map and every "Line N" heading, and it makes the notes bigger on a phone (see point 4). In engrave_hcb.py, force a `\break` after each bar or narrow line-width. Then "Each line of this song is one bar" becomes true on screen.

**BLOCKER 2: Time signature card says "In this piece: At the start of every line."** That is only true because each single bar is engraved on its own. In the whole score, and in real music, 4/4 appears once, at the very start.
Fix: "At the very start of the song." Better still, drop `\time` and `\numericTimeSignature` from the line1-4 excerpts, or keep them and change the wording.

**BLOCKER 3: Bar card says "A small box of music between two lines on the staff."** The staff lines run across. The lines that make a bar are the bar lines, which go up and down. Read as written, this is wrong.
Fix: "A small box of music between two bar lines (the lines that go up and down). Here each bar holds four beats."

POINT 1: whole score, lyrics crowding the fingers. At both widths, the line-1/2 lyrics ("Hot cross buns! Hot cross buns!") almost touch the finger numbers of the second system. At 1280 "buns!" sits right on top of the fingers. If you keep two systems, raise `system-system-spacing` (for example basic-distance 30, padding 10). The four-system fix in Blocker 1 solves this too.

## 2. Text

Facts checked:
- "Long ago, street sellers sang it…" is supported. The Ballad Index page OpOx084 lists Opie/Opie-ODNR 84 and calls it formerly a street cry, citing Poor Robin's Almanack for 1733. Its earliest date is 1797, Christmas Box. The sources list matches.
- Know your piece #1, #3, #4 and #5, the line words and the check answers are all true.
- Term cards: Beat, Crotchet, Quavers, Minim ("white inside, with a stem"), Step ("line to the next space…") and Finger numbers are correct and plain. Five-finger position (thumb on middle C, then D E F G; this song uses 1, 2, 3) is correct.

POINT 2: Know your piece #2, "The tune walks down: E, D, C. Each note is the next key." This is too general. Line 3 goes up (C to D), and from line 1 to line 2 the tune jumps from C up to E, which is not the next key.
Fix: "Lines 1, 2 and 4 go down: E, D, C. Each note is the next key down."

POINT 3: "walks down" and the heading "Line 1: Walking down" add a metaphor, against the no-new-metaphors rule. Use "Line 1: Going down" and "go down".

POINT 4: the staircase picture (.stairs) has no visible caption, only an aria-label. A child sees grey bars with tiny letters and no explanation.
Fix: add one line above the first one: "Each block is a note. A higher block is a higher note. A longer block is a longer note." These words describe the picture and are not a new metaphor.

POINT 5: Sources, "The tune is written here as most children sing it today". "Most children" is an unsourced claim. Use "as it is usually sung today", or name a source.

POINT 6: Sources, "Note names, note values and counting words: the Piano Butler Handbook". This cites our own work. It is fine as a reference, but it is not an outside source. Keep it if house style allows. Otherwise use "standard music terms" or a named theory book.

POINT 7: Check yourself, "How many beats does the last note last?" The double "last" is awkward for a 6-year-old. Use "How many beats do you hold the last note?"

POINT 8: Practice step 3 button "▶ As written" is grown-up jargon. Use "▶ Normal speed".

POINT 9: H2 "Every word" is unclear for a parent. Use "Music words", or keep it if it is the house name across analysis pages.

## 3. Function (Chromium 390 touch and 1280)

Checked and working:
- No sideways scroll: scrollWidth equals innerWidth at 390 and 1280. The only console errors are the blocked googletagmanager requests. No pageerror.
- Listen first: all 17 noteheads light in order, in #wholeTop, the line sections, the count boxes, the stairs blocks, the practice score, the keyboard keys and the map boxes. Measured onsets: 0, 649, 1298, 2598, 3248, 3899, 5198, then every ~325-333 ms through the quavers, then 8465 and 9131 ms. That is exactly 92 bpm (652 ms per beat), with crotchets, minims (2 beats) and quavers (half a beat) right. The lighting clock uses ctx.currentTime minus outputLatency, so light and sound stay together. Each note stays lit for 0.97 of its length.
- Slow uses rate 0.6 (about 55 bpm), with the same logic.
- Pressing the same button again stops it. Starting another sound stops the first.
- Practice keyboard: the glow follows the line (tested on line 3, C C C C D D D D). A wrong key gives "Not that one. Look for the glowing key." Finishing gives "Well done! You found every finger." Each tapped key sounds.
- Stars: three dots, tapped in order, earn "★ Line 3: star earned!". The tab shows "Line 3 ★" and it survives a reload (localStorage).
- Buttons and dots are 44 px high. Keyboard keys are 46x128 at 390.

POINT 10 (function): Clap along in the Rhythm section plays the whole song. The rhythm-section count boxes and noteheads (data-x) only exist for line 1 (ids 0-2) and line 3 (ids 6-13). So during lines 2 and 4 nothing in view lights for 4 beats, and the child thinks it stopped.
Fix, either:
(a) have this button play line 1 and line 3 only, which is what the section shows; or
(b) in setN, map note ids 3-5 and 14-16 onto data-x 0-2 so the "Hot cross buns!" row lights for lines 1, 2 and 4.

POINT 11 (function): the count-in is one click. The clap clicks start one beat before the first note, so a child cannot get ready.
Fix: four clicks (one bar) before the first note, at all Clap along buttons. In play(), loop b from -4 when opts.clap and set t0 = ctx.currentTime + .12 + 4*spb. You could also show "1 2 3 4" lighting in the count row during the count-in.

POINT 12 (function): the Beat card's "Hear it in the piece" plays the song with no clicks, so the beat itself is not heard. Give that button clap mode (clicks on, voice quieter) so the child hears the steady pulse.

## 4. Viewer's eye (phone first)

POINT 13: count boxes do not sit under their notes. The .counts row starts at the left edge of the card, under the clef and 4/4, while the first note is about 70 px in at 390 and about 80 px in at 1280. In line 3 at 390, "1 ti" sits under the clef and "+ ti" under the first C. The brief wants counts under every note.
Fix: give .counts a left padding equal to the first notehead's x in the SVG, measured at load from `[data-n]` getBoundingClientRect. Better, place each .ct at its notehead's x.

POINT 14: tiny text.
- Map box letters (.bs "E D C") are 10 px at 390 and 11 px at 1280.
- Stairs letters are 12 px.
- The say-word under each count (.ct i) is 13 px in pale navy.
- Whole-score lyrics and fingers come out at about 9-10 px at 390.
Raise .bs to 13 px or more and .ct i to 14 px, with full navy for the say-words. The four-system whole score (Blocker 1) makes the notation readable on a phone.

POINT 15: practice tabs wrap at 390. "Line 4" drops onto a second row on its own. Make .ptabs a 4-column grid (equal width, gap 6 px) so all four sit in one row.

POINT 16: the selected tab is filled coral. On this page coral means "a different tune" (map and legend), so a coral "Line 1" suggests line 1 is the different one. Fill the selected tab navy and leave coral for line 3 and the step numbers.

POINT 17: practice step 2 mixes the real piano and the screen. "Put your right thumb on middle C. Tap the key that glows" asks for a thumb on a real key, then a tap on the screen. Also, the on-screen C is not marked as middle C.
Fix: "Tap the glowing key. Say its finger number as you tap." The real-piano thumb instruction belongs in step 3. Optionally label the on-screen C "middle C".

POINT 18: the cards for practice step 2 (Find the fingers) and step 4 (Three in a row) have about 50-60 px of empty space at the bottom at both widths. It looks unfinished. Remove the min-height or bottom padding, or put #kbmsg and #starmsg inside the space, which they already are, and collapse them when empty.

POINT 19: order and length. The "Rhythm" section repeats the line 1 and line 3 scores that appear again right below, under Line by line. On a phone that means four score blocks before Line 2. Consider dropping the two rhythm excerpts and keeping the three note-value tiles, the count sentence and Clap along. The line sections already show the count rows.

## Not a problem (checked)
- No exam, grade or board words. No TODO, Director, "her yes" or codes. No HTML comments.
- Colours: navy #26296b and coral #e4572e plus their tints. Green #2e7d4f appears only in the success state.
- British terms are used throughout: crotchet, quaver, minim, bar.
- Sentences are short and plain, mostly 6-12 words.
