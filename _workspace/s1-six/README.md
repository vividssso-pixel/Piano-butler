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
