# 3 Dec 2026 (January plan): eight rooms in Rhythm / Bars and time pointed at the wrong Handbook pages (the old chapter order).
# Correct pages read from the whole Handbook PDF (chapter opener + its CONTINUED pages) and confirmed by each Workbook
# page's own "HANDBOOK P. n" header. Fixes rooms and the review rooms' parts, keyed by chapter title.
import json, sys
P = sys.argv[1]; h = open(P).read()
FIX = {'Bar lines': '48', 'Time signatures': '49–50', 'Compound time': '51–52', 'Irregular time': '53',
       'Groups and beams': '54', 'Upbeats (anacrusis)': '55', 'Triplets': '44', 'Rhythm: off the beat': '45–46'}
k = h.index('const HB_ROOMS = ') + len('const HB_ROOMS = ')
R, n = json.JSONDecoder().raw_decode(h[k:])
done = []
for r in R:
    if r.get('en') in FIX and r.get('pages') and r['pages'] != FIX[r['en']]:
        done.append((r['id'], r['pages'], FIX[r['en']])); r['pages'] = FIX[r['en']]
    for p in r.get('review') or []:
        if p.get('chen') in FIX and p['pages'] != FIX[p['chen']]:
            done.append((r['id'] + ':' + p['ch'], p['pages'], FIX[p['chen']])); p['pages'] = FIX[p['chen']]
h = h[:k] + json.dumps(R, ensure_ascii=False) + h[k + n:]
open(P, 'w').write(h)
for d in done: print(*d)
print(len(done), 'fixed')
