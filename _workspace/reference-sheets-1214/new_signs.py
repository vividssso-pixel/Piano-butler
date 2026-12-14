# Drawings for the signs added to the Signs sheet on 14 Dec 2026 (Director's note 13:31; her 13:29
# "유용하게 쓰일 수 있는 건 추가해도 좋으니 ... 많이 나오는 기호들 ... 밸런스 맞게").
# Same box and style as the app's drawings (viewBox 0 0 64 48, navy, staff lines at half opacity).
# Clefs, common / cut common time and the sharp are the outlines of Noto Music's glyphs (glyph_paths.json, made by
# make-glyph-paths.py), drawn as shapes, so the print does not depend on a music font being present.
import json, os

NAVY = '#26296b'
HERE = os.path.dirname(os.path.abspath(__file__))
GP = json.load(open(os.path.join(HERE, 'glyph_paths.json'), encoding='utf-8'))
OPEN = '<svg viewBox="0 0 64 48" width="39.68" height="29.76" style="display:block;overflow:visible">'


def staff(top, s, x1=6, x2=58):
    return ''.join(f'<line x1="{x1}" y1="{top + i * s}" x2="{x2}" y2="{top + i * s}" stroke="{NAVY}" '
                   f'stroke-width="1" stroke-opacity="0.5" stroke-linecap="round"></line>' for i in range(5))


def glyph(name, x, bottom, s, cy=None):
    """A font glyph on a staff whose bottom line is at y=bottom with line spacing s (font: lines at 0, 250, ... 1000).
    cy: put the glyph's own vertical centre at this y instead (accidentals)."""
    g = GP[name]
    k = s / 250
    if cy is not None:
        b = g['bbox']
        bottom = cy + (b[1] + b[3]) / 2 * k
    return (f'<path transform="translate({x - g["bbox"][0] * k:.2f} {bottom}) scale({k:.4f} {-k:.4f})" '
            f'd="{g["d"]}" fill="{NAVY}"></path>')


def note(x, y, stem_up=True, hollow=False, stem=24):
    head = (f'<ellipse cx="{x}" cy="{y}" rx="5.6" ry="4" transform="rotate(-20 {x} {y})" '
            + (f'fill="#fff" stroke="{NAVY}" stroke-width="1.6"' if hollow else f'fill="{NAVY}"') + '></ellipse>')
    if stem_up:
        st = f'<line x1="{x + 5.1}" y1="{y}" x2="{x + 5.1}" y2="{y - stem}" stroke="{NAVY}" stroke-width="1.6"></line>'
    else:
        st = f'<line x1="{x - 5.1}" y1="{y}" x2="{x - 5.1}" y2="{y + stem}" stroke="{NAVY}" stroke-width="1.6"></line>'
    return head + st


def text(t, x, y, size, italic=True, weight=900, anchor='middle', family='Georgia, serif'):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{family}" '
            + ('font-style="italic" ' if italic else '') +
            f'font-weight="{weight}" font-size="{size}" fill="{NAVY}">{t}</text>')


def two_lines(a, b, size=15):
    return OPEN + text(a, 32, 21, size) + text(b, 32, 39, size) + '</svg>'


def new_glyphs():
    g = {}
    # staff: five lines, four spaces
    g['staff'] = OPEN + staff(8, 8) + '</svg>'
    # treble clef: curls round line 2 (G); bass clef: dots either side of line 4 (F)
    g['treble'] = OPEN + staff(12, 6) + glyph('treble', 10, 36, 6) + '</svg>'
    g['bass'] = OPEN + staff(12, 6) + glyph('bass', 10, 33, 6) + '</svg>'   # font's F line half a space high: dots round line 4 (review 1214t)
    # key signature: treble clef, F sharp (top line) and C sharp (third space): two sharps, D major
    g['keysig'] = (OPEN + staff(12, 6) + glyph('treble', 7, 36, 6)
                   + glyph('sharp', 30, 0, 6, cy=12) + glyph('sharp', 40, 0, 6, cy=21) + '</svg>')
    # common time and cut common time, on the staff
    # time signature 3/4: each number fills two spaces (top: lines 3-5, bottom: lines 1-3)
    g['timesig'] = (OPEN + staff(12, 6) + text('3', 32, 22.9, 13.5, italic=False, weight=900, family='Inter, sans-serif')
                    + text('4', 32, 34.9, 13.5, italic=False, weight=900, family='Inter, sans-serif') + '</svg>')
    g['common'] = OPEN + staff(12, 6) + glyph('common', 26, 36, 6) + '</svg>'
    g['cut'] = OPEN + staff(12, 6) + glyph('cut', 26, 36, 6) + '</svg>'
    # triplet: three quavers beamed together, a small 3 over the beam
    tri = ''.join(note(x, 36, stem=22) for x in (14, 30, 46))
    tri += f'<rect x="18.3" y="12.5" width="33.6" height="3.6" fill="{NAVY}"></rect>'
    tri += text('3', 35, 9, 11, italic=True, weight=800)
    g['triplet'] = OPEN + tri + '</svg>'
    # multi-bar rest: a thick bar on the middle line, the number of bars above
    mr = staff(14, 6)
    mr += f'<rect x="17" y="23.2" width="30" height="5.6" fill="{NAVY}"></rect>'
    mr += f'<line x1="17" y1="20" x2="17" y2="32" stroke="{NAVY}" stroke-width="1.6"></line>'
    mr += f'<line x1="47" y1="20" x2="47" y2="32" stroke="{NAVY}" stroke-width="1.6"></line>'
    mr += text('4', 32, 10, 13, italic=False, weight=900)
    g['multirest'] = OPEN + mr + '</svg>'
    # phrase mark: one long curve over a line of four notes
    ph = ''.join(note(x, y, stem=16) for x, y in ((8, 40), (23, 34), (38, 37), (53, 42)))
    ph += f'<path d="M3 16 Q31 -6 61 20" fill="none" stroke="{NAVY}" stroke-width="1.6" stroke-linecap="round"></path>'
    g['phrase'] = OPEN + ph + '</svg>'
    # tremolo: a minim with three slashes through its stem
    tr = note(28, 38, hollow=True, stem=30)
    for y in (14, 20, 26):
        tr += f'<path d="M26.5 {y + 3} L40.5 {y - 1}" stroke="{NAVY}" stroke-width="3.2" stroke-linecap="butt"></path>'
    g['tremolo'] = OPEN + tr + '</svg>'
    # finger numbers: small numbers over the notes
    fg = note(20, 40, stem=18) + note(44, 36, stem=18)
    fg += text('1', 20, 16, 12, italic=False, weight=800) + text('3', 44, 12, 12, italic=False, weight=800)
    g['finger'] = OPEN + fg + '</svg>'
    g['rhlh'] = two_lines('r.h.', 'l.h.')
    g['mdms'] = two_lines('m.d.', 'm.s.')
    g['dcfine'] = two_lines('D.C.', 'al Fine')
    g['dscoda'] = two_lines('D.S.', 'al Coda')
    return g
