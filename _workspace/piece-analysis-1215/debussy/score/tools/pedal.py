# Our pedal (sustain) suggestion: change points per bar, in quavers (0-8). 'h' = half change (bass is still held by the fingers)
import os as _os
CDL=_os.environ.get('CDL_SCORE', _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import json
P = {
 1:[0], 2:[0], 3:[0], 4:[0], 5:[0,6], 6:[0,6], 7:[0,6], 8:[0,6], 9:[0], 10:[0], 11:[0], 12:[0], 13:[0], 14:[0,'4.5h'],
 15:[0], 16:[0,6], 17:[0], 18:[0,6], 19:[0], 20:[0], 21:[0], 22:[0], 23:[0], 24:[0], 25:[0,6], 26:[0,6],
 27:[0,3,6], 28:[0,3,6], 29:[0], 30:[0], 31:[0,3,6], 32:[0,3,6], 33:[0,3,6], 34:[0,3,6], 35:[0,3,6], 36:[0,3,6],
 37:[0,3,6], 38:[0,3,6], 39:[0,3,6], 40:[0,3,6], 41:[0,'6h'], 42:[0,6], 43:[0,'6h'], 44:[0,'6h'], 45:[0,3,6], 46:[0,3,6],
 47:[0,6], 48:[0,6], 49:[0], 50:[0], 51:[0], 52:[0], 53:[0], 54:[0], 55:[0,6], 56:[0,6], 57:[0,6], 58:[0,6],
 59:[0], 60:[0], 61:[0], 62:[0], 63:[0], 64:[0], 65:[0], 66:[0,3,6], 67:[0,3], 68:[0,3,6], 69:[0,3], 70:[0,'6h'], 71:[0], 72:[0],
}
LIFT = 0.25   # quavers: LEGATO pedalling (review 16 Dec): the foot comes up AT the new bass and goes down this much later,
              # so the old sound rings right up to the new note (no dry gap) and the new note is caught just after it
pts=[]
for b in range(1,73):
    for c in P[b]:
        half = isinstance(c,str)
        q = float(str(c).rstrip('h'))
        pts.append(((b-1)*9+q, half))
end = 72*9.0
ranges=[]
for i,(q,h) in enumerate(pts):
    nq = pts[i+1][0] if i+1<len(pts) else end
    e = nq if i+1<len(pts) else end
    s0 = q + LIFT if i else q
    ranges.append([round(s0/3,4), round(e/3,4)])
json.dump(ranges, open(CDL+'/pedal.json','w'))
json.dump({'changes':[[b,str(c)] for b in P for c in P[b]]}, open(CDL+'/work/pedal-spec.json','w'))
print(len(ranges), ranges[:4], ranges[-2:])
