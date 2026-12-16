# Joins the occurrences (occ.json), the proved voice path of each line (voicepath.json) and the verdicts (verdicts.py)
# into inventory.csv and summary.md.
import json, csv, sys, collections
sys.path.insert(0, '.'); from verdicts import V; from respell import RESPELL
occ = json.load(open('occ.json')); vp = {(r['f'], r['t0']): r for r in json.load(open('voicepath.json'))}
engb = json.load(open('engb.json'))
ONE = {'non legato', 'legato', 'pianoforte', 'senza sordino', 'sostenuto', 'rubato', 'una corda', 'trillo'}
rows = []
for o in occ:
    t = o['term'].lower()
    if o['kind'] == 'music' and t == 'piano': continue
    if t == 'fine' and o['ch'] not in ('B3', 'O3'): continue      # L2 "Fine. Patience", L7 "if it is fine": English
    r = vp[(o['f'], o['t0'])]
    itok = [w for w, d in r['it'] if d < .03]
    best = min([x for x in (r['d_en'], r['d_one']) if x is not None])
    if any(w.lower() in t for w in itok): path, verdict, said = 'Italian voice (audio.py IT_WORDS)', 'right', 'Italian voice'
    elif r['d_one'] is not None and r['d_one'] < .05 and t in ONE: path, verdict, said = 'one voice, Italian phonemes (onevoice.py)', 'right', 'Italian phonemes'
    else:
        st, heard = V[t]; verdict = st; said = heard
        path = 'en-gb voice' + ('' if (best < .05 or itok) else ' (line not matched exactly: d=%.3f)' % best)
    rows.append(dict(chapter=o['ch'], chapter_title=o['chap'], clip=o['clipt'], file=o['f'], t0=o['t0'], who=o['who'], kind=o['kind'],
                     term=o['term'], path=path, verdict=verdict, said=said, engb_phonemes=engb.get(t, ''), proposed=RESPELL.get(t, ''),
                     d_en=r['d_en'], d_one=r['d_one'] if r['d_one'] is not None else '', it=';'.join('%s=%.3f' % tuple(x) for x in r['it']), text=o['text']))
with open('inventory.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
c = collections.Counter((r['kind'], r['verdict']) for r in rows)
print(len(rows), 'occurrences'); print(sorted(c.items()))
wrong = collections.defaultdict(list)
for r in rows:
    if r['verdict'] == 'wrong': wrong[(r['kind'], r['term'].lower())].append(r)
L = ['| Word | Times | Where (chapter, clip, s) | Said now | Proposed phonemes |', '|---|---|---|---|---|']
for (k, t), rs in sorted(wrong.items(), key=lambda x: (x[0][0] != 'music', -len(x[1]), x[0][1])):
    where = '; '.join(sorted({'%s %s %.1f' % (r['chapter'], r['file'].split('/')[-1].replace('.mp3', ''), r['t0']) for r in rs}))
    L.append('| %s | %d | %s | %s | `%s` |' % (t, len(rs), where, rs[0]['said'], RESPELL.get(t, '')))
open('wrong-table.md', 'w').write('\n'.join(L) + '\n')
paths = collections.Counter(r['path'].split(' (')[0] for r in rows); print(paths)
print('not matched:', sum('not matched' in r['path'] for r in rows))
