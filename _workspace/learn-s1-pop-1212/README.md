# Learn S1 pop-up keyboard (her 12 Dec 13:30-13:32, idea queue "Learn S1 / Handbook p. 75" item 2)

One octave C to C with a T or S arc over each step, S in coral at E-F and B-C (as the Handbook p. 75 staircase),
shown as the player's existing Example pop-up (`lens: {k: 'pop'}`) on the two S1 lines where the steps are explained:
clip 0 line 3 "And every major scale takes the same steps. Remember: tone, tone, semitone, ..." (19.3-27.7 s) and
line 4 "The two short steps come between notes three and four, and seven and eight. ..." (27.7-37.2 s).
It goes away at line 5 (the staircase), so the page's own staircase shows again. Words only from Handbook p. 75.

- `make_s1_steps_pop.py` writes the picture's HTML (Inter, navy #26296b, coral #e4572e); `shot.js` renders it 1040 x 470;
  saved as `books/read/pops/S1-steps.webp` (quality 90, 27.9 KB).
- `add_pop.py <files> [--write]` adds the lens to those two lines in `books/read/index.html` and `index-preview.html`;
  it stops unless the CH data round-trips byte-equal and the two lines' text is as expected (128 bytes added per file).
- `probe.js <books/read dir>`: real Chromium playback, 8 probes x 390 (index-preview.html?embed=1, as Learn loads it) and 1280 (index.html):
  16/16 as expected (no pop before line 3, the pop on lines 3-4, loaded, in view, not over the play controls; gone at lines 5 and 7).
  The only console errors were test-setup ones (p076.webp not copied to the test folder; Google Tag Manager blocked in the cloud).
- check_read.py: no problems. S1 is not open (learn/s1.html is the locked card), so nothing public changes.

When the S1 lines change (her 13:30-13:32: Clara's "secret knock" line out, two new lines in), the pop goes on the Butler's
"Every major scale takes the same steps. Remember: ..." line again (re-run add_pop.py with the new indices).
