# Learn S1 "Major scales": held preview and what does not match (nightly rooms run, 11 Dec 2026; Director's note 22:16, job 5)

Built: `learn/s1-preview.html` (noindex, nofollow; linked from nowhere) by `_workspace/learn-s1-preview-1211/make-s1-preview.py`, in the form of the
25 built chapters (template `learn/p9.html`). `learn/s1.html` (the locked card) and the generator's public output are unchanged.
New print files (linked only from the preview): `learn/print/hb-s1.pdf` = Handbook p. 75, `learn/print/wb-s1.pdf` = Workbook p. 73 (cut with qpdf from the whole books;
the printed page number checked on each).

## Checked in Chromium at 390 px (and 1280 px)
- Page: no sideways scroll, no broken pictures, no script errors (React served from npm for the test: the test browser cannot reach cdnjs).
- Opening dialogue: the chapter's first three lines of the Read & listen script, word for word (Butler "A scale climbs from a home note…", Clara "It sounds like a secret knock on a door.", Butler "And every major scale takes the same steps. Remember: tone, tone, semitone, tone, tone, tone, semitone.").
- Reader: `index-preview.html?embed=1#S1` opens on p. 75, five clips listed (0:59, 0:18, 0:26, 0:24, 0:15); "Listen to the whole chapter" pressed: the clock ran (0:03 after 4 s).
- Drill: `drills.html?drill=scales&tab=drill&level=3` (the chapter's own next step in Read & listen, "Build the scale") opens at Question 1/10; two keys pressed: it answers ("Not quite: it was F G A B♭ C D E F", Next →).
- "What works" (last part): small line "From my lessons · Clara Sohyun Park", large line "The way that sticks.", her note cut from the No. 3 text (e2b03b3) only: why line, fingers first (three steps), C major RH and LH pictures, "What I see most" box, the thumb on notes 1 and 4, D major RH picture, F and B change. Body #26296b 18 px, at most two sentences a paragraph, no navy band. All three pictures load.
- Pictures for her: `Claude outputs/_nightly-1211i/for-her/5-s1-preview-top-390.png`, `5-s1-drill-390.png`, `5-s1-what-works-390.png`.

## What does not match (for the Director / her)
1. **Words: the drill says "whole" and "half"; the Handbook p. 75 and the audio say "tone" and "semitone".** Level 3 of the scales drill labels the steps under the keys "whole whole half whole whole whole half". A child who has just heard "tone, tone, semitone" meets other words. Dollhouse's file (drills.src.html; the January plan task changed it within 24 h): proposal, "tone / semitone" on this drill, or one line in the chapter.
2. **The "do" step: drill or Scale finder?** claude/what-works-2026-12-11.md says the scales chapters' "do" link is the Scale finder; Read & listen's next step for S1 is the scales drill, level 3, which the preview uses (as the 25 open chapters use their own drill). The Scale finder could be a second line under "What works" (it is open). Her call.
3. **"What works" teaches fingering; the chapter teaches the pattern of steps.** Both are right; the note says so in its own words ("one rule you can see on the keyboard"). The tones-and-semitones pattern and her "thumb on notes 1 and 4" are two different rules (board question of 11 Dec 03:00 still open).
4. **Navigation on every Learn page is the old one** (Find pieces · Learn · Practise · Print), not the site map's Learn & Practise / Books & Sheets. Same in the 25 open chapters; a generator change (Library) when Learn opens.
5. **Prev/next links left out** on the preview (S1's neighbours E10 and S2 are held); the built chapters have them.
6. **Headline is new**: "Major scales: the same steps in every key" (from the Butler's line); the generator has no HEAD_LINES entry for S1. Description the same idea. Her OK needed.
7. The generator (`_workspace/learn-gen-1203.py`) reads from /tmp paths of 3-4 Dec and cannot be re-run as it stands, so the preview is made from a built page, not by the generator. To open S1 for real: a DIALOG entry for S1 (the three lines above), a HEAD_LINES line, OPEN_CHAPTERS {'S1'}, the "What works" block added to the generator, the sitemap block line.
