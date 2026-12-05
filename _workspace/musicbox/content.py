# python3 content.py : music checks on the song data of every book (Stage 3 of the 4 Dec audit).
#  chord   a left-hand note that is not in the chord named above it (Minuet in G excepted: Bach's bass line)
#  span    two right-hand notes in a row whose distance does not fit their finger numbers (a stretch, or fingers crossing the wrong way)
#  nofing  a song page with no finger number at all on a line
import json, re, sys
CH = {'C': 'CEG', 'F': 'FAC', 'G': 'GBD', 'G7': 'GBDF', 'Dm': 'DFA', 'Am': 'ACE', 'Em': 'EGB', 'E': 'EG#B', 'D': 'DF#A', 'A': 'AC#E', 'D7': 'DF#AC', 'B7': 'BD#F#A', 'Bm': 'BDF#', 'A7': 'AC#EG', 'E7': 'EG#BD', 'C7': 'CEGBb'}
pn = lambda t: re.findall(r'[A-G][#b]?', t.replace('♯', '#'))
def step(tok):   # diatonic step number of a note token like C, F#', B,
    m = re.match(r"~?([A-G])[#b]?([',]*)", tok)
    if not m: return None
    return 'CDEFGAB'.index(m.group(1)) + 7 * (m.group(2).count("'") - m.group(2).count(','))
BOOKS = (('Book 1', 'me', 15), ('Book 2 re-paced', 'mf', 13), ('Book 3 rebuilt', 'mg', 10), ('Book 4', 'mh', 9), ('Book 5', 'mi', 6))
tot = {'chord': 0, 'span': 0, 'nofing': 0}
for name, p, n in BOOKS:
    for i in range(1, n + 1):
        d = json.load(open(f'{p}{i}.json')); g = d['gig']; T = f'{name} Song {i} {d["title"]}'
        rf = g.get('rfing') or {}
        seq = []   # (step, finger, where)
        for li, ln in enumerate(g['song_grid']):
            anyf = False
            for bi, b in enumerate(ln):
                # chord check
                ch = (b.get('ch') or '').split(); lp = (b.get('lp') or '').split()
                if p == 'me':   # Book 1: the box letter is the chord's root; two-key chords must contain it
                    ch = []
                if ch and lp and d['title'] != 'Minuet in G':
                    chs = ch + ['-'] * (len(lp) - len(ch)); cur = None
                    for k in range(len(lp)):
                        if chs[k] != '-': cur = chs[k]
                        if cur in CH:
                            for x in pn(lp[k]):
                                if x not in pn(CH[cur]): tot['chord'] += 1; print(f'chord: {T} line {li+1} bar {bi+1} box {k+1}: {x} under {cur}')
                # fingers
                R = b['r'].split(); F = (b.get('f') or '').split()
                for k, t in enumerate(R):
                    parts = t.split('.'); fp = F[k].split('.') if k < len(F) else []
                    for q, x in enumerate(parts):
                        if x.startswith('<'): seq.append(None); continue   # a tune note played by the left hand
                        s = step(x)
                        if s is None: continue
                        f = fp[q] if q < len(fp) and fp[q].isdigit() else None
                        if f is None and rf and not b.get('f'): f = rf.get(re.match(r'~?([A-G])', x).group(1))
                        if f: anyf = True
                        held = (q == len(parts) - 1) and k + 1 < len(R) and R[k + 1].split('.')[0] in ('-', 'r')
                        seq.append((s, int(f) if f else None, f'line {li+1} bar {bi+1}', held))
            if not anyf and not rf and any(step(x) is not None for b in ln for t in b['r'].split() for x in t.split('.')): tot['nofing'] += 1; print(f'nofing: {T} line {li+1} has no finger numbers')
        prev = None
        for cur in seq:
            if cur is None or cur[1] is None: prev = cur if cur is None else prev if False else None if cur is None else prev; 
            if cur is None: prev = None; continue
            if cur[1] is None: prev = None; continue   # no number: the hand keeps going as it lies; cannot judge
            if prev and not prev[3]:
                ds, df = cur[0] - prev[0], cur[1] - prev[1]
                if ds != 0 and df != 0 and (ds > 0) != (df > 0) and 1 not in (cur[1], prev[1]): tot['span'] += 1; print(f'span: {T} {cur[2]}: step {ds:+d} with fingers {prev[1]}->{cur[1]} (fingers cross)')
                elif df != 0 and abs(ds) > abs(df) + 2: tot['span'] += 1; print(f'span: {T} {cur[2]}: {abs(ds) + 1}th between fingers {prev[1]} and {cur[1]} (stretch)')
            prev = cur
print(tot)
