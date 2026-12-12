import json, collections
A = json.load(open('align.json'))
st = collections.Counter(); rows = []
for x in A:
    W = x['words']
    if x['hits']: st['hits'] += 1; continue
    if not x['sp']:
        st['no sp'] += 1; rows.append((x, 'no caption highlight', None)); continue
    st['with sp'] += 1
    worst = 0; det = []
    for t, a, b in x['sp']:
        T = next((w[1] for w in W if w[2] >= a), None)
        if T is None: continue
        d = t - T; det.append(round(d, 2)); worst = max(worst, abs(d))
    x['spdiff'] = det
    if worst > 0.3: st['sp off >0.3s'] += 1; rows.append((x, 'phrase highlight off', det))
    elif worst > 0.15: st['sp 0.15-0.3'] += 1
    else: st['sp within 0.15s'] += 1
print(st)
for x, why, det in rows:
    print(x['ch'], x['clip'], x['line'], why, det, '|', x['text'][:70])
