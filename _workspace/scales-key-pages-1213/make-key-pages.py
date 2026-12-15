#!/usr/bin/env python3
"""One web page per key for the Scales book, all 24 (12 major, 12 minor), HELD: robots noindex, nofollow; no sitemap entry; no link
from any open page. Her 13 Dec 19:14-19:15 "웹사이트 안에서 보이게" (option A); revised after her 22:18 (one line, play on the page);
minor pages with tabs after her 22:45-22:51 "응 효과 좋은 방법은 어떤거야? 단조페이지" (Director's note 22:53); one keyboard
per form (right-hand fingers above, left-hand below) and the four enharmonic twins F♯ / C♯ major, D♯ / A♯ minor (28 pages) after
her 23:54 (Director's note 23:56).
"The notes" shows the key signature box FIRST (left on wide screens, on top on phones), the notes to its right, after her
14 Dec 14:07 "조표를 왼쪽에 두는게 어때?" (Director's note 14:08).
Under the key signature box, "▶ Write it on the staff" shows the scale on a grand staff (her 14 Dec 14:10 "아예 이 조표 음계 음표로
보여주는 기능도 있으면 좋을 것 같은데", Director's note 14:41; her book rule: keyboard first, the staff on request): the key
signature, then one octave up, the right hand in the treble and the left hand in the bass in the octaves the fingering keyboard
plays; the notes spelt from the page's own note list; accidentals that the key signature does not give written in coral; the
melodic minor up and down (coming down it returns to the key signature); the sounding note lights on the staff with its key.

Every fingering is READ from the Scales book's own generator, never typed here:
  _workspace/book-v3/scbook.py        RH, LH, RHF, LHB (white-key majors), BLK (black-key majors)
  sc/book2.py  (scale-chord-src tgz)  MAJF (majors), minf (white-key harmonic minors), BMIN (black-key harmonic minors)
  sc/book3.py  (scale-chord-src tgz)  minf (white-key natural and melodic minors), BN (black-key natural and melodic minors)
The book page for "Print this key" is found by searching the printed book (printables/pdf/scales.pdf) for the key's own
heading on its SCALES / CONTINUED pages, and cut from it unchanged (qpdf); the page number shown is the one printed on it.

python3 make-key-pages.py <scbook.py> <book2.py> <book3.py> <clefs.json> <scales.pdf> <repo root> [slug ...]
  writes <root>/printables/scale-<slug>.html (default: all 28) and <root>/printables/pdf/keys/scale-<slug>.pdf when it does not
  exist yet (a twin the book does not print links to its twin's PDF).
  Needs Python 3.12 or newer (scbook.py has a backslash inside an f-string)."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'pdf-viewer-1215'))
from route import route as _route  # noqa: E402
import ast, json, re, subprocess, sys, os, html

scb, b2, b3, clefs_f, pdf, root = sys.argv[1:7]
# 15 Dec (Director's note 10:07, Experiment 1): PB_KEY_PAGES_OPEN=1 writes the OPEN pages: robots index, follow; a title and
# description per key for search; the GA4 events lose held: true by themselves (they read the robots line). Unset: HELD as before.
OPEN = os.environ.get('PB_KEY_PAGES_OPEN') == '1'
slugs = sys.argv[7:]

def grab(path, names, ns):
    src = open(path, encoding='utf-8').read(); t = ast.parse(src)
    for n in t.body:
        hit = False
        if isinstance(n, ast.Assign) and any(isinstance(g, ast.Name) and g.id in names for g in n.targets): hit = True
        if isinstance(n, ast.FunctionDef) and n.name in names: hit = True
        if isinstance(n, ast.For) and 'MAJF' in names and 'MAJF' in ast.get_source_segment(src, n): hit = True
        if hit: exec(ast.get_source_segment(src, n), ns)
    return ns

A = grab(scb, {'RH', 'LH', 'RHF', 'LHB', 'BLK'}, {})
B2 = grab(b2, {'MAJF', 'minf', 'BMIN', 'HMIN'}, dict(A))
B3 = grab(b3, {'minf', 'NAT', 'MEL', 'HMIN'}, dict(A))
MAJ = [0, 2, 4, 5, 7, 9, 11, 12]
FORMS = {'natural': B3['NAT'], 'harmonic': B2['HMIN'], 'melodic': B3['MEL']}

LET = 'CDEFGAB'; NAT_PC = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
ACC = {-2: '𝄫', -1: '♭', 0: '', 1: '♯', 2: '𝄪'}
def pc(name): return (NAT_PC[name[0]] + name[1:].count('♯') - name[1:].count('♭')) % 12
def spell(tonic, steps):
    li, t = LET.index(tonic[0]), pc(tonic); out = []
    for i, st in enumerate(steps):
        L = LET[(li + i) % 7]; d = ((t + st) - NAT_PC[L]) % 12; d = d - 12 if d > 6 else d
        out.append(L + ACC[d])
    return out
SIG = {'C': 0, 'G': 1, 'D': 2, 'A': 3, 'E': 4, 'B': 5, 'F♯': 6, 'C♯': 7, 'F': -1, 'B♭': -2, 'E♭': -3, 'A♭': -4, 'D♭': -5, 'G♭': -6, 'C♭': -7}
def rel_major(tonic): return spell(tonic, [0, 2, 3])[2]          # a minor third up, by letter (D -> F)
def rel_minor(tonic): return spell(tonic, MAJ)[5]             # the 6th note (C -> A)

CL = json.load(open(clefs_f))
def accidental(kind, x, y, s):
    if kind == '♯':
        return (f'<path d="M{x - .22 * s:.1f} {y - 1.25 * s:.1f}V{y + 1.35 * s:.1f}M{x + .22 * s:.1f} {y - 1.4 * s:.1f}V{y + 1.2 * s:.1f}" stroke="{N}" stroke-width="{.13 * s:.2f}"/>'
                f'<path d="M{x - .55 * s:.1f} {y - .25 * s:.1f}L{x + .55 * s:.1f} {y - .6 * s:.1f}M{x - .55 * s:.1f} {y + .55 * s:.1f}L{x + .55 * s:.1f} {y + .2 * s:.1f}" stroke="{N}" stroke-width="{.32 * s:.2f}"/>')
    return (f'<path d="M{x - .3 * s:.1f} {y - 1.9 * s:.1f}V{y + .5 * s:.1f}" stroke="{N}" stroke-width="{.13 * s:.2f}"/>'
            f'<path d="M{x - .3 * s:.1f} {y + .5 * s:.1f}C{x + .55 * s:.1f} {y + .05 * s:.1f} {x + .6 * s:.1f} {y - .75 * s:.1f} {x - .3 * s:.1f} {y - .2 * s:.1f}" fill="none" stroke="{N}" stroke-width="{.22 * s:.2f}"/>')
# staff steps from the bottom line (0 = bottom line, 1 = first space ...)
TS = {'♯': [8, 5, 9, 6, 3, 7, 4], '♭': [4, 7, 3, 6, 2, 5, 1]}
BS = {'♯': [6, 3, 7, 4, 1, 5, 2], '♭': [2, 5, 1, 4, 0, 3, -1]}
SHARPS, FLATS = 'FCGDAEB', 'BEADGCF'
def keysig(n, label):
    s = 11; x0, wid = 6, 200
    yt, yb = 18, 18 + 4 * s + 4.5 * s     # top line of each staff
    acc = '♯' if n > 0 else '♭'; k = abs(n)
    parts = [f'<svg class="ks" viewBox="0 0 {wid} {yb + 4 * s + 22}" role="img" aria-label="{html.escape(label)}">']
    for y0 in (yt, yb):
        for i in range(5): parts.append(f'<line x1="{x0}" y1="{y0 + i * s}" x2="{wid - 4}" y2="{y0 + i * s}" stroke="{LINE}" stroke-width="1"/>')
    parts.append(f'<line x1="{x0}" y1="{yt}" x2="{x0}" y2="{yb + 4 * s}" stroke="{N}" stroke-width="1.6"/>')
    parts.append(f'<path d="{CL["treble"]}" transform="translate({x0 + 8} {yt + 3 * s}) scale({.004 * s:.4f} -{.004 * s:.4f})" fill="{N}"/>')
    parts.append(f'<path d="{CL["bass"]}" transform="translate({x0 + 8} {yb + s}) scale({.004 * s:.4f} -{.004 * s:.4f})" fill="{N}"/>')
    for i in range(k):
        x = x0 + 52 + i * (1.15 if k < 5 else 1.4) * s          # 5-7 signs a little wider apart (14 Dec: 6-7 sharps crowded)
        parts.append(accidental(acc, x, yt + 4 * s - TS[acc][i] * s / 2, s))
        parts.append(accidental(acc, x, yb + 4 * s - BS[acc][i] * s / 2, s))
    parts.append('</svg>')
    return ''.join(parts)


# ---------------- the scale on a grand staff (her 14 Dec 14:10) ----------------
# Units as the drills' staves (a space is 10): a filled head 5.8 x 4.1 tilted -20 deg fits its space; the stem (1.9) starts at
# the head's centre, its outer edge on the head's edge (NV_SX 4.68), 34 long; up below the middle line, down from it (drills
# nvbHead / nvbNote, Build DK / DS). Accidentals drawn as drills' tnAcc; a double sharp as a small x.
def acc_svg(kind, x, cy, col):
    def bar(yc, x1, x2): return f'M{x1:.1f} {yc + 1.7:.1f} L{x2:.1f} {yc - 1.7:.1f} L{x2:.1f} {yc + 1.1:.1f} L{x1:.1f} {yc + 4.5:.1f} Z'
    if kind == '#':
        return (f'<g fill="{col}" stroke="{col}"><line x1="{x - 2.6:.1f}" x2="{x - 2.6:.1f}" y1="{cy - 12.5:.1f}" y2="{cy + 15:.1f}" stroke-width="1.4"/>'
                f'<line x1="{x + 2.6:.1f}" x2="{x + 2.6:.1f}" y1="{cy - 15:.1f}" y2="{cy + 12.5:.1f}" stroke-width="1.4"/>'
                f'<path d="{bar(cy - 6.2, x - 6.4, x + 6.4)}" stroke-width="0.3"/><path d="{bar(cy + 2.6, x - 6.4, x + 6.4)}" stroke-width="0.3"/></g>')
    if kind == 'b':
        return (f'<g fill="none" stroke="{col}" stroke-linecap="round"><line x1="{x - 3.2:.1f}" x2="{x - 3.2:.1f}" y1="{cy - 19:.1f}" y2="{cy + 5:.1f}" stroke-width="1.5"/>'
                f'<path d="M{x - 3.2:.1f} {cy - 0.6:.1f} Q{x + 0.8:.1f} {cy - 5.4:.1f} {x + 4.4:.1f} {cy - 3.4:.1f} Q{x + 7:.1f} {cy - 0.4:.1f} {x - 3.2:.1f} {cy + 5:.1f}" stroke-width="2.1"/></g>')
    if kind == 'n':
        return (f'<g fill="{col}" stroke="{col}"><line x1="{x - 3.2:.1f}" x2="{x - 3.2:.1f}" y1="{cy - 14:.1f}" y2="{cy + 4.5:.1f}" stroke-width="1.4"/>'
                f'<line x1="{x + 3.2:.1f}" x2="{x + 3.2:.1f}" y1="{cy - 4.5:.1f}" y2="{cy + 14:.1f}" stroke-width="1.4"/>'
                f'<path d="{bar(cy - 6.4, x - 3.2, x + 3.2)}" stroke-width="0.3"/><path d="{bar(cy + 2.4, x - 3.2, x + 3.2)}" stroke-width="0.3"/></g>')
    if kind == 'x':          # double sharp: an x with square ends, about a space wide
        d = 3.6
        return (f'<g fill="{col}" stroke="{col}" stroke-linecap="square"><path d="M{x - d:.1f} {cy - d:.1f}L{x + d:.1f} {cy + d:.1f}M{x + d:.1f} {cy - d:.1f}L{x - d:.1f} {cy + d:.1f}" stroke-width="1.5" fill="none"/>'
                + ''.join(f'<rect x="{x + sx * d - 1.9:.1f}" y="{cy + sy * d - 1.9:.1f}" width="3.8" height="3.8" stroke="none"/>' for sx in (-1, 1) for sy in (-1, 1)) + '</g>')
    raise ValueError(kind)
ACC_TOP = {'#': 15, 'b': 19, 'n': 14, 'x': 6}; ACC_BOT = {'#': 15, 'b': 5, 'n': 14, 'x': 6}
SIGN_OF = {1: '#', -1: 'b', 0: 'n', 2: 'x'}
def alter(nm): return nm[1:].count('♯') - nm[1:].count('♭') + 2 * nm.count('𝄪') - 2 * nm.count('𝄫')
def diat(nm, midi):
    """the note's staff degree (C4 = 28, as drills' d) from its spelling and its sounding key (60 = middle C)"""
    L = LET.index(nm[0]); o = (midi - alter(nm) - NAT_PC[nm[0]]) / 12 - 1
    assert o == int(o), (nm, midi); return int(o) * 7 + L
CLEF_BOT = {'treble': 30, 'bass': 18}          # the bottom line: E4, G2
def grand_staff(sig, cols, label, pre=()):
    """cols: [(i, name, rh_midi)] in order; the left hand the same names an octave lower. One bar (no bar line inside), so an
    accidental holds to the end; the key signature's notes return with a written (coral) sign. pre: notes already written
    before (the melodic minor's way up, when its way down is drawn on a line of its own): they set the signs, not drawn."""
    ks = {(SHARPS if sig > 0 else FLATS)[i]: (1 if sig > 0 else -1) for i in range(abs(sig))}
    S, SX, STEM = 10, 4.68, 34
    staffs = {'treble': [], 'bass': []}
    for clef, shift in (('treble', 0), ('bass', -12)):
        cur = {}
        for i, nm, m in pre:
            d = diat(nm, m + shift); a = alter(nm)
            if a != cur.get(d, ks.get(nm[0], 0)): cur[d] = a
        for i, nm, m in cols:
            d = diat(nm, m + shift); a = alter(nm); assert abs(a) <= 2 and a != -2, nm
            now = cur.get(d, ks.get(nm[0], 0)); sign = ''
            if a != now: sign = SIGN_OF[a]; cur[d] = a
            staffs[clef].append(dict(i=i, nm=nm, m=m + shift, step=d - CLEF_BOT[clef], sign=sign, h='r' if clef == 'treble' else 'l'))
    # x: clef, key signature, then the notes; a column with a sign gets room for it
    x0, k = 4, abs(sig); xs = x0 + 46 + k * 14 + (8 if k else 0)
    x = xs; xcol = []
    for j in range(len(cols)):
        has = any(staffs[c][j]['sign'] for c in staffs)
        x += (34 if has else 16) if j == 0 else (30 + (20 if has else 0))
        xcol.append(x)
    xe = x + 26; W = xe + 4
    def ext(clef):
        top, bot = -4.0, 44.0
        acc = '♯' if sig > 0 else '♭'; ksteps = (TS if clef == 'treble' else BS)[acc][:k] if k else []
        for st in ksteps: top = min(top, 40 - st * 5 - ACC_TOP['#' if sig > 0 else 'b']); bot = max(bot, 40 - st * 5 + ACC_BOT['#' if sig > 0 else 'b'])
        for n in staffs[clef]:
            y = 40 - n['step'] * 5; up = n['step'] < 4
            top = min(top, y - (STEM if up else 5)); bot = max(bot, y + (5 if up else STEM))
            if n['sign']: top = min(top, y - ACC_TOP[n['sign']]); bot = max(bot, y + ACC_BOT[n['sign']])
        return top, bot
    tt, tb = ext('treble'); bt, bb = ext('bass')
    yT = 8 - tt; gap = max(45, (tb - 40) + 14 - bt); yB = yT + 40 + gap; H = yB + bb + 8
    P = [f'<svg class="gs" viewBox="0 0 {W:.0f} {H:.0f}" style="max-width:{W * 1.15:.0f}px" role="img" aria-label="{html.escape(label)}">']
    for Y in (yT, yB):
        for r in range(5): P.append(f'<line x1="{x0}" y1="{Y + r * S}" x2="{xe:.1f}" y2="{Y + r * S}" stroke="{LINE}" stroke-width="1"/>')
    P.append(f'<line x1="{x0}" y1="{yT}" x2="{x0}" y2="{yB + 40}" stroke="{N}" stroke-width="1.6"/>')
    P.append(f'<line x1="{xe - 6:.1f}" y1="{yT}" x2="{xe - 6:.1f}" y2="{yB + 40}" stroke="{N}" stroke-width="1.3"/><line x1="{xe - 1.5:.1f}" y1="{yT}" x2="{xe - 1.5:.1f}" y2="{yB + 40}" stroke="{N}" stroke-width="4"/>')
    P.append(f'<path d="{CL["treble"]}" transform="translate({x0 + 8} {yT + 3 * S}) scale({.004 * S:.4f} -{.004 * S:.4f})" fill="{N}"/>')
    P.append(f'<path d="{CL["bass"]}" transform="translate({x0 + 8} {yB + S}) scale({.004 * S:.4f} -{.004 * S:.4f})" fill="{N}"/>')
    if k:
        acc = '♯' if sig > 0 else '♭'
        for j in range(k):
            xx = x0 + 52 + j * 14
            P.append(acc_svg('#' if sig > 0 else 'b', xx, yT + 40 - TS[acc][j] * 5, N)); P.append(acc_svg('#' if sig > 0 else 'b', xx, yB + 40 - BS[acc][j] * 5, N))
    for clef, Y in (('treble', yT), ('bass', yB)):
        for j, n in enumerate(staffs[clef]):
            xn = xcol[j]; y = Y + 40 - n['step'] * 5; up = n['step'] < 4
            g = [f'<g class="sn" data-i="{n["i"]}" data-h="{n["h"]}" data-clef="{clef}" data-step="{n["step"]}" data-acc="{n["sign"]}" data-m="{n["m"]}" data-nm="{n["nm"]}">']
            g.append(f'<ellipse class="halo" cx="{xn:.1f}" cy="{y:.1f}" rx="12" ry="9.5"/>')
            ls = list(range(-2, n['step'] - 1, -2)) if n['step'] <= -2 else list(range(10, n['step'] + 1, 2)) if n['step'] >= 10 else []
            for st in ls: g.append(f'<line x1="{xn - 10:.1f}" y1="{Y + 40 - st * 5}" x2="{xn + 10:.1f}" y2="{Y + 40 - st * 5}" stroke="{N}" stroke-width="1.3"/>')
            if n['sign']: g.append(acc_svg(n['sign'], xn - 21, y, C))
            g.append(f'<ellipse class="hd" cx="{xn:.1f}" cy="{y:.1f}" rx="5.8" ry="4.1" transform="rotate(-20 {xn:.1f} {y:.1f})" fill="{N}"/>')
            sx = xn + SX if up else xn - SX
            g.append(f'<line class="stm" x1="{sx:.2f}" y1="{y:.1f}" x2="{sx:.2f}" y2="{y - STEM if up else y + STEM:.1f}" stroke="{N}" stroke-width="1.9" stroke-linecap="round"/>')
            P.append(''.join(g) + '</g>')
    P.append('</svg>')
    return ''.join(P)

# ---------------- data for every key (read from the book's generator, never typed here) ----------------
B3.update(grab(b3, {'BN'}, dict(A)))
MAJORS = ['C', 'C♯', 'D♭', 'D', 'E♭', 'E', 'F', 'F♯', 'G♭', 'G', 'A♭', 'A', 'B♭', 'B']   # book2.py / book3.py ORDER12 + C♯, F♯
MINORS = ['C', 'C♯', 'D', 'D♯', 'E♭', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'A♯', 'B♭', 'B']   # book3.py MINNAME + D♯, A♯
# Enharmonic twins (her 13 Dec 23:54 "응 더해줘", Director's note 23:56): the book prints only the right-hand name of each pair;
# the left-hand name gets its own page, its notes SPELT in code from its own tonic, its fingers and book pages the twin's.
# C♭ major / A♭ minor: no page (the AMEB technical work lists ask neither as a scale; the book prints B major and G♯ minor).
TWIN = {('F♯', 'major'): 'G♭', ('C♯', 'major'): 'D♭', ('D♯', 'minor'): 'E♭', ('A♯', 'minor'): 'B♭'}
TWIN.update({(v, m): k for (k, m), v in list(TWIN.items())})
NEW = {('F♯', 'major'), ('C♯', 'major'), ('D♯', 'minor'), ('A♯', 'minor')}      # not in the book: data from the twin
BMIN_D = {k: (r, l) for k, r, l, g in B2['BMIN']}
BN_D = {k: (r, l, m) for k, r, l, m in B3['BN']}
WHITE_MIN = set('CDEFGAB')

def key_forms(tonic, mode):
    """[(form, steps, RH, LH, note)]: majors from MAJF (BLK for the black keys); white-key minors keep the major twin's fingers
    (minf) in all three forms; black-key minors: harmonic from BMIN (book2.py, Secret 7), natural and melodic from BN (book3.py,
    Secret 14): melodic RH going up is BN's 4th item, its LH the natural's ("the left hand keeps these fingers")."""
    if (tonic, mode) in NEW: tonic = TWIN[(tonic, mode)]          # same keys, same fingers
    if mode == 'major':
        rh, lh = B2['MAJF'][tonic]
        return [('major', MAJ, list(rh), list(lh), None)]
    if tonic in WHITE_MIN:
        rN, lN = B3['minf'](tonic); rH, lH = B2['minf'](tonic); rM, lM = rN, lN
    else:
        rN, lN, rM = BN_D[tonic]; rH, lH = BMIN_D[tonic]; lM = lN
    mel_note = 'Going up as drawn; coming down, play the natural minor' + ('' if (list(rM), list(lM)) == (list(rN), list(lN)) else ' with its own fingers (Natural)') + '.'
    return [('natural', FORMS['natural'], list(rN), list(lN), None), ('harmonic', FORMS['harmonic'], list(rH), list(lH), None),
            ('melodic', FORMS['melodic'], list(rM), list(lM), mel_note)]

def shown(nm, changed):
    """A note that changes from the natural minor carries its accidental as written: a raised note with no sign gets ♮."""
    return nm + '♮' if changed and len(nm) == 1 else nm

# ---------------- drawing ----------------
N, C, MUT, LINE = '#26296b', '#e4572e', '#6d6f9c', '#9a9cc0'
WHITE_PC = {0, 2, 4, 5, 7, 9, 11}
def keyboard1(tonic, steps, rh, lh, label, chg=()):
    """ONE keyboard per form (her 13 Dec 23:54: "스케일 파인더처럼 위아래 오른손 왼손 나눠도"): the right hand's finger numbers in a
    row above the keys, the left hand's in a row below, thumbs ringed, the note names on the keys; one octave, as the book draws
    it; the keys that change from the natural minor outlined in coral. A black key's number sits one step further from the keys
    than a white key's (14 Dec check: "2 3" side by side could read as one number), so no two numbers are close."""
    t = pc(tonic); absn = [t + s for s in steps]; names = spell(tonic, steps)
    lo = absn[0] if absn[0] % 12 in WHITE_PC else absn[0] - 1
    hi = absn[-1] if absn[-1] % 12 in WHITE_PC else absn[-1] + 1
    whites = [a for a in range(lo, hi + 1) if a % 12 in WHITE_PC]
    W, H, BW, BH, RY, LY, TIER = 40, 116, 24, 70, -8, 140, 23
    blacks = [(i, w + 1) for i, w in enumerate(whites[:-1]) if w % 12 in (0, 2, 5, 7, 9)]
    pos = {w: ('w', i * W + W / 2) for i, w in enumerate(whites)}
    pos.update({b: ('b', (i + 1) * W) for i, b in blacks})
    nw = len(whites)
    svg = [f'<svg class="kb" data-base="{absn[0]}" viewBox="-2 -54 {nw * W + 4} {H + 54 + 66}" role="img" aria-label="{html.escape(label)}">']
    for x, w in enumerate(whites): svg.append(f'<rect class="w" data-a="{w}" x="{x * W}" y="0" width="{W}" height="{H}" rx="3" fill="#fff" stroke="{N}" stroke-width="1.3"/>')
    for i, b in blacks: svg.append(f'<rect class="b" data-a="{b}" x="{(i + 1) * W - BW / 2}" y="0" width="{BW}" height="{BH}" rx="2" fill="{N}"/>')
    for k, (a_, nm) in enumerate(zip(absn, names)):
        kind, x = pos[a_]
        if k in chg:
            if kind == 'w': svg.append(f'<rect x="{x - W / 2 + 2.5}" y="2.5" width="{W - 5}" height="{H - 5}" rx="3" fill="none" stroke="{C}" stroke-width="3" style="pointer-events:none"/>')
            else: svg.append(f'<rect x="{x - BW / 2 - 2.5}" y="-2.5" width="{BW + 5}" height="{BH + 5}" rx="3" fill="none" stroke="{C}" stroke-width="3" style="pointer-events:none"/>')
        if kind == 'w':
            svg.append(f'<text class="nm" x="{x}" y="{H - 12}" text-anchor="middle" font-size="15" font-weight="800" fill="{C if k in chg else N}" style="pointer-events:none">{shown(nm, k in chg)}</text>')
        else:
            svg.append(f'<text class="nm" x="{x}" y="{BH - 10}" text-anchor="middle" font-size="12.5" font-weight="800" fill="#fff" style="pointer-events:none">{shown(nm, k in chg)}</text>')
        tier = TIER if kind == 'b' else 0          # a black key's number one step further out, so neighbours never read as one
        for h_, f, y in (('r', rh[k], RY - tier), ('l', lh[k], LY + tier)):
            ring = f'<circle cx="{x}" cy="{y - 6.5}" r="11" fill="none" stroke="{N}" stroke-width="1.6"/>' if f == 1 else ''
            svg.append(f'<g class="fn" data-h="{h_}" data-a="{a_}">{ring}<text x="{x}" y="{y}" text-anchor="middle" font-size="19" font-weight="800" fill="{N}">{f}</text></g>')
    svg.append('</svg>')
    return ''.join(svg)

def letters(names, steps, chg=()):
    """The notes on ONE line (her 13 Dec 22:18): eight equal cells; each T / S mark small above the gap after its note.
    Minor rows (Director 22:53): only the notes that change from the natural minor are marked (coral, with ♮ / ♯ as written)."""
    out = []
    for i, nm in enumerate(names):
        mk = ''
        if i < len(names) - 1:
            d = steps[i + 1] - steps[i]
            w = 'S' if d == 1 else 'T' if d == 2 else 'T+S'
            mk = f'<span class="st{" s" if d == 1 else " a" if d == 3 else ""}" title="{ {1: "semitone", 2: "tone", 3: "tone and a semitone"}[d] }">{w}</span>'
        out.append(f'<span class="n{" c" if i in chg else ""}">{shown(nm, i in chg)}{mk}</span>')
    return '<div class="row">' + ''.join(out) + '</div>'

PDF_TEXT = {}
def book_pages(heading):
    if not PDF_TEXT:
        n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
        for p in range(1, n + 1):
            PDF_TEXT[p] = subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), '-layout', pdf, '-'], capture_output=True, text=True).stdout
    hits = []
    for p, t in PDF_TEXT.items():
        if not re.search(r'\d+ · (SCALES|CONTINUED)', t): continue
        if re.search(r'(?m)^\s*' + re.escape(heading) + r'\s*$', t):
            fol = re.findall(r'(?m)^\s*(\d+)\s*$', t)          # the page number printed at the foot of that page
            if not fol: sys.exit(f'no printed page number on PDF page {p}')
            hits.append((p, int(fol[-1])))
    return hits

