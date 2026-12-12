# Put the S1 steps pop-up on the two lines of S1 clip 0 where the steps are explained:
# "And every major scale takes the same steps. Remember: ..." and "The two short steps come between ...".
# Changes only those two line objects' "lens" in the CH data of books/read/index.html and index-preview.html.
# Stops unless the data round-trips byte-equal and the two lines are as expected. Usage: python3 add_pop.py <file>... [--write]
import json, sys
SRC = 'pops/S1-steps.webp?v=1797100000'
WANT = {3: 'And every major scale takes the same steps.', 4: 'The two short steps come between notes three and four'}
write = '--write' in sys.argv
for fn in [a for a in sys.argv[1:] if not a.startswith('--')]:
    s = open(fn, encoding='utf-8').read()
    i = s.index('const CH = ') + len('const CH = ')
    CH, end = json.JSONDecoder().raw_decode(s, i)
    for kw in ({'ensure_ascii': False}, {}):
        if json.dumps(CH, **kw) == s[i:end]: dumpkw = kw; break
    else: sys.exit(f'{fn}: CH does not round-trip; stop')
    c = [c for c in CH if c['k'] == 'S1']; assert len(c) == 1
    lines = c[0]['clips'][0]['l']
    for j, start in WANT.items():
        L = lines[j]; assert L.get('text', '').startswith(start), (fn, j, L.get('text'))
        assert 'lens' not in L or L['lens'].get('src') == SRC, (fn, j, L.get('lens'))
        L['lens'] = {'k': 'pop', 'src': SRC}
    new = s[:i] + json.dumps(CH, **dumpkw) + s[end:]
    # only the two lens objects were added: everything outside them identical
    added = len(new) - len(s)
    print(fn, 'bytes added', added, 'expected', 2 * len(', "lens": ' + json.dumps({'k': 'pop', 'src': SRC})))
    if write: open(fn, 'w', encoding='utf-8').write(new); print(fn, 'written')
