#!/usr/bin/env python3
"""The Handbook: what is said twice goes, a line for a laugh comes, 25 Dec 2026 night (Library window 2; her 22:30 "간결, 꼭 필요한 것
남기기, 효율적 중복 없이 재밌게", her yes 22:31).

    python3 hbtrim_1225.py <hb.pdf> <wb.pdf> <out dir>          (input: the books of bigger2_1225.py)

Six pages lose a box that says the page's own Remember box (or the page before) again: pp. 14, 22, 32, 81, 116, 123. The 20
chapters without a voice whose Workbook line fits here get the King's or the Queen's line from their own Workbook page, where the others have theirs.
moves.json tells rl_moves.py how each page moved, for Read & listen's lights."""
import sys, os, json, re
import pymupdf as fitz
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import reset as R, pbtext as T
NAVY, SLATE = T.rgb(0x26296b), T.rgb(0x5b5e93)
QUOTE = {24: 9, 32: 18, 42: 34, 44: 37, 53: 48, 56: 51, 60: 58, 62: 61, 65: 63, 67: 64, 70: 67, 89: 86, 94: 93, 104: 99, 111: 106, 113: 109, 115: 114, 122: 123, 133: 138, 136: 141}      # Handbook page: its Workbook page
ZONES = {14: [(458, 702, None), (702, 780, -226)], 22: [(386, 473, None), (473, 585, -70), (585, 790, -58)], 32: [(538, 642, None), (642, 790, -84)], 81: [(602, 690, None), (690, 790, -76)], 116: [(594, 667, None), (667, 790, -58)],
         123: [(82, 168, None), (168, 790, -108)]}
OLD = {14: 'The part openers; A good week (pp. 12, 13 and 17 say it)', 22: 'THE RULE, the Remember box again', 32: 'THE RULE, the Remember box again', 81: 'TRAP, step 3 of the How to again', 116: 'THE RULE, the Remember box again', 123: 'THE RULE, p. 122\'s Remember box again'}
LOG, MOVES = [], {}


def spans(p): return [s for b in p.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['text'].strip()]


def quote(p, wp):
    """(speaker, line, place, size, how far the rest must go down, from where)"""
    q = [s for s in spans(wp) if s['origin'][1] < 100 and '“' in s['text'] and s['origin'][0] > 250]; assert len(q) == 1, q; q = q[0]; who = {0x26296b: 'THE KING', 0xe4572e: 'THE QUEEN'}[q['color']]
    S = spans(p); rem = min(s['origin'][1] for s in S if s['text'].replace(' ', '') == 'REMEMBER'); intro = [s for s in S if 80 < s['origin'][1] < rem - 8 and s['size'] < 20]; y = max(s['origin'][1] for s in intro); k = intro[0]['size'] / 12.375
    assert not any('Caveat' in s['font'] for s in intro), 'a voice is there already'
    top = min(d['rect'].y0 for d in p.get_drawings() if d['rect'].width > 450 and 25 < d['rect'].height < 120 and rem - 25 < d['rect'].y0 < rem)
    foot = max(s['origin'][1] for s in S if s['origin'][1] < 792 and not s['text'].strip().isdigit()); d = max(0.0, y + 34.3 * k - top); at = y + min(22.5 * k, (top + d - y) * 0.655)
    return who, q['text'].strip(), at, k, d, top - 3


def squeeze(O, z, floor=788.0, keep=9.0):
    """One zone moved down by d would run into the page number: the page's own empty places below give the room back."""
    (y0, y1, d), = z; hold, rows = [], []
    for o in O:
        while hold and o['low'] < hold[-1][0]: hold.pop()
        a, b = o['box'][1], o['box'][3]
        if o['kind'] == 'clip':
            if b - a < 600: hold.append((o['d'], a, b))
            continue
        if hold: a, b = max(a, hold[0][1]), min(b, hold[0][2])
        if o['kind'] == 'text': a -= 9.0; b += 3.0
        if y0 <= a and b < 795 and b >= a: rows.append((a, b))
    rows.sort(); G = []; end = rows[0][1]
    for a, b in rows[1:]:
        if a - end > keep + 3: G.append((end, a, a - end - keep))
        end = max(end, b)
    over = end + d - floor
    if over <= 0: return z
    have = sum(g[2] for g in G); k = min(1.0, over / have); out, at, v = [], y0, d
    for a, b, g in G: out.append((at, (a + b) / 2, v)); at = (a + b) / 2; v -= g * k
    out.append((at, y1, v)); print('p.', '%d gaps give %.1f of %.1f' % (len(G), have * k, over)); return out


