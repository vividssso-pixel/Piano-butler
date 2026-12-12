#!/usr/bin/env python3
"""Apply a read-along plan (plan-open.json from plan.py) to books/read/index.html and index-preview.html.
Run from the repo root:  python3 _workspace/readalong-1212/apply_plan.py _workspace/readalong-1212/plan-open.json [--write]
Changes only 'sp' on the planned lines; stops if a line's text, start or current 'sp' differs from the plan, or if
the data block does not round-trip byte for byte."""
import json, sys
plan = json.load(open(sys.argv[1], encoding='utf-8')); write = '--write' in sys.argv
P = {(p['ch'], p['clip'], p['line']): p for p in plan}
for path in ('books/read/index.html', 'books/read/index-preview.html'):
    s = open(path, encoding='utf-8').read()
    i = s.index('const CH = ') + len('const CH = ')
    CH, n = json.JSONDecoder().raw_decode(s[i:])
    assert json.dumps(CH, ensure_ascii=False) == s[i:i + n], f'{path}: data block does not round-trip'
    done = 0
    for c in CH:
        for ci, k in enumerate(c.get('clips', [])):
            for li, ln in enumerate(k['l']):
                p = P.get((c['k'], ci, li))
                if not p: continue
                assert ln.get('text') == p['text'] and ln['t0'] == p['t0'] and ln.get('sp') == p['old'], f'{path}: {c["k"]} {ci} {li} is not as planned'
                ln['sp'] = p['sp']; done += 1
    assert done == len(plan), f'{path}: {done} of {len(plan)} lines found'
    if write: open(path, 'w', encoding='utf-8').write(s[:i] + json.dumps(CH, ensure_ascii=False) + s[i + n:])
    print(path, done, 'lines', '(written)' if write else '(dry run)')
