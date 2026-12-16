# Which voice script holds each line's text (read only). Usage: python3 where.py texts.json out.json  (run in the repo root)
import json, os, re, sys
texts = json.load(open(sys.argv[1]))
files = []
for root, ds, fs in os.walk('_workspace'):
    if '/out' in root or 'node_modules' in root or '/hr/ws' in root or '/x' in root: continue
    for f in fs:
        if f.endswith('.py'): files.append(os.path.join(root, f))
src = {}
for f in files:
    try: s = open(f, encoding='utf-8').read()
    except Exception: continue
    if 'kokoro' in s.lower() or 'import audio' in s or 'audio as A' in s or 'onevoice' in s or "('B'," in s: src[f] = s
def norm(x): return re.sub(r'\s+', ' ', x.replace('\\u2019', '’').replace("\\'", "'"))
src = {f: norm(s) for f, s in src.items()}
out = {}
for t in texts:
    key = norm(t)[:70]
    key2 = key.replace('’', "'")
    out[t] = sorted(f for f, s in src.items() if key in s or key2 in s)
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
print(len(texts), 'texts;', sum(1 for v in out.values() if v), 'found in a script;', len(src), 'scripts read')
