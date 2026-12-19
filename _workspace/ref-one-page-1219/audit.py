#!/usr/bin/env python3
"""python3 audit.py <html dir> [pdf dir for the sheets that have no html]: every entry (bold head, table head word, card, composer ...) on every sheet, and the
entries that stand on more than one sheet -> audit.json. Entries are the words set in bold; a word named in passing is not an entry."""
import sys, os, re, json, collections
from bs4 import BeautifulSoup
D = sys.argv[1]; E = collections.OrderedDict()
norm = lambda t: re.sub(r'\s*\([^)]*\)', '', t).strip(' :·.,').lower()
for f in sorted(os.listdir(D)):
    if not f.endswith('.html'): continue
    b = BeautifulSoup(open(os.path.join(D, f), encoding='utf-8').read(), 'html.parser').select_one('.bk-body'); out = []
    for x in b.find_all(['b', 'a']):
        if x.find('b') or (x.name == 'a' and 'rs-key' not in (x.get('class') or [])): continue
        t = norm(x.get_text(' ', strip=True))
        for p in re.split(r',\s| · | / ', t):
            p = p.strip()
            if len(p) > 1 and not re.fullmatch(r'[\d\s/¾½¼⅛.]+', p): out.append(p)
    E[f[:-5]] = list(dict.fromkeys(out))
W = collections.defaultdict(list)
for s, es in E.items():
    for x in es: W[x].append(s)
dup = {k: v for k, v in W.items() if len(v) > 1}
json.dump(dict(entries=E, twice=dup), open('audit.json', 'w'), ensure_ascii=False, indent=1)
print(len(E), 'sheets,', sum(map(len, E.values())), 'entries,', len(dup), 'heads on two sheets')
for k, v in sorted(dup.items()): print(' ', k, '|', ', '.join(v))
