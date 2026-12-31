# The calmer look for the piece pages (Director room, 31 Dec 2026; her 21:38 "론도 저 음악분석+연습 디자인좀 다듬어줄 수있어?")
On Mozart K. 485 only (analysis and practice), for her to judge; then the other seven of this frame.
Two lines in the page's <head> after `</style>` (before the lock's line): `<link rel="stylesheet" href="/lib/pb-piece.css?v=1231"><script src="/lib/pb-piece.js?v=1231"></script>`. Taking them out gives the old look back; the page's engine and words are untouched. A rebuild (`page.py`) loses them: put them back.
- Sections: a double line and a title, no navy slabs. A piece: its number, its title, a hairline. The stories: a list, not boxes.
- Long help folds into one line. On the practice page the 26 joins (1+2) left the number wall: they stand beside the title of the piece they belong to.
- Only Play is solid coral; a button that is on is pale navy. The letters above the practice numbers are words (they were never buttons). No yellow in the plan.
- iPad: all 27 numbers in view (two rows). Phone: the number line fades at its edge.
- Test: `python3 _workspace/piece-look-1231/t-look.py .` (48: 320, 390, 820, 1280 px). Not seen: a real iPad or phone, Safari.
