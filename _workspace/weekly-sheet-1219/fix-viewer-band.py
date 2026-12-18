# python3 fix-viewer-band.py <pdf> [...]   (in place)
# The shared template draws the five staff lines behind a sheet's title as a CSS repeating gradient; Chromium prints that as a
# function shading (ShadingType 1), which the site's viewer (lib/pdfjs, 3.11) cannot draw: it paints a solid pink band.
# This puts the same five lines in as plain rectangles. Nothing else in the file changes. A fixed file is left alone.
import sys, re, pymupdf
PAT = re.compile(rb'/Pattern CS/Pattern cs/(P\d+) SCN/\1 scn\n((?:/G\d+ gs\n)?)([\d.]+) ([\d.]+) ([\d.]+) 30 re\nf\n')
def lines(m):
    x, y, w = m.group(3), float(m.group(4)), m.group(5)
    r = b''.join(b'%s %s %s 1.6 re\n' % (x, b'%.1f' % (y + 4.4 + 6 * k), w) for k in range(5))
    return b'.149 .1608 .4196 rg\n' + m.group(2) + r + b'f\n'
for f in sys.argv[1:]:
    d = pymupdf.open(f); n = 0
    bad = any(re.search(r'/ShadingType 1\b', d.xref_object(x, compressed=True)) for x in range(1, d.xref_length()))
    if not bad: print('nothing to fix', f); continue
    for p in d:
        for x in p.get_contents():
            s, k = PAT.subn(lines, d.xref_stream(x))
            assert not re.search(rb'/P\d+ scn', s), (f, 'a pattern is left')      # a sheet can have two titles: the second has no gs line
            if k: d.update_stream(x, s); n += k; d.xref_set_key(p.xref, 'Resources/Pattern', 'null')
    assert n >= 1, f
    b = d.tobytes(garbage=3, deflate=True); d.close()
    e = pymupdf.open('pdf', b); assert not any(re.search(r'/ShadingType 1\b', e.xref_object(x, compressed=True)) for x in range(1, e.xref_length())), f
    open(f, 'wb').write(b); print('fixed', n, f)
