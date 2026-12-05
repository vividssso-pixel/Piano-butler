# From the notes a score prints (ly2ev.py json) to Music Box bar tokens, one string per bar.
#   bars(ev, staff, L, P=0, bs=.5, conv='rh', start=0, end=None)
#   L bar length and P pick-up length in quarters, bs box length in quarters; conv 'rh' (C4 = "C") or 'lh' (C3 = "C").
# Box tokens: X, X.Y (two in a box), -.Y (held, then Y), X:Y:Z (triplet; '-' in the next box when it spans two), '-', 'r',
# chords X+Y, '~X' for a note tied over a barline. Anything it cannot write is reported in .warn.
import json
from collections import defaultdict
warn = []
def name(e, conv):
    o = e['oct'] - (4 if conv == 'rh' else 3); a = {1: '#', -1: 'b', 0: '', 2: '##', -2: 'bb'}[int(e['alt'])]
    return e['letter'] + a + ("'" * o if o > 0 else ',' * (-o))
def bars(ev, staff, L, P=0, bs=.5, conv='rh', start=0, end=None):
    E = sorted([e for e in ev if e['staff'] == staff], key=lambda e: (e['t'], e['oct'] * 7 + 'CDEFGAB'.index(e['letter'])))
    cont = set()   # notes that continue a tie
    for e in E:
        if e['tie']:
            nx = next((f for f in E if f['t'] == round(e['t'] + e['len'], 4) and f['letter'] == e['letter'] and f['alt'] == e['alt'] and f['oct'] == e['oct']), None)
            if nx: cont.add(id(nx))
    on = defaultdict(list)
    for e in E: on[e['t']].append(e)
    endt = max(e['t'] + e['len'] for e in E); nb = int((endt - P) // L + (1 if (endt - P) % L > 1e-6 else 0))
    out = []; eps = 1e-3
    def sus(t):   # is something sounding at time t that started before it?
        return any(e['t'] < t - eps and e['t'] + e['len'] > t + eps for e in E)
    def tok(t, bar0):
        es = on.get(round(t, 4)) or []
        if not es: return None
        c = all(id(e) in cont for e in es)
        if c and not bar0: return '^' + '+'.join(name(e, conv) for e in es)   # held on by a tie inside the bar: decided after the bar is read
        s = '+'.join(name(e, conv) for e in es)
        return ('~' + s) if c else s
    for b in range(-1 if P else 0, nb):
        b0 = P + b * L if b >= 0 else 0; bl = L if b >= 0 else P
        n = int(round(bl / bs)); T = []; k = 0
        while k < n:
            t = b0 + k * bs; inside = sorted(x for x in on if t - eps <= x < t + bs - eps)
            trip = [x for x in on if t - eps <= x < t + 2 * bs - eps]
            g3 = [t + j * 2 * bs / 3 for j in range(3)]   # 5 Dec: a triplet that starts with a rest, or of chords: every onset on the triplet grid, one off the half-box grid
            if trip and k + 1 < n and all(any(abs(x - y) < .01 for y in g3) for x in trip) and any(abs(x - g3[1]) < .01 or abs(x - g3[2]) < .01 for x in trip) \
               and all(abs(on[x][0]['len'] - 2 * bs / 3) < .01 for x in trip):
                parts = []
                for y in g3:
                    x = next((x for x in trip if abs(x - y) < .01), None)
                    parts.append(tok(x, False).lstrip('~') if x is not None else ('-' if sus(y + eps) else 'r'))
                T += [':'.join(parts), '-']; k += 2; continue
            if len(trip) == 3 and all(abs(on[x][0]['len'] - 2 * bs / 3) < .01 for x in trip) and k + 1 < n:
                T += [':'.join(tok(x, False).lstrip('~') for x in sorted(trip)), '-']; k += 2; continue
            if len(inside) == 3 and all(abs(on[x][0]['len'] - bs / 3) < .01 for x in inside):
                T.append(':'.join(tok(x, False) for x in inside)); k += 1; continue
            first = tok(t, k == 0 and b >= 0) if any(abs(x - t) < eps for x in inside) else None
            half = [x for x in inside if abs(x - (t + bs / 2)) < eps]
            other = [x for x in inside if abs(x - t) >= eps and abs(x - (t + bs / 2)) >= eps]
            if other: warn.append(f'bar {b + 1} box {k + 1}: notes off the half-box grid {other}')
            if half:
                h = tok(half[0], False)
                if first and not first.startswith('^'): T.append(first.lstrip('~') + '.' + h)
                elif first: T.append('-.' + h)
                else: T.append('-.' + h if sus(t + eps) or sus(t + bs / 2) else 'r.' + h)
            elif first: T.append(first)
            else: T.append('-' if sus(t + eps) else 'r')
            k += 1
        VAL = {.25: {1, 2, 3, 4, 6, 8, 12, 16}, .5: {1, 2, 3, 4, 6, 8, 12}, 1: {1, 2, 3, 4}}.get(bs, {1, 2, 3, 4})
        for k2, x in enumerate(T):   # 5 Dec: a tie inside the bar is merged into one longer note when that length can be written; otherwise it stays a tie
            if not x.startswith('^'): continue
            j = k2 - 1
            while j > 0 and T[j] == '-': j -= 1
            e2 = k2 + 1
            while e2 < len(T) and T[e2] == '-': e2 += 1
            T[k2] = '-' if (e2 - j) in VAL and not ('.' in T[j] or ':' in T[j]) else '~' + x[1:]
        out.append(' '.join(T))
    return out[start:end]
