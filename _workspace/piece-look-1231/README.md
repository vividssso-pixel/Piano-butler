# The calmer look for the piece pages (Director room, 31 Dec 2026; her 21:38 "론도 저 음악분석+연습 디자인좀 다듬어줄 수있어?")
On all eight pieces that have the lock (her 31 Dec 22:16-22:17: K. 485 is the standard). **No audio from now on; the talks already made (Für Elise, L’arabesque, the older pages) stay as specials, not for new pieces.** `look_pages.py <site root>` puts the two lines in.
Two lines in the page's <head> after `</style>` (before the lock's line): `<link rel="stylesheet" href="/lib/pb-piece.css?v=1231"><script src="/lib/pb-piece.js?v=1231"></script>`. Taking them out gives the old look back; the page's engine and words are untouched. A rebuild (`page.py`) loses them: put them back.
- Sections: a double line and a title, no navy slabs. A piece: its number, its title, a hairline. The stories: a list, not boxes.
- Long help folds into one line. On the practice page the 26 joins (1+2) left the number wall: they stand beside the title of the piece they belong to.
- Only Play is solid coral; a button that is on is pale navy. The letters above the practice numbers are words (they were never buttons). No yellow in the plan.
- iPad: all 27 numbers in view (two rows). Phone: the number line fades at its edge.
- Test: `t-look.py .` (48) and `t-look-all.py .` (256: 320, 390, 820, 1280 px). Not seen: a real iPad or phone, Safari.

31 Dec 22:25-22:27 (Library): on a computer the number line stands in the text column (it was 1080 px wide), its two buttons on a row that scrolls away; practice pages have Names again (note names on the picture under the keys and on the lit keys; on by default, kept on the device). Both live only in lib/pb-piece.css and lib/pb-piece.js.

31 Dec 23:15 (Library): Names is also on the score itself: each name takes the free place nearest its note (onScore in lib/pb-piece.js); on by default (her word).

1 Jan 2027 (Library; her 00:56 "다 포멀 형식으로 배울 수 있게, 설명은 쉽게 이름은 프로퍼하게"): the parts carry their proper names, explained simply, with a card for each: K. 545 i sonata form (first and second subject, bridge passage, codetta), Sinfonia 13 subject and three expositions (PTNA), Fur Elise rondo form (refrain, episodes), Arabesque and the Debussy ternary form (Debussy now A 1-18, B 19-23, A' 24-39, as in the Practising the Piano study edition), Minuet K. 2 rounded binary, Gymnopedie binary heard twice. The head lines (look, lock, price) now come from onepage/lib.py `look()`, so a rebuild keeps them.

1 Jan 2027, final read (Library; her 01:31): a fresh reviewer read all eight analysis pages against the note tables: one wrong place (K. 545 i, bar 64), small wording; all changed. 226 practice parts start with sound in the test browser. DONE 1 Jan (her 15:14): K. 485 compared with Cotta 1871, every note of 167 bars, two readers; 15 places differ (list in piece-analysis-1215/k485/README.md). Then compared, every bar, with Mozart's own manuscript (her 15:59 'match the original'): it agrees with ours in 14 of the 15; bar 154 changed (left hand D+G), p added in bar 62, pp of bar 166 moved to beat 1.
