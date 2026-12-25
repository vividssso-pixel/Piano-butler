import json, sys
sys.path.insert(0, '.')
import pbfig as F
from shapely.geometry import Polygon
from shapely.ops import unary_union
bad = 0
for c in json.load(open('out/chains.json')):
    g = unary_union([F.cap(c['P'][i], c['P'][i + 1], c['R'][i], c['R'][i + 1]) for i in range(len(c['P']) - 1)])
    if c['rho']: g = g.buffer(c['rho'], quad_segs=40).buffer(-c['rho'], quad_segs=40)
    mine = Polygon(c['poly'])
    ok = mine.is_valid
    sym = mine.symmetric_difference(g).area if ok else -1
    hd = mine.exterior.hausdorff_distance(g.exterior) if ok and g.geom_type == 'Polygon' else -1
    flag = (not ok) or hd > 0.15
    if flag or c['name'] in ('arm', 'leg', 'finger'):
        print('%-7s valid=%s area=%.1f diff=%.3f hausdorff=%.3f rho=%.2f n=%d %s' % (c['name'], ok, g.area, sym, hd, c['rho'], len(c['P']), 'CHECK' if flag else ''))
    bad += flag
print('checked; to look at:', bad)
