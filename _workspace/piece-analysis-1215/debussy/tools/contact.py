import sys, json
from PIL import Image, ImageDraw
d = sys.argv[1]; S = json.load(open(f'{d}/systems.json')); sel = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(len(S))
ims = []
for i in sel:
    s = S[i]; im = Image.open(f'{d}/{s["png"]}').convert('RGB'); dr = ImageDraw.Draw(im)
    for j, x in enumerate(s['bx']):
        dr.line([(x, 0), (x, 30)], fill=(255, 0, 0), width=5); dr.line([(x, im.height - 30), (x, im.height)], fill=(255, 0, 0), width=5)
        if j < len(s['bars']): dr.text((x + 8, im.height - 28), str(s['bars'][j]), fill=(255, 0, 0))
    dr.line([(s['x0'], 0), (s['x0'], 50)], fill=(0, 160, 0), width=5)
    for b, xl, xr in s['cols']: dr.line([(xl, im.height - 12), (xr, im.height - 12)], fill=(0, 0, 255), width=6)
    ims.append(im.resize((im.width // 3, im.height // 3)))
H = sum(i.height for i in ims); out = Image.new('RGB', (max(i.width for i in ims), H), 'white'); y = 0
for i in ims: out.paste(i, (0, y)); y += i.height
out.save(sys.argv[2])
