#!/usr/bin/env python3
"""Type 3 glyphs put right (26 Dec 2026). MuPDF's clean_contents wraps a drawn glyph in q ... Q; a glyph must begin with d0 or d1.

    python3 glyphs.py <in.pdf> [<out.pdf>]        (no out: only counts)        Run it last, on both whole books."""
import sys, re
import pymupdf as fitz


def procs(d):
    for x in range(1, d.xref_length()):
        if d.xref_get_key(x, 'Subtype')[1] != '/Type3': continue
        k = d.xref_get_key(x, 'CharProcs'); s = k[1] if k[0] != 'xref' else d.xref_object(int(k[1].split()[0]))
        for r in re.findall(r'(\d+) 0 R', s): yield int(r)


OK = re.compile(rb'\s*(?:[-+\d.]+\s+){2}(?:d0|(?:[-+\d.]+\s+){4}d1)\b')


def fix(d):
    n = 0
    for r in sorted(set(procs(d))):
        b = d.xref_stream(r)
        if OK.match(b): continue
        while not OK.match(b):
            m = re.match(rb'\s*q\b(.*)\bQ\s*$', b, re.S); assert m, (r, b[:80], b[-30:]); b = m.group(1).strip()
        d.update_stream(r, b); n += 1
    return n


if __name__ == '__main__':
    d = fitz.open(sys.argv[1]); a = len(set(procs(d))); print(sys.argv[1], a, 'glyphs,', fix(d), 'put right')
    if len(sys.argv) > 2: d.save(sys.argv[2], garbage=3, deflate=True)
