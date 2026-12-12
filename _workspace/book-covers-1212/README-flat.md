# Flat cream covers (Director's note 12 Dec 22:04; her 22:02 "다른거랑 다 통일 그럼 그대로 적용인거지?")

The PDF covers are made like the Practice Diary's PDF cover: ONE flat colour inside the double frame (#f5edd8, the middle of the
shelf card's cream gradient), no shaded bands at the left and right edges (on the shelf card they are a screen effect of a book's
spine; printed they would be yellowish stripes). Everything else as 86d3d76: frame, THE PIANO BUTLER, bow tie, title, coral line,
foot; back cover bow tie and THEPIANOBUTLER.COM. The shelf cards on printables.html and scales.html stay as they are.

- `make_covers_flat.py <fontdir> <outdir>` = make_covers.py with the gradient and the two inset shadows replaced by the flat colour
  (the unchanged make_covers.py first reprinted 86d3d76's Chords covers pixel-equal). Fonts: @fontsource Inter 400/800, Playfair
  Display 900 (npm), embedded. `render.js` and `assemble.py` as before. Covers in `covers-flat/` (the 86d3d76 ones stay in `covers/`).
- Scales (OPEN, applied): scales-major 15 -> 17, scales-minor 23 -> 25, scales 37 -> 39 pages; inside pages pixel-equal to the
  12 Dec files (60 dpi), unnumbered covers, so every printed page number and cross-reference holds. printables/scales.html: the counts
  (top line, whole-book link, the two cards) and the first Inside picture's alt ("The contents page": the cover is now its own page).
  No print or booklet notes on the page. printables.html's two card counts wait for its 24-hour window: `apply_counts_printables.sh`.
  `apply_scales.sh` (86d3d76's gradient covers) is superseded: do not run it (its md5 checks now stop it anyway).
- Chords (held): 49 pages; same flat covers; p. 13 gains one line in the coral handwriting under "(left hand: …)":
  "the pale ring marks the chord’s root" (her 21:04 "설명 넣어줘"). Built from `_workspace/scale-chord-src-2026-12-12c.tgz`
  (= 12b + that line in chords1212.py; 12b first reprinted the 47-page book and the 37-page Scales book pixel-equal); only p. 13 differs.
