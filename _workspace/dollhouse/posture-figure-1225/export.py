#!/usr/bin/env python3
"""The book's own outlines for the parts of the person that never change shape (pbfig.py), as numbers for the app.
Each is a closed outline, clockwise (y up), x y x y ..., in centimetres, simplified to 0.03 cm (hands: 0.012).
Run beside a copy of _workspace/level-books/pbfig.py: python3 export.py  ->  pf-baked.js"""
import sys, json, math
sys.path.insert(0, '.')
import pbfig as F
from shapely.geometry import Polygon, box
from shapely.geometry.polygon import orient
from shapely import affinity

def flat(g, tol=0.03, nd=2):
    if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda p: p.area)
    g = orient(g.simplify(tol, preserve_topology=True), sign=-1.0)
    return [round(v, nd) for p in list(g.exterior.coords)[:-1] for v in p]

class Rec:
    """Stands in for a Canvas: keeps what a drawing function draws."""
    def __init__(self): self.items = []; self.s = 1.0; self.clip = None
    def shape(self, g, **kw): self.items.append(('shape', g, kw))
    def line(self, pts, **kw): self.items.append(('line', list(pts), kw))
    def geomline(self, g, **kw): self.items.append(('gline', g, kw))
    def text(self, p, s, **kw): self.items.append(('text', p, dict(kw, s=s)))
    def arrow(self, p0, p1, **kw): self.items.append(('arrow', (p0, p1), kw))

out = {}
head, bob = F.head_shapes((0.0, 0.0), 0.0, 'bob'); _, short = F.head_shapes((0.0, 0.0), 0.0, 'short')
out['head'] = flat(head); out['bob'] = flat(bob); out['short'] = flat(short)
out['shoeFlat'] = flat(F.shoe_flat((0.0, F.BODY['ankle'])))
Tl = F.BODY['torso']
out['shirt'] = flat(F.smooth(Polygon([(-9.3, 1.0), (-9.3, Tl - 5.0), (-5.2, Tl + 2.6), (4.6, Tl + 2.6), (9.2, Tl - 5.0), (10.4, Tl * 0.56), (9.3, 9.0), (9.2, 1.0)]), 0.0, 4.4))
out['pelvis'] = flat(F.ellipse((-0.8, -0.8), 9.9, 8.8).intersection(box(-1e3, -9.3, 1e3, 1e3)))
out['pelvisRound'] = flat(F.ellipse((-0.8, -0.8), 9.9, 8.8))          # the rag doll's: not cut at the seat

# ---- the hand from above (the right hand; the left is its mirror): outline, cuff, and each finger for lighting
calls = []
cap0, chain0 = F.cap, F.chain
F.cap = lambda *a: (calls.append(('cap', a)), cap0(*a))[1]
F.chain = lambda *a: (calls.append(('chain', a)), chain0(*a))[1]
r = Rec(); tips = F.hand_top(r, right=True, origin=(0.0, 0.0), stroke=1.05)
F.cap, F.chain = cap0, chain0
shapes = [it for it in r.items if it[0] == 'shape']
out['handTop'] = flat(shapes[0][1], 0.012, 3); out['handCuff'] = flat(shapes[1][1], 0.012, 3)
fing = [c for c in calls if c[0] == 'cap'][:4]; thumb = [c for c in calls if c[0] == 'chain'][0]
hand = {'tips': {str(k): [round(t[0], 3), round(t[1], 3), round(a, 2), r_] for k, (t, a, r_) in tips.items()},
        'fingers': [[round(v, 3) for v in (c[1][0][0], c[1][0][1], c[1][1][0], c[1][1][1], c[1][2], c[1][3])] for c in fing],
        'thumb': [[round(p[0], 3), round(p[1], 3), rr] for p, rr in zip(thumb[1][0], thumb[1][1])]}

# ---- the small round hand from above (the arm glide)
r = Rec(); F.mini_hand(r, (0.0, 0.0), 90.0, s=1.0); out['miniHand'] = flat(r.items[0][1], 0.02)

# ---- the player from the front (wings_seated): head, hair, shirt, a knee with its shin; seat_h = 0, so add the seat's height
r = Rec(); j = F.wings_seated(r, stroke=0.8, seat_h=0.0, arrows=False, head=1.0)
sh = [it[1] for it in r.items if it[0] == 'shape']
# order drawn: 2 stool legs, seat, 2 shoes, lap, neck, shirt, knee(-1), knee(+1), face, hair, then per arm: arm+hand, sleeve
names = ['leg0', 'leg1', 'seat', 'shoe0', 'shoe1', 'lap', 'neck', 'shirtF', 'kneeL', 'kneeF', 'faceF', 'hairF']
front = dict(zip(names, sh[:12]))
out['shirtF'] = flat(front['shirtF'])
hair = front['hairF'] if front['hairF'].geom_type == 'Polygon' else max(front['hairF'].geoms, key=lambda p: p.area)
for k, g in (('faceF', front['faceF']), ('hairF', hair)): out[k] = flat(affinity.translate(g, 0.0, -(9.0 + Tl - 2.0 + 8.0 + 11.5)))      # about the head's own centre
hip_y = 9.0; sh_y = hip_y + Tl - 2.0
front_meta = {'shY': sh_y, 'hipY': hip_y, 'headC': [0.0, sh_y + 8.0 + 11.5], 'S': list(j[1]['S']), 'W': list(j[1]['W']), 'hand': list(j[1]['hand'])}

js = 'const PBF_B = {\n' + ',\n'.join('  %s: [%s]' % (k, ','.join(('%g' % v) for v in a)) for k, a in out.items()) + '\n};\n'
js += 'const PBF_HT = ' + json.dumps(hand, separators=(',', ':')).replace('"', '') + ';\n'
open('pf-baked.js', 'w').write(js)
print({k: len(a) // 2 for k, a in out.items()}, len(js)); print(front_meta); print(hand['tips'])
