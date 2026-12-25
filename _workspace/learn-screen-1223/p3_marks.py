#!/usr/bin/env python3
"""Read & listen, Pitch 3 (The staff and the clefs): the lights and one page turn put right, in both copies of
the reader's data (books/read/index.html and index-preview.html). Run from the repo root:

    python3 _workspace/learn-screen-1223/p3_marks.py [--root=.]      then: python3 _workspace/book-v3/check_read.py

Safe to run again: it works on the chapter's data, line by line, and writes a line only when it differs.
Every box is a part of the Handbook page, x y w h as fractions of the page. Text boxes are the words' own boxes
from the PDF (pdftotext -bbox learn/print/hb-p3.pdf); picture boxes are measured on the page picture
(pdftoppm -r 290.4, ink boxes). Times are the recording's own (the phrase times already in the data; inside a
phrase, the pauses in the sound: c01 12.6-16.4 and 02-five-lines 2.06-6.72 and 9.77-16.49).

'Their Majesties, the clefs' (page 25)
 1. Queen, 7.44-9.4 s: a note light (letter G) sat on blank paper beside the treble magnifier. Out.
 2. Queen, 3.93-9.4 s ("My clef curls round line two, my G ..."): the highlight on the REMEMBER line was the King's
    half; now the Queen's: "The treble clef curls round G;". Her second printed label lights whole
    ("curls round line 2: G"; the box ended before "2: G").
 3. King, 12.35-16.42 s ("My clef's two dots hug line four ..."): the highlight sat on the two TREBLE labels; now on
    the two bass labels ("Bass clef = F clef", "its dots hug line 4: F"), and on his half of REMEMBER. "the F clef"
    (18.04 s) lit "clef = F"; now the label's last two words, "F clef". His F note had two lights one after the
    other (17.43-18.23 and 18.18-19.94) and dipped between them; now one light, 17.43-19.94.
 4. Butler, 21.49 and 23.79 s ("the treble clef curls round G; the bass clef's two dots hug F."): the two halves of
    REMEMBER were cut one word out (the first ended before "G;", the second began with it). Now word for word, and
    each half lights its clef's two printed labels as well, as the Queen's and the King's lines do.

'Five lines and the grand staff'
 5. 2.06 and 4.1 s ("line one is the lowest line, space one the lowest space", page 25): the label "line 1" lights,
    then "space 1" (said from 4.2 s); the highlight under the picture covers the whole sentence (it had only the
    words "lowest line, space").
 6. 6.72-30.64 s, four lines about the grand staff: the reader stayed on page 25 ("Five lines, four spaces") while
    the words and the picture are on page 26 ("The grand staff"). The four lines now turn to page 26.
 7. On page 26, the Butler's line: the three phrases light their own words in the paragraph; a frame goes round the
    treble staff ("the treble staff on top", 9.77 s), then round the bass staff ("and the bass staff below",
    13.25 s in the sound), each with its own Middle C; then both Middle Cs light ("Middle C sits between them",
    16.49 s) and stay lit while the Queen and the King talk about it (to 30.64 s).
 8. The trap, 34.35 s ("Check the clef on every line."): a frame round each of the two clefs. Its first half
    ("never read bass notes as if they were treble", 31.5 s) lights the page's whole phrase, "Reading bass-clef
    notes as if they were treble:" (the data began at "notes").
"""
import copy, io, json, os, sys

