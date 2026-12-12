#!/usr/bin/env python3
# Draw the marks of chosen lines on their picture (as the player draws them), for looking at.
# python3 overlay.py <index.html> <out dir> CH:clip:line [...]
import json, sys, os
from PIL import Image, ImageDraw
src, outd = sys.argv[1], sys.argv[2]; base = os.path.dirname(src); os.makedirs(outd, exist_ok=True)
s = open(src, encoding='utf-8').read(); i = s.index('const CH = ') + len('const CH = ')
CH, _ = json.JSONDecoder().raw_decode(s[i:]); by = {c['k']: c for c in CH}
COL = {'hi': (255, 190, 0), 'key': (230, 120, 0), 'nt': (220, 0, 120), 'blk': (0, 160, 255)}
for spec in sys.argv[3:]:
    k, ci, li = spec.split(':'); l = by[k]['clips'][int(ci)]['l'][int(li)]
    groups = {}
    for m in l.get('mk') or []:
        tgt = ('pops/%s.webp' % m['pop']) if m.get('pop') else ('pages/p%03d.webp' % m['p'])
        groups.setdefault(tgt, []).append(m)
    for tgt, ms in groups.items():
        im = Image.open(os.path.join(base, tgt)).convert('RGB'); W, H = im.size; d = ImageDraw.Draw(im)
        for m in ms:
            for (x, y, w, h) in m['r']:
                if m['k'] == 'nt': x, y, w, h = x - w * .55, y - h * .55, w * 2.1, h * 2.1
                d.rectangle([x * W, y * H, (x + w) * W, (y + h) * H], outline=COL.get(m['k'], (255, 0, 0)), width=4)
        name = '%s-c%s-l%s-%s.png' % (k, ci, li, os.path.basename(tgt).split('.')[0])
        im.thumbnail((900, 1300)); im.save(os.path.join(outd, name)); print(name, (l.get('text') or l.get('who'))[:70])
