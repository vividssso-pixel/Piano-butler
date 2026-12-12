#!/usr/bin/env python3
"""Read-along fix, S1-S6 (her 12 Dec 13:30-13:32: "some lines highlight in time and some not"; nightly run 12 Dec).

Run from the repo root:  python3 _workspace/readalong-1212/fix_sp.py [--write]
Input: _workspace/readalong-1212/align.json (align.py: every spoken line of S1-S6 force-aligned to its recording,
PocketSphinx 5 en-us; 191 of 191 clear pauses inside lines end on an aligned word start).
Changes only the caption phrase highlight ('sp') of spoken lines in chapters S1-S6, in books/read/index.html and
books/read/index-preview.html (the Learn preview's copy), nothing else:
  1. lines with no 'sp' (the caption showed no highlight at all) get one: split after . ! ? : followed by a space,
     the first phrase from the line's start, each later phrase 0.08 s before its first word (the house offset: the
     median of the 120 existing later phrases against the alignment is -0.08 s);
  2. a line whose existing phrases sit more than 0.3 s from their first word gets the same timing (S1 Build F major).
Without --write it only reports. The data block must round-trip byte for byte before anything is written."""
import json, re, sys
KEYS = {'S1', 'S2', 'S3', 'S4', 'S5', 'S6'}
OFF = 0.08
A = {(x['ch'], x['clip'], x['line']): x for x in json.load(open('_workspace/readalong-1212/align.json', encoding='utf-8'))}

def phrases(text):
    cuts = [0] + [m.end() for m in re.finditer(r'[.!?:](?:’|")?\s+', text)] + [len(text)]
    cuts = sorted(set(cuts))
    return [(a, b) for a, b in zip(cuts, cuts[1:]) if text[a:b].strip()]

def new_sp(ln, x):
    W = x['words']; out = []
    for n, (a, b) in enumerate(phrases(ln['text'])):
        if n == 0: t = ln['t0']
        else:
            T = next(w[1] for w in W if w[2] >= a)
            t = max(ln['t0'], round(T - OFF, 2))
        out.append([t, a, b])
    if out: out[-1][2] = len(ln['text'])
    return out

def first_word_gap(ln, x):
    W = x['words']; worst = 0
    for t, a, b in ln['sp'][1:]:
        T = next((w[1] for w in W if w[2] >= a), None)
        if T is not None: worst = max(worst, abs(t - T))
    return worst

report = []
def patch(path, write):
    s = open(path, encoding='utf-8').read()
    i = s.index('const CH = ') + len('const CH = ')
    CH, n = json.JSONDecoder().raw_decode(s[i:])
    assert json.dumps(CH, ensure_ascii=False) == s[i:i + n], f'{path}: data block does not round-trip'
    changed = 0
    for c in CH:
        if c['k'] not in KEYS: continue
        for ci, k in enumerate(c['clips']):
            for li, ln in enumerate(k['l']):
                if not ln.get('text') or ln.get('who') in ('pause', 'piano') or ln.get('hits'): continue
                x = A[(c['k'], ci, li)]
                assert x['text'] == ln['text'] and x['t0'] == ln['t0'], f'{path}: {c["k"]} {ci} {li} differs from align.json'
                if not ln.get('sp'):
                    ln['sp'] = new_sp(ln, x); changed += 1
                    if path.endswith('index.html'): report.append((c['k'], k['t'], ln['text'], 'added', ln['sp']))
                elif first_word_gap(ln, x) > 0.3:
                    old = ln['sp']; ln['sp'] = new_sp(ln, x); changed += 1
                    if path.endswith('index.html'): report.append((c['k'], k['t'], ln['text'], f'retimed (was {old})', ln['sp']))
    out = s[:i] + json.dumps(CH, ensure_ascii=False) + s[i + n:]
    if write: open(path, 'w', encoding='utf-8').write(out)
    return changed

write = '--write' in sys.argv
for p in ('books/read/index.html', 'books/read/index-preview.html'):
    print(p, patch(p, write), 'lines changed', '(written)' if write else '(dry run)')
for r in report: print(*r, sep=' | ')
