#!/usr/bin/env python3
"""The copyright line of her 16 Dec 00:10 call (claude/decision-copyright-line-2026-12-16.md)
in the two activity books linked from the app: books/pitch-games.pdf (6 pp.) and
books/rhythm-activities-games.pdf (26 pp.).

Old foot line (every page that has one):
    "Free for personal and classroom use. Share the link, not the file. © Piano Butler"
New:
    "© 2026 Piano Butler. All rights reserved."

Method: the generators (pgames.py, fun.py, bank.py) need the November cloud pipeline
(/tmp/claude-0/..., rebuild.sh), which is not on the Mac, so the live PDFs are edited in
place: the old line's text is redacted (text only: no picture, rule or bow tie is touched,
no fill), and the new line is written in the same font (Atkinson Hyperlegible Regular,
7.875 pt, #6d6f9c) on the same baseline:
  - one-line feet (pitch games pp. 1-6, rhythm pp. 14-26): right-aligned to the old line's
    right edge;
  - two-line feet (rhythm pp. 10-13, the activity bank): one line at the old first line's
    left edge and baseline.
Pages without the old line (rhythm pp. 1-9) are not touched.

Usage: python3 copyright-books-1216.py <in_dir> <out_dir> <AtkinsonHyperlegible-Regular.ttf>
"""
import sys, os
import pymupdf as fitz

OLD = 'Free for personal and classroom use. Share the link, not the file. © Piano Butler'
OLD1 = 'Free for personal and classroom use. Share the link, not the file.'
OLD2 = '© Piano Butler'
NEW = '© 2026 Piano Butler. All rights reserved.'
FILES = ['pitch-games.pdf', 'rhythm-activities-games.pdf']


def spans(page):
    for b in page.get_text('rawdict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                t = ''.join(c['c'] for c in s['chars'])
                yield t, s


def fix(src, dst, fontfile):
    font = fitz.Font(fontfile=fontfile)
    doc = fitz.open(src)
    report = []
    for i, page in enumerate(doc):
        one, first, second = [], [], []
        for t, s in spans(page):
            if t == OLD:
                one.append(s)
            elif t == OLD1:
                first.append(s)
            elif t == OLD2:
                second.append(s)
        if not (one or first or second):
            report.append((i + 1, 'none'))
            continue
        assert (len(one), len(first), len(second)) in [(1, 0, 0), (0, 1, 1)], (src, i, len(one), len(first), len(second))
        s0 = one[0] if one else first[0]
        size = s0['size']
        color = s0['color']
        rgb = tuple(((color >> k) & 255) / 255 for k in (16, 8, 0))
        ox, oy = s0['origin']
        if one:
            right = s0['bbox'][2]
            x = right - font.text_length(NEW, size)
            kind = 'right'
        else:
            x = ox
            kind = 'left'
        for s in one + first + second:
            r = fitz.Rect(s['bbox'])
            page.add_redact_annot(r, fill=False)
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,
                              graphics=fitz.PDF_REDACT_LINE_ART_NONE,
                              text=fitz.PDF_REDACT_TEXT_REMOVE)
        page.insert_font(fontname='AHReg', fontbuffer=font.buffer)
        page.insert_text((x, oy), NEW, fontname='AHReg', fontsize=size, color=rgb)
        report.append((i + 1, kind))
    doc.save(dst, garbage=3, deflate=True)
    return report


if __name__ == '__main__':
    ind, outd, ff = sys.argv[1:4]
    os.makedirs(outd, exist_ok=True)
    for f in FILES:
        rep = fix(os.path.join(ind, f), os.path.join(outd, f), ff)
        print(f, rep)