# ---------------- the page ----------------
def slug_of(tonic, mode): return (tonic.replace('♯', '-sharp').replace('♭', '-flat') + '-' + mode).lower()
ALL_SLUGS = [slug_of(k, 'major') for k in MAJORS] + [slug_of(k, 'minor') for k in MINORS]
BUILT = set(ALL_SLUGS)          # the relative key links to its page (all 24 exist from 13 Dec night)
def link_or_text(name, mode):
    sl = slug_of(name, mode)
    return f'<a href="scale-{sl}.html">{name} {mode}</a>' if sl in BUILT else f'{name} {mode}'

FORM_NAME = {'major': 'Major', 'natural': 'Natural', 'harmonic': 'Harmonic', 'melodic': 'Melodic'}
DEFAULT_FORM = 'harmonic'       # Director 22:53: Harmonic first (AMEB technical work asks it from Preliminary to Grade 8)

def page(tonic, mode):
    sl = slug_of(tonic, mode); title_key = f'{tonic} {"Major" if mode == "major" else "Minor"} Scale'
    forms = key_forms(tonic, mode)
    if mode == 'major':
        sig = SIG[tonic]; rel = rel_minor(tonic); rel_html = link_or_text(rel, 'minor'); rel_word = 'Relative minor'
        headings = [f'{tonic} major']
    else:
        rel = rel_major(tonic); sig = SIG[rel]; rel_html = link_or_text(rel, 'major'); rel_word = 'Relative major'
        headings = [f'{tonic} minor natural', f'{tonic} minor harmonic', f'{tonic} minor up as drawn · on the way down, 7 and 6 move to the dashed rings']
    bt = TWIN[(tonic, mode)] if (tonic, mode) in NEW else tonic          # the book prints the twin's name
    if bt != tonic: headings = [h_.replace(f'{tonic} ', f'{bt} ', 1) for h_ in headings]
    pages = []; folios = []
    for h_ in headings:
        hp = book_pages(h_)
        if not hp: sys.exit('book page not found for ' + h_)
        pages.append(hp[0][0]); folios.append(hp[0][1])
    os.makedirs(os.path.join(root, 'printables/pdf/keys'), exist_ok=True)
    kpdf = f'printables/pdf/keys/scale-{slug_of(bt, mode)}.pdf'
    if not os.path.exists(os.path.join(root, kpdf)): subprocess.run(['qpdf', pdf, '--pages', pdf, ','.join(map(str, pages)), '--', os.path.join(root, kpdf)], check=True)
    sigtxt = 'no sharps or flats' if sig == 0 else f'{abs(sig)} {"sharp" if sig > 0 else "flat"}{"s" if abs(sig) > 1 else ""}: ' + ' '.join((SHARPS if sig > 0 else FLATS)[i] + ('♯' if sig > 0 else '♭') for i in range(abs(sig)))
    mword = 'major' if mode == 'major' else 'minor'
    desc = (f'The {tonic} {mword} scale on the piano: its notes, key signature and fingering for the right hand and the left hand, '
            f'on a keyboard picture{"" if mode == "major" else ", in the natural, harmonic and melodic forms"}. Hear it, play along and print it.')
    if OPEN:
        if mode == 'major':
            desc = (f'The {tonic} major scale on the piano: the notes {" ".join(spell(tonic, MAJ))}, the key signature ({sigtxt}) '
                    f'and the fingering for each hand. Hear it, play along and print it.')
        else:
            desc = (f'The {tonic} minor scale on the piano in its natural, harmonic and melodic forms: the notes, the key signature '
                    f'({sigtxt}) and the fingering for each hand. Hear it, play along and print it.')
    lead = (f'The notes, key signature and fingering of {tonic} major.' if mode == 'major'
            else f'Natural, harmonic and melodic: the notes, key signature and fingering.')
    nat = FORMS['natural']
    def chg_of(name, steps): return set() if mode == 'major' else {i for i, (a, b) in enumerate(zip(steps, nat)) if a != b}
    # the notes: one line each; in a minor, the notes that change from the natural minor in coral
    notes_html = ''
    for name, steps, rh, lh, note in forms:
        names = spell(tonic, steps); chg = chg_of(name, steps)
        lab = '' if mode == 'major' else f'<h3>{FORM_NAME[name]}{" · going up" if name == "melodic" else ""}</h3>'
        notes_html += f'<div class="nf">{lab}{letters(names, steps, chg)}'
        if mode == 'major':
            notes_html += '<p class="down">Coming down: ' + ' '.join(names[::-1]) + '</p>'
        elif name == 'melodic':
            notes_html += '<p class="down">Coming down: the natural minor.</p>'
        notes_html += '</div>'
    # the scale on the staff (hidden until "Write it on the staff"): one panel per form, the shown one follows the tab
    t_rh = 60 + pc(tonic)
    staff_html = ''
    for name, steps, rh, lh, note in forms:
        names = spell(tonic, steps)
        up = [(i, names[i], t_rh + steps[i]) for i in range(8)]
        cap = f'{tonic} {mword}' + ('' if mode == 'major' else f', {name}')
        lab_hands = 'right hand in the treble, left hand an octave lower in the bass'
        if name == 'melodic':
            dn_names = spell(tonic, nat)[::-1][1:]; dn_steps = nat[::-1][1:]
            dn = [(8 + j, dn_names[j], t_rh + dn_steps[j]) for j in range(7)]
            one = grand_staff(sig, up + dn, f'{cap} on the grand staff, going up ' + ' '.join(names) + ' and coming down ' + ' '.join(dn_names) + f', {lab_hands}')
            two = (f'<div class="gl">Going up</div>' + grand_staff(sig, up, f'{cap} going up on the grand staff: ' + ' '.join(names) + f', {lab_hands}')
                   + f'<div class="gl">Coming down</div>' + grand_staff(sig, [(7, names[7], t_rh + steps[7])] + dn, f'{cap} coming down on the grand staff: ' + names[7] + ' ' + ' '.join(dn_names) + f', {lab_hands}', pre=up[:7]))
            body = f'<div class="g1">{one}</div><div class="g2">{two}</div>'
            cols = 15
        else:
            body = grand_staff(sig, up, f'{cap} on the grand staff: ' + ' '.join(names) + f', {lab_hands}')
            cols = 8
        hd = '' if mode == 'major' else f'<h3>{FORM_NAME[name]} minor{" · up and down" if name == "melodic" else ""}</h3>'
        staff_html += f'<div class="stf" data-form="{name}" data-cols="{cols}">{hd}{body}</div>'
    staff_note = ('Right hand on the treble staff, left hand an octave lower on the bass staff.'
                  + ('' if mode == 'major' else ' <b style="color:var(--coral)">Coral</b>: signs the key signature does not give.'))
    staff_html = (f'<div class="stfw" id="staff" hidden>{staff_html}<p class="small">{staff_note}</p></div>')
    # fingering: one panel per form; in a minor the panels become tabs (Harmonic first); without script they stack
    fing = ''
    for name, steps, rh, lh, note in forms:
        names = spell(tonic, steps); chg = chg_of(name, steps)
        cap = f'{tonic} {mword}' + ('' if mode == 'major' else f', {name}')
        down = (nat if name == 'melodic' else steps)[::-1]
        pid = '' if mode == 'major' else f' id="{name}" data-name="{FORM_NAME[name]}"'
        fing += (f'<div class="form"{pid} data-key="{sl}" data-form="{name}" data-t="{t_rh}" data-up="{",".join(map(str, steps))}" data-down="{",".join(map(str, down))}">'
                 + ('' if mode == 'major' else f'<h3 class="ph">{FORM_NAME[name]} minor</h3>')
                 + '<div class="hear"><button type="button" class="play" data-what="up">▶ Up and down</button>'
                   '<button type="button" class="play" data-what="both">▶ Hands together</button></div>')
        lab = (cap + ': right hand fingers ' + ' '.join(map(str, rh)) + ' above the keys, left hand fingers ' + ' '.join(map(str, lh))
               + ' below, on ' + ' '.join(names))
        fing += ('<figure class="one"><div class="hr">Right hand</div>' + keyboard1(tonic, steps, rh, lh, lab, chg)
                 + '<div class="hr hl">Left hand</div></figure>')
        if note: fing += f'<p class="small">{note}</p>'
        fing += '</div>'
    if mode == 'minor':
        same = len({(tuple(f[2]), tuple(f[3])) for f in forms}) == 1
        diff = [] if same else [FORM_NAME[f[0]].lower() for f in forms if (tuple(f[2]), tuple(f[3])) != (tuple(forms[0][2]), tuple(forms[0][3]))]
        same_html = ('<p class="small same">The fingers are the same in all three forms.</p>' if same
                     else '<p class="small same">The fingers change from form to form: each tab shows its own.</p>')
        fing = f'<div class="tabbox" data-default="{DEFAULT_FORM}">{same_html}{fing}</div>'
    key_q = tonic.replace('♯', '%23').replace('♭', 'b')
    sf = f'../drills.html?tool=scale-finder&amp;site=1&amp;key={key_q}' + ('&amp;mode=minor' if mode == 'minor' else '') + f'&amp;from=key-{sl}'
    n_pp = len(pages)
    if n_pp == 1: pp_txt = f'Page {folios[0]} of the Scales book.'
    else: pp_txt = 'Pages ' + ', '.join(map(str, folios[:-1])) + f' and {folios[-1]} of the Scales book, one for each form.'
    if bt != tonic: pp_txt = f'The Scales book prints these keys as {bt} {mword}: ' + pp_txt[0].lower() + pp_txt[1:]
    twin = TWIN.get((tonic, mode))
    twin_html = ''
    if twin:
        acc = 'sharps' if '♯' in tonic else 'flats'
        twin_html = (f'<p class="twin">Same keys as <a href="scale-{slug_of(twin, mode)}.html">{twin} {mword}</a>: '
                     f'the same notes on the piano, written with {acc}.</p>')
    book_n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
    canon = f'https://thepianobutler.com/printables/scale-{sl}.html'
    tt = f'{title_key}: Piano Notes and Fingering | Piano Butler'
    if OPEN:
        said = '' if len(tonic) == 1 else f' ({tonic[0]} {"Sharp" if "♯" in tonic else "Flat"})'
        tt = f'{title_key}{said} on Piano: Notes and Fingering | Piano Butler'
    ld = json.dumps({"@context": "https://schema.org", "@type": "LearningResource", "name": title_key, "description": desc,
                     "learningResourceType": "Reference", "isAccessibleForFree": True, "inLanguage": "en", "url": canon,
                     "publisher": {"@type": "Organization", "name": "Piano Butler", "url": "https://thepianobutler.com"}}, ensure_ascii=False)
    legend = ('<b style="color:var(--coral)">S</b> semitone · T tone' if mode == 'major'
              else '<b>S</b> semitone · T tone · T+S tone and a semitone · <b style="color:var(--coral)">coral</b>: the notes that change')
    return sl, kpdf, pages, folios, f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="color-scheme" content="light only">