root = next((a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--root=')), '.')

# page 25, the REMEMBER line, word for word (PDF words: "The" 0.0965 ... "G;" ends 0.4201; "the" 0.4276 ... "F." ends 0.7658)
TREBLE_WORDS = [0.0965, 0.2749, 0.3236, 0.0204]
BASS_WORDS = [0.4276, 0.2749, 0.3382, 0.0204]
# the four printed labels beside the magnifying glasses are text in the PDF too (words' boxes: "Treble clef = G clef" 0.7173-0.9180,
# "curls round line 2: G" 0.7173-0.9010, "Bass clef = F clef" 0.7173-0.8979, "its dots hug line 4: F" 0.7173-0.9057)
TREBLE_LABELS = [[0.7167, 0.3938, 0.2004, 0.0194], [0.7167, 0.4132, 0.1845, 0.0165]]     # the first as the data had it; the second whole (the data's box ended before "2: G")
BASS_LABELS = [[0.7167, 0.5899, 0.1812, 0.0194], [0.7167, 0.6094, 0.1890, 0.0165]]
F_CLEF_WORDS = [0.8394, 0.5898, 0.0588, 0.0194]    # "F clef", the label's last two words (0.8400-0.8979); the data's box lay on "clef = F"
# page 25, the five-lines picture: the labels' ink is 0.1633 0.8913 0.0425 0.0100 ("line 1") and 0.6975 0.8840 0.0612 0.0106 ("space 1");
# a label's box has the margins the data gives the clef labels (0.0036 above the ink, 0.004 below)
LOWEST_WORDS = [0.3485, 0.9143, 0.4277, 0.0175]    # "line 1 is the lowest line, space 1 the lowest space." (the data had only "lowest line, space")
LINE_1 = [0.1629, 0.8877, 0.0433, 0.0176]
SPACE_1 = [0.6971, 0.8804, 0.0620, 0.0182]
# page 26, the trap line: "Reading bass-clef notes as if they were treble:" 0.1146-0.6118, "check the clef on every line." 0.6186-0.9171
TRAP_READ = [0.1146, 0.6849, 0.4972, 0.0208]
TRAP_CHECK = [0.6186, 0.6849, 0.2985, 0.0208]
# page 26, the paragraph under "The grand staff" (three lines of text, each 0.0215 tall)
P26_BRACE = [[0.0731, 0.1429, 0.3156, 0.0215]]                                           # "Two staves joined by a brace:"
P26_STAVES = [[0.3956, 0.1429, 0.5256, 0.0215], [0.0731, 0.1695, 0.4758, 0.0215]]        # "the treble staff on top ... usually for the left."
P26_MIDC = [[0.5558, 0.1695, 0.3424, 0.0215], [0.0731, 0.1950, 0.3453, 0.0215]]          # "Middle C sits between them on / its own short line, in either staff."
# page 26, the grand staff picture: staff lines at y 0.2939-0.3472 (treble) and 0.4270-0.4803 (bass), x 0.2838-0.7479;
# the treble clef's ink is x 0.2962-0.3446, y 0.2762-0.3690; the bass clef with its dots x 0.2967-0.3488, y 0.4270-0.4800;
# the two Middle C heads (without their short lines) x 0.3771-0.4071, y 0.3534-0.3678 and x 0.5638-0.5938, y 0.4067-0.4208
TREBLE_STAFF = [0.2815, 0.2720, 0.4690, 0.1000]    # clef top to its own Middle C
BASS_STAFF = [0.2815, 0.4020, 0.4690, 0.0830]      # its own Middle C to the lowest line
MID_CS = [[0.3771, 0.3534, 0.0300, 0.0144], [0.5638, 0.4067, 0.0300, 0.0141]]
CLEFS = [[0.2932, 0.2732, 0.0544, 0.0988], [0.2937, 0.4240, 0.0581, 0.0590]]
GRAND = {"p": 26, "r": "h:The grand staff"}


def mark(k, t, e, p, r, n=None):
    m = {"k": k, "t": t, "e": e, "p": p, "r": copy.deepcopy(r)}
    if n: m["n"] = n
    return m


def with_marks(ln, new):
    """The line with its marks set: same keys in the same order, 'mk' before 'sp' when the line had none."""
    if 'mk' in ln: ln['mk'] = new; return ln
    out = {}
    for k, v in ln.items():
        if k == 'sp': out['mk'] = new
        out[k] = v
    if 'mk' not in out: out['mk'] = new
    return out


def his(ln, t): return [m for m in ln.get('mk', []) if m['k'] == 'hi' and abs(m['t'] - t) < 0.005]


def fix(ch):
    clips = {c['t']: c for c in ch['clips']}
    maj, five = clips['Their Majesties, the clefs'], clips['Five lines and the grand staff']
    L = maj['l']
    assert [l['who'] for l in L] == ['Q', 'piano', 'K', 'piano', 'B', 'P'], [l['who'] for l in L]
    # 1, 2: the Queen
    L[0]['mk'] = [m for m in L[0]['mk'] if not (m['k'] == 'nt' and abs(m['t'] - 7.44) < 0.005)]
    (q,) = his(L[0], 3.93); q['r'] = [TREBLE_WORDS] + TREBLE_LABELS
    # 3: the King
    (kg,) = his(L[2], 12.35); kg['r'] = [BASS_WORDS] + BASS_LABELS
    (kf,) = his(L[2], 18.04); kf['r'] = [F_CLEF_WORDS]
    fs = [m for m in L[2]['mk'] if m['k'] == 'nt']      # his F: one light from "my F" to the end of the line (two marks overlapped, and the light dipped at 18.2 s)
    if len(fs) == 2:
        assert fs[0]['r'] == fs[1]['r'] and fs[0]['e'] > fs[1]['t'], fs
        fs[0]['e'] = fs[1]['e']; L[2]['mk'] = [m for m in L[2]['mk'] if m is not fs[1]]
    assert len([m for m in L[2]['mk'] if m['k'] == 'nt']) == 1
    # 4: the Butler
    (b1,) = his(L[4], 21.49); (b2,) = his(L[4], 23.79); b1['r'] = [TREBLE_WORDS] + TREBLE_LABELS; b2['r'] = [BASS_WORDS] + BASS_LABELS

    F = five['l']
    assert [l['who'] for l in F] == ['B', 'B', 'Q', 'K', 'Q', 'B'] and abs(F[1]['t0'] - 6.72) < 0.005 and abs(F[5]['t0'] - 30.64) < 0.005, [(l['who'], l['t0']) for l in F]
    # 5: line 1, space 1
    keep = [m for m in F[0]['mk'] if m['k'] == 'hi' and m['r'][0][1] > 0.91]      # the two under the picture (its own labels come next)
    assert len(keep) == 2 and abs(keep[1]['t'] - 2.06) < 0.005, keep
    keep[1]['r'] = [LOWEST_WORDS]
    F[0] = with_marks(F[0], keep + [mark('hi', 2.06, 4.1, 25, [LINE_1]), mark('hi', 4.1, 7.12, 25, [SPACE_1])])
    # 6, 7: the grand staff, on its own page
    for i in (1, 2, 3, 4): F[i]['cue'] = dict(GRAND)
    F[1] = with_marks(F[1], [
        mark('hi', 6.72, 9.77, 26, P26_BRACE), mark('hi', 9.77, 16.49, 26, P26_STAVES), mark('hi', 16.49, 23.16, 26, P26_MIDC),
        mark('blk', 9.77, 13.2, 26, [TREBLE_STAFF]), mark('blk', 13.2, 16.49, 26, [BASS_STAFF]),
        mark('nt', 16.49, 23.16, 26, MID_CS)])
    for i in (2, 3, 4): F[i] = with_marks(F[i], [mark('nt', F[i]['t0'], F[i]['t1'], 26, MID_CS)])
    # 8: the trap
    keep = [m for m in F[5]['mk'] if m['k'] == 'hi']
    assert len(keep) == 2 and abs(keep[0]['t'] - 31.5) < 0.005 and abs(keep[1]['t'] - 34.35) < 0.005, keep
    keep[0]['r'] = [TRAP_READ]; keep[1]['r'] = [TRAP_CHECK]
    F[5] = with_marks(F[5], keep + [mark('blk', 34.35, keep[1]['e'], 26, CLEFS)])


def dump(o): return json.dumps(o, ensure_ascii=False)


for p in ('books/read/index.html', 'books/read/index-preview.html'):
    path = root + '/' + p
    if not os.path.exists(path): print('not here:', p); continue
    s = io.open(path, encoding='utf8', newline='').read()
    j = s.index('[', s.index('const CH'))
    CH, _ = json.JSONDecoder().raw_decode(s[j:])
    ch = next(c for c in CH if c.get('k') == 'P3')
    assert ch['pages'] == [25, 26], ch['pages']
    before = copy.deepcopy(ch); fix(ch)
    n = 0
    for cb, ca in zip(before['clips'], ch['clips']):
        for lb, la in zip(cb['l'], ca['l']):
            old, new = dump(lb), dump(la)
            if old == new: continue
            assert s.count(old) == 1, (p, cb['t'], lb['t0'], s.count(old))
            s = s.replace(old, new); n += 1
    if not n: print('already done:', p); continue
    CH2, _ = json.JSONDecoder().raw_decode(s[j:])      # the file still reads, and only this chapter changed
    assert [c for c in CH2 if c.get('k') != 'P3'] == [c for c in CH if c.get('k') != 'P3'] and next(c for c in CH2 if c.get('k') == 'P3') == ch
    io.open(path, 'w', encoding='utf8', newline='').write(s); print(n, 'lines of Pitch 3 written in', p)