def page(p, n, wp):
    if [x for x in p.get_xobjects() if x[2] == 0]: p = R.flatten(p)
    z = list(ZONES.get(n, [])); say = None
    if wp is not None:
        who, line, at, k, d, y0 = quote(p, wp); say = (who, line, at, k); first = z[0][0] if z else 790
        z = [(y0, first, d)] + [(a, b, None if v is None else v + d) for a, b, v in z]
    src, O = R.objects(p)
    if say and n not in ZONES: z = squeeze(O, z, {42: 795.0, 115: 772.0}.get(n, 788.0))
    hold = []; W = {}
    for o in O:
        while hold and o['low'] < hold[-1][0]: hold.pop()
        big = o['box'][3] - o['box'][1] > 600
        if o['kind'] == 'clip' and big:
            if o['box'][3] < 838: W[id(o)] = 'open'             # the body's own frame ended where the body did: things moved down would be cut off
            continue
        if big or o['box'][1] > 792: continue
        W[id(o)] = hold[0][1] if hold else (o['box'][1] + o['box'][3]) / 2 if o['box'][3] - o['box'][1] < 200 else o['box'][1] + 1
        if o['kind'] == 'clip': hold.append((o['d'], W[id(o)]))
    def f(o):
        c = W.get(id(o))
        if c is None: return None
        if c == 'open': return 'cut'
        for a, b, v in z:
            if a <= c < b: return 'cut' if v is None else (1.0, 0, 0, 0, v) if abs(v) > 0.01 else None
        return None
    R.place(p, src, O, f); p = p.parent.reload_page(p)
    if say:
        who, line, at, k = say; x = T.write(p, 43.5, at, who, 'B', 7.875 * k, SLATE, ls=0.8 * k)[1]; x = T.write(p, x + 7.2 * k, at, line, 'C', 14.25 * k, NAVY, ls=0.0001)[1]; assert x < 552, (n, x)
        LOG.append({'book': 'hb', 'page': n, 'old': 'no voice on the page', 'new': f'{who} {line} (its Workbook page)', 'boxes': [[36, 60, 560, 812]]})
    if n == 123:                                              # the one thing only the box said: a changed A is A¹
        r = [x for x in spans(p) if x['text'].strip().startswith('Giving every phrase')]; assert len(r) == 1, r; r = r[0]; p.add_redact_annot(fitz.Rect(r['bbox'][0] - 0.3, r['origin'][1] - 9, r['bbox'][2] + 0.3, r['origin'][1] + 3)); p.apply_redactions(images=0, graphics=0, text=0)
        T.write(p, r['origin'][0], r['origin'][1], 'Giving a changed A a new letter: a little changed, it is A¹.', 'R', r['size'], T.rgb(r['color']))
    if n in ZONES: LOG.append({'book': 'hb', 'page': n, 'old': OLD[n], 'new': 'out', 'boxes': [[36, 66, 560, 812]]})
    MOVES[n] = {'h': p.rect.height, 'zones': z, 'quote': say and [say[2] - 12 * say[3], say[2] + 5 * say[3]]}


if __name__ == '__main__':
    out = sys.argv[3]; os.makedirs(out, exist_ok=True); h, w = fitz.open(sys.argv[1]), fitz.open(sys.argv[2])
    for n in sorted(set(QUOTE) | set(ZONES)): page(h[n - 1], n, w[QUOTE[n] - 1] if n in QUOTE else None)
    h.save(out + '/hb.pdf', garbage=3, deflate=True); w.save(out + '/wb.pdf', garbage=3, deflate=True)
    json.dump(LOG, open(out + '/fix-1225h.json', 'w'), ensure_ascii=False, indent=1); json.dump(MOVES, open(out + '/moves.json', 'w'), indent=1); print(len(LOG), 'changes on', len(MOVES), 'pages')
