import json, sys
from PIL import Image, ImageDraw
def CHof(f):
    s = open(f).read(); i = s.index('const CH = ') + 11; return json.JSONDecoder().raw_decode(s[i:])[0]
def draw(CH, p, col=(242, 169, 0)):
    im = Image.open('pages/p%03d.webp' % p).convert('RGB'); ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for ch in CH:
        for k in ch.get('clips') or []:
            for l in k['l']:
                for m in l.get('mk') or []:
                    if m.get('pop') or m.get('p') != p: continue
                    for (x, y, w, h) in m['r']:
                        if m['k'] == 'nt': x, y, w, h = x - w * .55, y - h * .55, w * 2.1, h * 2.1
                        X0, Y0, X1, Y1 = x * 1000, y * 1416, (x + w) * 1000, (y + h) * 1416
                        if m['k'] == 'hi': d.rectangle([X0, Y0 + .3 * (Y1 - Y0), X1, Y1], fill=(255, 206, 84, 130))
                        else: d.rectangle([X0, Y0, X1, Y1], outline=(242, 169, 0, 255), width=3)
    return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
if __name__ == '__main__':
    a, b, out = CHof(sys.argv[1]), CHof(sys.argv[2]), sys.argv[3]
    for p in map(int, sys.argv[4].split(',')):
        A, B = draw(a, p), draw(b, p); c = Image.new('RGB', (2020, 1416), 'white'); c.paste(A, (0, 0)); c.paste(B, (1020, 0))
        ImageDraw.Draw(c).text((10, 1395), 'p%d before' % p, fill=(200, 0, 0)); ImageDraw.Draw(c).text((1030, 1395), 'p%d after' % p, fill=(0, 140, 0))
        c.save('%s/p%03d-before-after.png' % (out, p))
