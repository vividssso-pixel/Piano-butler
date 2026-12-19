# Learn S1 in the six-section template (15 Dec 2026)

Director's note 15 Dec 17:18 (her 17:12 on learn/s1-fun-preview.html: "True or not?" out, the page feels busy, how to make it clear and easy to read; 17:16-17:18: show a real page first, apply later). Library room. **HELD**: `learn/s1-six-preview.html` has `noindex, nofollow`, no page links it, it is not in the sitemap; GA events carry `held: true`, `page: 's1-six'`. After her push: thepianobutler.com/learn/s1-six-preview.html.

Not touched: learn/s1-fun-preview.html (read only), learn/s1.html, learn/s1-preview.html, books/read, the pictures.

## The template (`six_template.py`, `six_page(ch)`)
Same six sections, same order, for every later chapter:
1. **The question**: one line, the hook (h1). No box.
2. **The idea**: dictionary-short definitions + ONE picture. No box.
3. **Listen and watch**: the moving picture, the Butler / Clara dialogue, the Read & listen player. All the fun lives here.
4. **Try it**: one task at the keys. Navy-bordered box.
5. **Good to know**: one fact, collapsed until tapped. Coral left-bar box.
6. **Check**: three questions, answers on tap; the third returns to the hook and reveals its answer. Navy-bordered box.
Only two box styles on the page: `.nb` (navy border) and `.cb` (coral left bar). A chapter is a dict (see `make-s1-six.py` for every key); `six_page()` asserts exactly three check questions.

## S1 content (from s1-fun-preview.html; facts and sources unchanged, _workspace/s1-fun/SOURCES.md)
- Hook: "Why did Chopin teach C major last?"
- Idea: major scale (the Butler's definition + the step pattern), semitone, tone; picture P-semi.webp.
- Listen and watch: S-major.webp, the three dialogue lines, Read & listen S1 (embedded as before).
- Try it: the keyboard and the three play buttons with "Which note sounded wrong?" (script cut unchanged from the fun page).
- Good to know: the key signature (G major's F♯), S-keysig.webp inside, collapsed.
- Check: (1) C major's two semitones, (2) the steps, (3) Chopin's answer (B major first; the hand on E F♯ G♯ A♯ B; C major last) with its source line.
- `make-s1-six.py` asserts that every fact line is on the fun page word for word.

Left out (her "no other extras"): True or not? (both cards), the Scale finder button, the 10-question drill (Check it), the Print it picture cards (now a plain "Print it" line at the foot), "How I teach this", the parents' note, "Puzzle solved.", the hook's long text box.

## Checks
`tests/check-s1-six.js` (cloud Chromium, 390 and 1280): the six sections in order; no sideways scroll; no audio before a press; Good to know closed at load; G on white keys lights 67 69 71 72 74 76 77 79 and marks F; Q3 reveals Chopin's answer; events try_play, gtk_open, try_reveal, check_reveal all with held + page; no page errors: ALL OK. Bordered elements on the page: only `.nb`, `.cb`, the keys, the buttons and the dividers. Screenshots looked at (390 top to bottom, open and closed; 1280). Not checked: Safari, a real phone.

## Revised 15 Dec 23:16 (Director's note; her review of the first version)
Her words: picture first, then the idea, then the concepts you need (key signature, semitone, tone), and Good to know with Check in one block; a drill in place of Try it.
**The new order, the same for every chapter** (`six_template.py`, `six_page(ch)`; the keys are listed in its docstring):
- head: the hook question as the h1 (kicker, byline).
- 1 **Picture**: the chapter's main picture, moving where it has a moving version (S1: S-major.webp, animated), and the Butler's one line under it (S1: "Every major scale takes the same steps."). No caption: the picture already carries its own Butler line.
- 2 **The idea**: the ONE definition (S1: Major scale = tone, tone, semitone, tone, tone, tone, semitone).
- 3 **Good to have first**: every term the chapter's text uses, a dictionary line each, read word for word from the app's dictionary (`_workspace/concept-book-kit/sc/terms31.json`, defEn), with a link to its own chapter: octave (p2), semitone and tone (p7), sharp (p8), key signature (s3). One to six terms (asserted). Event `prereq_click`.
- 4 **Listen and watch**: the dialogue (coral bar) and the Read & listen player, as before.
- 5 **Drill** (in place of Try it): the drill the chapter already had, `drills.html?drill=scales&tab=drill&level=3` (learn/s1-preview.html, s1-fun-preview.html; no `site=1`, which only changes the ear-training and metronome views), in a frame on the page; the Learn pages' own frame script shows only the question card; when the ten are done, "Your score: N / 10" appears on the page under it; `drill_done {score}`. The keyboard "Which note sounded wrong?" is out; its answer is now the one fact in 6.
- 6 **Good to know · Check**, one navy block: the hook's answer on tap (Chopin; `gtk_open`), the one fact (start on G: F becomes F♯; the key signature of G major, S-keysig.webp), and three questions with answers on tap (C major's semitones; the steps; start on G, which note changes).
Two box styles only (.nb navy border: Drill, closing block; .cb coral bar: dialogue). P-semi.webp is no longer on the page.
Checks (`tests/check-s1-six.js node tests/check-s1-six.js SITE NODE_MODULES`, cloud Chromium; React 18.2.0 from npm for drills.html): 390 as a phone (touch, taps) and 1280: sections pic, idea, first, listen, drill, close in order; picture first; five terms with the right chapter links; only the two box styles; hook answer closed at load; the drill shows Question 1 inside the page and all ten questions played by tapping the scale's keys; "Your score: 10 / 10" on the page; Chopin opens; events drill_done (score), gtk_open, 3 x check_reveal, all with held + page; no sideways scroll before and after opening; no page errors: ALL OK. Not checked: Safari, a real phone.

## 19 Dec 2026 (nightly run): the Read & listen frame stops growing
The same fix the other 75 learn pages got in 37d2fda (`../learn-frame-1216/`), in `six_template.py`; the page rebuilt from it differs in that one line. Measured in cloud Chromium over 9 s at 320 / 390 / 1280: before, 4 px taller every 1.5 s (390: 1223 to 1247 px); after, steady (1263 / 1213 / 1490 px) and nothing cut. `tests/check-s1-six.js`: ALL OK. Still HELD. Not checked: Safari, a real phone.
