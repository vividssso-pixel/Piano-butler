#!/usr/bin/env python3
"""The King's and the Queen's lines on the Workbook's Learn pages: only those that teach stay, 25 Dec 2026 night (Library window 2;
her 22:58 "농담도 교육적으로 도움에 되면 남기고 아닌건 가려야지 너가").

    python3 lines_1225.py <hb.pdf> <wb.pdf> <out dir>          (input: Handbook of secret_1225.py, Workbook of bigger2_1225.py)

The test: does the line alone bring back what the page teaches, for a child who has not heard the story? 42 lines do. 30 do not and go;
the chess piece stays, so that every Learn page keeps one shape. Nothing is put in their place."""
import sys, os, json, shutil
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import fix_1225w as W
WHY = {'says something wrong': (12, 43, 69, 77), 'needs the story': (9, 16, 31, 36, 46, 48, 49, 57, 64, 65, 73, 75, 78, 82, 91, 97, 121), 'shows nothing of the page': (10, 18, 23, 53, 104, 106, 107, 117, 125)}
if __name__ == '__main__':
    out = sys.argv[3]; os.makedirs(out, exist_ok=True); w = fitz.open(sys.argv[2]); LOG = []; left = 0
    for why, pages in WHY.items():
        for n in pages:
            p = w[n - 1]; q = [r for r in W.runs(p) if '“' in r[3] and r[0] < 100 and r[1] > 250]; assert len(q) == 1, (n, q); q = q[0]; assert '”' in q[3]
            W.cut(p, q); assert '“' not in w.reload_page(p).get_text('text', clip=fitz.Rect(250, 60, 595, 105)); LOG.append({'book': 'wb', 'page': n, 'old': q[3].strip(), 'new': 'out: ' + why, 'boxes': [[q[1] - 4, 68, 536.4, 106]]})
    for p in w: left += any('“' in r[3] and r[0] < 100 and r[1] > 250 for r in W.runs(p))
    w.save(out + '/wb.pdf', garbage=3, deflate=True); shutil.copyfile(sys.argv[1], out + '/hb.pdf'); json.dump(LOG, open(out + '/fix-1225l.json', 'w'), ensure_ascii=False, indent=1); print(len(LOG), 'lines out,', left, 'stay')
