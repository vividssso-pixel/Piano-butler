"""Old whole books against the fixed ones: only the noted places may differ, on the noted pages only.

    python3 check_fix.py <old hb> <old wb> <new dir> [fix-1224.json]     (the record's name; fix-1223.json if left out)
"""
import sys, json, numpy as np, pymupdf as fitz
from cmp import arr, diff
old = {'hb': fitz.open(sys.argv[1]), 'wb': fitz.open(sys.argv[2])}; new = {'hb': fitz.open(sys.argv[3] + '/hb.pdf'), 'wb': fitz.open(sys.argv[3] + '/wb.pdf')}
log = json.load(open(sys.argv[3] + '/' + (sys.argv[4] if len(sys.argv) > 4 else 'fix-1223.json'))); k_ = 110 / 72; bad = 0
boxes = {}
for e in log: boxes.setdefault((e['book'], e['page']), []).extend(e['boxes'])
for b in ('hb', 'wb'):
    assert old[b].page_count == new[b].page_count
    changed = 0
    for i in range(old[b].page_count):
        key = (b, i + 1)
        same_text = old[b][i].get_text() == new[b][i].get_text()
        d = diff(arr(new[b][i]), arr(old[b][i]))
        if key not in boxes:
            if d.max() > 0 or not same_text: bad += 1; print('  UNEXPECTED change on', key, int(d.max()), same_text)
            continue
        changed += 1
        m = np.ones_like(d, dtype=bool)
        for x0, y0, x1, y1 in boxes[key]: m[max(0, int(y0 * k_) - 1):int(y1 * k_) + 2, max(0, int(x0 * k_) - 1):int(x1 * k_) + 2] = False
        out = int(((d > 0) & m).sum())
        if out: bad += 1; ys, xs = np.nonzero((d > 0) & m); print(f'  {key}: {out} px differ outside the noted places (y {ys.min()/k_:.0f}-{ys.max()/k_:.0f}, x {xs.min()/k_:.0f}-{xs.max()/k_:.0f})')
        if '&' in new[b][i].get_text().replace('Read &', '').replace('& listen', '').replace('& Bars', '').replace('READ &','').replace('& LISTEN',''): bad += 1; print('  & still on', key)
    print(b, old[b].page_count, 'pages;', changed, 'changed; fonts not embedded:', sum(1 for pg in new[b] for x in pg.get_fonts() if x[1] == 'n/a' and x[2] != 'Type3'))
print('RESULT:', 'ALL OK' if not bad else f'{bad} problem(s)')
