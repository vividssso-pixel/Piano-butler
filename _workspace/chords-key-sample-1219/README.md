# The Chords book by key: ONE sample page (C major), a sketch

Plan 3 of claude/director-queue-2026-12-18.md; the plan is the project doc claude/plan-chords-by-key-2026-12-19.md.
No book, page or PDF on the site or the shelf is changed. Pictures: `Claude outputs/_nightly-1219k/for-her/`.

- `tar xzf _workspace/scale-chord-src-2026-12-12c.tgz` (gitignored) gives the folder `sc`.
- `python3 make-key-sample.py <sc> <out> [key]`: keyboards by the book's kb2.py, fonts from its cleanbook-chords.html; note names computed from the key.
- `node print.js <html> <pdf>`: A4 PDF and an overflow check.
- White-key majors only. Black-key majors stop: the book has no arpeggio fingering for them. The rest of the layout was tried on D flat and fits one page.

Checked by the run against the Chords book pp. 11-13, 21, 43-47 and Handbook p. 89: same notes, numerals, names and fingers.
Not checked: a fresh reviewer, a real print, anyone's hands.
