#!/usr/bin/env python3
"""Move the read-along page marks that no longer sit on their words or pictures because the page image was redrawn after
the marks were made (12 Dec 2026, nightly run). Edits only mk[].r (and adds O3's list marks), in both data copies.
python3 fixmarks.py <books/read/index.html> <books/read/index-preview.html> [--write]"""
import json, sys
H = 1416
def r4(v): return round(v, 4)
EDITS = []   # (chapter, clip, line, mark, rect, new rect, why)
def mv(k, ci, li, mi, ri, dx, dy, why): EDITS.append((k, ci, li, mi, ri, ('shift', dx, dy), why))
def put(k, ci, li, mi, ri, r, why): EDITS.append((k, ci, li, mi, ri, ('set', r), why))
# p038 (Rhythm opener): the 6th list mark (Triplets) sat 5 rows low, on empty paper
put('O2', 0, 3, 5, 0, [0.1006, 0.4563, 0.0657, 0.0178], 'p38 Triplets row (list rows 0.0214 apart; OCR top 0.465)')
# p085 / p086 (Chords and triads, 6debc1a refreshed both): text moved by up to a line
for (ci, li, mi, ri, dx, dy) in [(0, 3, 3, 0, 0.006, 0.016), (0, 3, 4, 0, 0.000, 0.019)]:
    mv('H1', ci, li, mi, ri, dx, dy, 'p85 steps 1 and 2: the boxes sat in the gaps above the lines (OCR)')
put('H1', 0, 5, 0, 0, [0.074, 0.8885, 0.452, 0.0175], 'p85 "On the staff, each layer sits on the next line up" (OCR)')
put('H1', 0, 5, 0, 1, [0.534, 0.8885, 0.21, 0.0175], 'p85 "(or the next space up):" (OCR)')
# p089 (Chords in a key): the table moved down a row
mv('H3', 0, 3, 1, 0, 0.0, 0.029, 'p89 "tonic" (was on the NAME header)')
mv('H3', 0, 3, 2, 0, 0.0, 0.029, 'p89 vii° row (was on the vi row)')
# p094 (Sus chords): REMEMBER label and line
mv('H7', 0, 1, 0, 2, 0.0, -0.010, 'p94 REMEMBER label'); mv('H7', 0, 1, 0, 3, 0.0, -0.008, 'p94 REMEMBER line (sat half a line low)')
# p046 (Polyrhythm): the text block moved up 0.022
for (mi, ri) in [(1, 0), (2, 0), (2, 1), (3, 0), (4, 0)]: mv('T12', 4, 0, mi, ri, 0.002, -0.022, 'p46 text moved up (OCR)')
T12_LINE = [0.097, 0.157, 0.367, 0.0208]   # p46 "Polyrhythm: two rhythms at once." (OCR 0.097-0.460)
LIST3 = [('bar lines', 0.376, 0.173), ('time signatures', 0.397, 0.242), ('compound time', 0.419, 0.242), ('irregular time', 0.440, 0.223),
         ('groups and beams', 0.461, 0.267), ('upbeats', 0.482, 0.175), ('repeats', 0.504, 0.171), ('the road signs', 0.525, 0.425)]
def o3_marks(l):
    """p047 (Bars and time opener, e132773 moved its list): one mark per list row, timed by the caption phrases."""
    t = l['text']; sp = l['sp']; out = []
    def at(c):
        for j, (t0, a, b) in enumerate(sp):
            if a <= c < b:
                t1 = sp[j + 1][0] if j + 1 < len(sp) else l['t1']
                return round(t0 + (c - a) / (b - a) * (t1 - t0), 2)
    for w, top, x1 in LIST3:
        c = t.index(w); out.append({'k': 'hi', 't': at(c), 'e': 39.04, 'p': 47, 'r': [[0.0995, r4(top - 0.0086), r4(x1 - 0.0995 + 0.004), 0.0178]]})
    return out
def apply(CH):
    by = {c['k']: c for c in CH}; log = []
    for (k, ci, li, mi, ri, op, why) in EDITS:
        m = by[k]['clips'][ci]['l'][li]['mk'][mi]; old = list(m['r'][ri])
        if op[0] == 'shift': new = [r4(old[0] + op[1]), r4(old[1] + op[2]), old[2], old[3]]
        else: new = op[1]
        m['r'][ri] = new; log.append((k, ci, li, mi, ri, old, new, why))
    m = by['T12']['clips'][4]['l'][0]['mk'][0]; log.append(('T12', 4, 0, 0, '*', m['r'], [T12_LINE], 'p46 one box over the whole title line')); m['r'] = [T12_LINE]
    n46 = 0
    for c in CH:
        for k in c.get('clips') or []:
            for l in k['l']:
                for m in l.get('mk') or []:
                    if m['k'] == 'blk' and m.get('p') == 46 and not m.get('pop'):
                        m['r'] = [[r[0], r4(r[1] - 0.025), r[2], r[3]] for r in m['r']]; n46 += 1
    log.append(('T12', '*', '*', n46, 'blk', None, None, 'p46 figure marks up 0.025 (template match of the older page, score 0.97-0.99)'))
    m = by['E2']['clips'][5]['l'][3]['mk'][9]; assert m.get('pop') == 'E2-acc'
    old = list(m['r'][0]); m['r'][0] = [old[0], old[1], old[2], r4(0.9995 - old[1])]; log.append(('E2', 5, 3, 9, 0, old, m['r'][0], 'pop E2-acc: the glow ran 2% past the picture foot'))
    l = by['O3']['clips'][0]['l'][3]; assert l['text'].startswith('Eight chapters') and len(l['mk']) == 2
    log.append(('O3', 0, 3, '*', '*', [m['r'] for m in l['mk']], None, 'p47 two marks on empty paper -> eight list marks'))
    l['mk'] = o3_marks(l)
    return log
if __name__ == '__main__':
    write = '--write' in sys.argv
    for path in sys.argv[1:3]:
        s = open(path, encoding='utf-8').read(); i = s.index('const CH = ') + 11
        CH, n = json.JSONDecoder().raw_decode(s[i:]); assert json.dumps(CH, ensure_ascii=False) == s[i:i + n], 'no round trip'
        log = apply(CH)
        if write: open(path, 'w', encoding='utf-8').write(s[:i] + json.dumps(CH, ensure_ascii=False) + s[i + n:])
        print(path, len(log), 'edits', '(written)' if write else '(dry run)')
    for x in log: print(*x)