<meta name="robots" content="{"index, follow" if OPEN else "noindex, nofollow"}">
<title>{html.escape(tt)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="article"><meta property="og:url" content="{canon}"><meta property="og:title" content="{html.escape(title_key)}: notes and fingering"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:site_name" content="Piano Butler">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-D232EW4QWF"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-D232EW4QWF');</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Playfair+Display:wght@700;800;900&display=swap" rel="stylesheet">
<script type="application/ld+json">{ld}</script>
<style>{CSS}</style>
</head>
<body class="{mode}"><div class="wrap">
<div class="crumb"><a href="../index.html">Piano Butler</a> › <a href="../printables.html">Books &amp; Sheets</a> › <a href="scales.html">Scales</a> › {tonic} {mword}</div>
<h1>{title_key}</h1>
<p class="lead">{lead}</p>
{twin_html}<section aria-labelledby="h-notes" class="top"><h2 id="h-notes">The notes</h2>
<div class="facts"><div class="kside"><div class="ksbox">{keysig(sig, f"Key signature of {tonic} {mword}: {sigtxt}")}</div>
<dl class="dl"><dt>Key signature</dt><dd>{sigtxt}</dd><dt>Tonic</dt><dd>{tonic}</dd><dt>{rel_word}</dt><dd>{rel_html}</dd></dl>
<div class="stbw"><button type="button" class="stb" aria-controls="staff" aria-expanded="false" hidden>▶ Write it on the staff</button></div></div>
<div class="nside">{notes_html}
<p class="small">{legend}</p></div>
</div>
{staff_html}</section>
<section aria-labelledby="h-fing"><h2 id="h-fing">Fingering</h2>
<p class="small" style="margin:0 0 10px">1 = thumb. Press ▶ to hear it; the keys light as they play.</p>
{fing}
<p class="sf"><a href="{sf}" data-ev="scale_finder_open">Open the Scale finder on {tonic} {mword} →</a></p>
</section>
<section aria-labelledby="h-print"><h2 id="h-print">Print it</h2>
<div class="btns"><a class="btn2" href="{kpdf[11:]}" data-pb-item="scale-{sl}" data-ev="scale_print" target="_blank" rel="noopener">Print this key ↓ <small>{n_pp} A4 page{"s" if n_pp > 1 else ""}</small></a>
<a class="btn2" href="pdf/scales.pdf" data-pb-item="scales" data-ev="scale_pdf" target="_blank" rel="noopener">The whole Scales book ↓ <small>{book_n} pages</small></a></div>
<p class="small">{pp_txt}</p>
</section>
<div class="note">© 2026 Piano Butler. Made for everyone learning the piano, by a practising piano teacher. Free for personal practice and teaching; please share a link to the page rather than the files. Piano Butler is independent and is not affiliated with AMEB, ABRSM or Trinity College London.</div>
</div>
<script>{PLAY_JS}</script>
<script src="/lib/pb-measure.js?v=1208" defer></script></body></html>
'''

CSS = """
:root{--paper:#fffefa;--navy:#26296b;--navy-soft:#4a4d86;--muted:#6d6f9c;--line:#cfcfe2;--coral:#e4572e}
*{box-sizing:border-box} body{margin:0;background:#fff;color:var(--navy);font-family:Inter,-apple-system,'Segoe UI',sans-serif;line-height:1.55}
a{color:inherit} a:focus-visible,button:focus-visible{outline:2px solid var(--coral);outline-offset:3px;border-radius:6px}
.wrap{max-width:980px;margin:0 auto;padding:24px 20px 64px}
.crumb{font-size:13px;color:var(--muted)} .crumb a{text-decoration:none} .crumb a:hover{color:var(--navy)}
h1,h2{font-family:'Playfair Display',Georgia,serif;margin:0} h1{font-size:clamp(34px,6vw,52px);font-weight:900;line-height:1.05;margin:14px 0 10px}
h2{font-size:26px;font-weight:900;margin:0 0 12px} h3{font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin:0 0 6px}
.lead{font-size:18px;color:var(--navy-soft);margin:0 0 20px}
section{margin-top:28px;border-top:1.5px solid var(--navy);padding-top:16px}
.facts{display:grid;grid-template-columns:minmax(0,410px) minmax(0,1fr);gap:20px 36px;align-items:start}
.kside{display:grid;grid-template-columns:190px minmax(0,1fr);gap:16px;align-items:center} .kside .ksbox{margin:0}
.dl{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;margin:0} .dl dt{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);padding-top:4px} .dl dd{margin:0;font-weight:700}
.form{margin:0 0 8px} .nf{margin:0 0 10px} .nf h3{margin:0}
.row{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));max-width:440px;padding-top:21px}
.row .n{position:relative;text-align:center;font-family:'Playfair Display',Georgia,serif;font-weight:800;font-size:24px;line-height:1.15;white-space:nowrap}
.row .st{position:absolute;top:-20px;right:0;transform:translateX(50%);font-family:Inter,sans-serif;font-size:10.5px;font-weight:800;color:var(--muted);border:1.2px solid var(--line);border-radius:99px;padding:0 5px;line-height:15px;background:#fff;z-index:1}
.row .st.s{color:var(--coral);border-color:var(--coral)} .row .st.a{color:var(--navy);padding:0 3px}
.down{margin:6px 0 0;color:var(--navy-soft);font-size:15px;white-space:nowrap}
.ksbox{background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:8px 10px;margin:0 0 12px;max-width:262px} .ks{display:block;width:100%;max-width:240px;height:auto}
.hear{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 10px}
.play{font:inherit;font-weight:800;font-size:14px;color:var(--navy);background:#fff;border:1.6px solid var(--navy);border-radius:999px;padding:8px 15px;cursor:pointer;min-height:40px}
.play:hover{background:#f1f0f7} .play.on{background:var(--navy);color:#fff}
.hands{display:grid;grid-template-columns:1fr 1fr;gap:18px} figure{margin:0;background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:10px 10px 6px} figcaption{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:700;margin-bottom:6px}
.kb{display:block;width:100%;height:auto;font-family:Inter,sans-serif} .kb rect.w.lit{fill:#f8c7b6} .kb rect.b.lit{fill:var(--coral)}
figure.one{max-width:560px;padding:10px 12px 8px} .hr{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:700} .hl{margin-top:-2px}
.kb g.fn.on text{fill:var(--coral)} .kb g.fn.on circle{stroke:var(--coral)}
.twin{margin:-10px 0 18px;font-size:15px;color:var(--navy-soft)} .twin a{font-weight:700;text-underline-offset:3px}
.bothwrap{margin-top:10px;overflow-x:auto} .bl{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:700;margin:0 0 4px}
.both{border-collapse:collapse;font-size:15px} .both th{text-align:left;font-weight:600;color:var(--muted);font-size:12px;padding:3px 10px 3px 0;white-space:nowrap} .both td{text-align:center;min-width:30px;padding:3px 2px;font-weight:800;border-bottom:1px solid #eeedf5} .both tr:first-child td{font-family:'Playfair Display',Georgia,serif}
.small{font-size:13px;color:var(--muted);margin:8px 0 0}
.sf{margin:4px 0 0;font-size:14px} .sf a{color:var(--navy-soft);text-decoration:underline;text-underline-offset:3px}
.btn2{display:inline-flex;align-items:center;gap:6px;text-decoration:none;font-weight:800;font-size:15px;border-radius:999px;padding:11px 18px;border:1.6px solid var(--navy)} .btn2:hover{background:#f1f0f7} .btn2 small{font-weight:600;color:var(--muted);font-size:13px}
.btns{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.note{margin-top:44px;padding-top:16px;border-top:1px solid var(--line);font-size:13px;color:var(--muted)}
@media(max-width:900px){.facts{grid-template-columns:minmax(0,1fr)}}
@media(max-width:760px){.facts{grid-template-columns:minmax(0,1fr)} figure.one{padding:8px 6px 6px;border-radius:10px} .hr{font-size:10px}}
@media(max-width:420px){.wrap{padding-bottom:32px} .kside{grid-template-columns:128px minmax(0,1fr)} .dl{grid-template-columns:minmax(0,1fr);gap:0} .dl dd{margin:0 0 5px} .lead{font-size:16px;margin:0 0 4px} .twin{margin:2px 0 6px;font-size:14px} h1{margin:10px 0 6px} section{margin-top:22px;padding-top:12px} h2{font-size:23px;margin:0 0 8px} .btn2{font-size:14px;padding:9px 14px} .note{margin-top:30px;font-size:12px} .wrap{padding-left:16px;padding-right:16px} .row .n{font-size:20px} .row .st{font-size:9.5px;padding:0 4px;line-height:14px;top:-19px} .row .st.a{padding:0 2px}}
.row .n.c{color:var(--coral)} .both td.c{color:var(--coral)} .minor .row .st.s{color:var(--navy);border-color:var(--navy)}
.tabs{display:flex;border:1.6px solid var(--navy);border-radius:999px;padding:3px;width:max-content;max-width:100%;margin:0 0 8px}
.tab{font:inherit;font-weight:800;font-size:14px;color:var(--navy);background:none;border:0;border-radius:999px;padding:7px 15px;min-height:40px;cursor:pointer}
.tab[aria-selected=true]{background:var(--navy);color:#fff} .tab:hover{text-decoration:underline;text-underline-offset:3px}
.same{margin:0 0 10px} .ph{margin:14px 0 8px}
.tabbed .ph{display:none}
@media screen{.tabbed .form.off{display:none}}
@media print{.tabs,.hear,.sf{display:none} .tabbed .ph{display:block}}
@media(max-width:760px){.kside{display:grid;grid-template-columns:150px minmax(0,1fr);gap:14px;align-items:center} .ksbox{margin:0}}
.stbw{grid-column:1/-1;margin-top:-4px} .stb{font:inherit;font-weight:800;font-size:14px;color:var(--navy);background:#fff;border:1.6px solid var(--navy);border-radius:999px;padding:8px 15px;cursor:pointer;min-height:40px}
.stb:hover{background:#f1f0f7} .stb[aria-expanded=true]{background:var(--navy);color:#fff}
.stfw{margin-top:16px;background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:12px 14px 10px}
.stfw .stf h3{margin:0 0 4px} .gl{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:700;margin:4px 0 0}
.gs{display:block;width:100%;height:auto}
.gs .halo{fill:var(--coral);opacity:0} .gs .sn.lit .halo{opacity:.2} .gs .sn.lit .hd{fill:var(--coral)} .gs .sn.lit .stm{stroke:var(--coral)}
.stf .g2{display:none} @media(max-width:640px){.stf .g1{display:none} .stf .g2{display:block}}
@media screen{.stfw .stf.off{display:none}}
@media(max-width:420px){.stfw{padding:8px 6px 8px;border-radius:10px} .stb{font-size:13.5px;padding:7px 13px}}
"""

# The page's own player (no drills change): the site's piano samples (audio/piano, the same files the Scale finder uses),
# fetched only when a button is first pressed; one note every 0.5 s; the key being played lit on the page's keyboards.
# Tabs (minor pages): built here, so without script the three forms stack (search engines and print see all of it).
PLAY_JS = r"""(function(){
var FILES=[];[2,3,4,5,6].forEach(function(o){[['C',0],['Ds',3],['Fs',6],['A',9]].forEach(function(x){FILES.push({n:x[0]+o,m:(o+1)*12+x[1]});});});
var STEP=0.5,LEN=0.46,ctx=null,out=null,bufs={},nodes=[],run=null;
function near(m){var b=FILES[0];FILES.forEach(function(f){if(Math.abs(f.m-m)<Math.abs(b.m-m))b=f;});return b;}
function onset(b){var d=b.getChannelData(0),sr=b.sampleRate,w=Math.round(sr*.02),h=Math.round(sr*.002),lim=Math.min(d.length,Math.round(sr*1.2)),env=[],i,j,e,mx=0;
for(i=0;i+w<=lim;i+=h){e=0;for(j=i;j<i+w;j+=2)e+=d[j]*d[j];e=Math.sqrt(e/(w/2));env.push(e);if(e>mx)mx=e;}
if(!mx)return 0;for(i=0;i<env.length;i++)if(env[i]>=mx*.05)break;return i<=0?0:(i*h+w/2)/sr;}
function load(ms){var need={};ms.forEach(function(m){var f=near(m);need[f.n]=f;});
return Promise.all(Object.keys(need).map(function(n){if(bufs[n])return bufs[n];
return bufs[n]=fetch('../audio/piano/'+n+'.mp3').then(function(r){return r.ok?r.arrayBuffer():Promise.reject();})
.then(function(ab){return new Promise(function(res,rej){ctx.decodeAudioData(ab,res,rej);});})
.then(function(b){return {b:b,on:onset(b),m:need[n].m};}).catch(function(){return null;});}));}
function note(m,t){var g=ctx.createGain();g.connect(out);g.gain.setValueAtTime(.55,t);g.gain.setValueAtTime(.55,t+LEN);g.gain.exponentialRampToValueAtTime(.0008,t+LEN+.25);
var f=near(m),p=bufs[f.n],s=null;
return Promise.resolve(p).then(function(x){if(!run)return;if(x){s=ctx.createBufferSource();s.buffer=x.b;s.playbackRate.value=Math.pow(2,(m-x.m)/12);s.connect(g);s.start(t,x.on);s.stop(t+LEN+.3);nodes.push(s);}
else{s=ctx.createOscillator();s.type='triangle';s.frequency.value=440*Math.pow(2,(m-69)/12);s.connect(g);s.start(t);s.stop(t+LEN+.3);nodes.push(s);}});}
function unlight(){Array.prototype.forEach.call(document.querySelectorAll('.kb .lit,.kb .on,.gs .lit'),function(r){r.classList.remove('lit');r.classList.remove('on');});}
function stop(){if(!run)return;var b=run.btn;nodes.forEach(function(n){try{n.stop();}catch(e){}});nodes=[];cancelAnimationFrame(run.raf);run=null;unlight();
b.classList.remove('on');b.textContent=b.getAttribute('data-label');}
function play(btn){var form=btn.closest('.form'),both=btn.getAttribute('data-what')==='both',t0=+form.getAttribute('data-t');
var up=form.getAttribute('data-up').split(',').map(Number),down=form.getAttribute('data-down').split(',').map(Number),seq=up.concat(down.slice(1));
var kb=form.querySelector('.kb'),hs=[['r',0]];if(both)hs.push(['l',-12]);
var ms=[];seq.forEach(function(o){hs.forEach(function(k){ms.push(t0+k[1]+o);});});
if(!ctx){var AC=window.AudioContext||window.webkitAudioContext;if(!AC)return;ctx=new AC();
try{out=ctx.createDynamicsCompressor();out.threshold.value=-9;out.knee.value=6;out.ratio.value=20;out.attack.value=.002;out.release.value=.2;var g=ctx.createGain();g.gain.value=.86;out.connect(g);g.connect(ctx.destination);}catch(e){out=ctx.destination;}}
if(ctx.state==='suspended')ctx.resume();
run={btn:btn,raf:0};var me=run;btn.classList.add('on');btn.textContent='■ Stop';
load(ms).then(function(){if(run!==me)return;var start=ctx.currentTime+.12;
seq.forEach(function(o,i){hs.forEach(function(k){note(t0+k[1]+o,start+i*STEP);});});
var last=-1;(function tick(){if(run!==me)return;var i=Math.floor((ctx.currentTime-start)/STEP);
if(i!==last){unlight();last=i;if(i>=seq.length){stop();return;}
if(i>=0){var a=+kb.getAttribute('data-base')+seq[i],r=kb.querySelector('rect[data-a="'+a+'"]');if(r)r.classList.add('lit');
hs.forEach(function(k){var g=kb.querySelector('g.fn[data-h="'+k[0]+'"][data-a="'+a+'"]');if(g)g.classList.add('on');});
var sp=document.querySelector('.stf[data-form="'+form.getAttribute('data-form')+'"]');if(sp){var c=+sp.getAttribute('data-cols')===15||i<8?i:14-i;
hs.forEach(function(k){Array.prototype.forEach.call(sp.querySelectorAll('g.sn[data-i="'+c+'"][data-h="'+k[0]+'"]'),function(g){g.classList.add('lit');});});}}}
me.raf=requestAnimationFrame(tick);})();});}
Array.prototype.forEach.call(document.querySelectorAll('.play'),function(b){b.setAttribute('data-label',b.textContent);
b.addEventListener('click',function(){var same=run&&run.btn===b;stop();if(!same){play(b);ev('scale_play',{form:b.closest('.form').getAttribute('data-form'),hands:b.getAttribute('data-what')==='both'?'together':'right'});}});});
var KEY=(document.querySelector('.form[data-key]')||{getAttribute:function(){return '';}}).getAttribute('data-key'),HELD=/noindex/.test((document.querySelector('meta[name=robots]')||{}).content||'');
function ev(n,p){p=p||{};p.key=KEY;if(HELD)p.held=true;try{if(typeof window.gtag==='function')window.gtag('event',n,p);}catch(e){}}
Array.prototype.forEach.call(document.querySelectorAll('a[data-ev]'),function(a){a.addEventListener('click',function(){ev(a.getAttribute('data-ev'));});});
var stb=document.querySelector('.stb'),stw=document.getElementById('staff');
if(stb&&stw){stb.hidden=false;stb.setAttribute('data-label',stb.textContent);stb.addEventListener('click',function(){var open=stw.hidden;stw.hidden=!open;stb.setAttribute('aria-expanded',open?'true':'false');
stb.textContent=open?'Hide the staff':stb.getAttribute('data-label');if(open){var on=document.querySelector('.stf:not(.off)');ev('scale_staff',{form:on?on.getAttribute('data-form'):''});try{stw.scrollIntoView({block:'nearest',behavior:'smooth'});}catch(e){}}});}
var box=document.querySelector('.tabbox');
if(box){var ps=[].slice.call(box.querySelectorAll('.form[id]')),bs=[],tl=document.createElement('div');tl.className='tabs';tl.setAttribute('role','tablist');tl.setAttribute('aria-label','Form of the minor scale');
ps.forEach(function(p){var b=document.createElement('button');b.type='button';b.className='tab';b.id='tab-'+p.id;b.setAttribute('role','tab');b.setAttribute('aria-controls',p.id);b.textContent=p.getAttribute('data-name');
p.setAttribute('role','tabpanel');p.setAttribute('aria-labelledby',b.id);b.addEventListener('click',function(){sel(p.id,true);});tl.appendChild(b);bs.push(b);});
box.insertBefore(tl,box.firstChild);box.classList.add('tabbed');
function sel(id,user,focus){var i=-1;ps.forEach(function(p,j){if(p.id===id)i=j;});if(i<0)return;stop();
ps.forEach(function(p,j){p.classList.toggle('off',j!==i);var sp=document.querySelector('.stf[data-form="'+p.getAttribute('data-form')+'"]');if(sp)sp.classList.toggle('off',j!==i);bs[j].setAttribute('aria-selected',j===i?'true':'false');bs[j].tabIndex=j===i?0:-1;});
if(focus)bs[i].focus();if(user){try{history.replaceState(null,'','#'+id);}catch(e){}ev('scale_tab',{form:id});}}
tl.addEventListener('keydown',function(e){var i=bs.indexOf(document.activeElement),n=bs.length,k=e.key,j=k==='ArrowRight'?(i+1)%n:k==='ArrowLeft'?(i+n-1)%n:k==='Home'?0:k==='End'?n-1:-1;if(i<0||j<0)return;e.preventDefault();sel(ps[j].id,true,true);});
function fromHash(){var h=(location.hash||'').slice(1),ok=null;ps.forEach(function(p){if(p.id===h)ok=h;});return ok;}
sel(fromHash()||box.getAttribute('data-default'),false);
window.addEventListener('hashchange',function(){var h=fromHash();if(h)sel(h,false);});}
})();"""

for s in (slugs or ALL_SLUGS):
    mode = s.rsplit('-', 1)[1]
    tonic = s.rsplit('-', 1)[0].replace('-sharp', '♯').replace('-flat', '♭')
    tonic = tonic[0].upper() + tonic[1:]
    sl, kpdf, pages, folios, h = page(tonic, mode)
    assert sl == s, (sl, s)
    out = os.path.join(root, f'printables/scale-{sl}.html')
    h = _route(h, os.path.basename(out)[:-5])  # look inside, then download (15 Dec)
    open(out, 'w', encoding='utf-8').write(h)
    print(out, 'PDF pages', pages, 'printed page numbers', folios, kpdf)
