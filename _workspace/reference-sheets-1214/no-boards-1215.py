#!/usr/bin/env python3
# Her 15 Dec 10:36 ("여기에 특정시험을 쓰지는 말자 ... 세개 다 특정 시험 멘션만 빼줘"); Director's note 10:37.
# The three reference sheets' pages name no exam or exam board: the "For exams" box and the
# "not affiliated with AMEB, ABRSM or Trinity College London" sentence are taken out. Nothing else changes.
# The pages were last changed by exact replacements (3104fed, 45d8e11, 5457e73), not by
# _workspace/printables-doors/make-pages.py, so this applies the same exact-once replacements;
# make-pages.py has the same rule (NO_BOARD) so a future re-run does not bring them back.
# Usage: python3 no-boards-1215.py <repo root>
import re, sys, os
ROOT = sys.argv[1]
PAGES = ['key-signatures-chart', 'music-signs-and-symbols', 'italian-music-terms']
AFF = ' Piano Butler is independent and is not affiliated with AMEB, ABRSM or Trinity College London.'
for p in PAGES:
    f = os.path.join(ROOT, 'printables', p + '.html')
    s = open(f, encoding='utf-8').read()
    boxes = re.findall(r'<p class="exam"><b>For exams</b>[^<]*</p>', s)
    if len(boxes) != 1 or s.count(AFF) != 1:
        sys.exit('%s: expected one exam box and one affiliation line, found %d and %d (already done?)' % (p, len(boxes), s.count(AFF)))
    s = s.replace(boxes[0], '').replace(AFF, '')
    for w in ('AMEB', 'ABRSM', 'Trinity', 'yllabus', 'For exams', 'General Knowledge', 'Preliminary', 'Grade '):
        if w in s: sys.exit('%s: "%s" still on the page' % (p, w))
    open(f, 'w', encoding='utf-8').write(s)
    print(p, 'done')
