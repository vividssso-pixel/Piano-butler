# 16 Dec 2026: Read & listen page pictures: paste only the changed region from the new Handbook page,
# after checking that the old page and the old picture agree in that region (some pictures are older or carry their own header).
from PIL import Image, ImageChops
import glob, sys
U='/mnt/user-data/uploads/Piano Butler/books/read/pages/'
S=1000/595.5
REG={36:[(40,115,552,165)], 115:[(43,345,553,458)], 69:[(110,176,540,207.5)], 74:[(40,326.5,200,342.5),(40,344.5,200,360.5)],
     9:[(500,550,553,566)], 10:[(240,209,292,226)], 6:[(40,95,200,109.5),(40,113.8,200,128.3)]}
import os; os.makedirs('rl/out',exist_ok=True)
for n,rs in REG.items():
    pic=Image.open(U+f'p{n:03d}.webp').convert('RGB')
    o=Image.open(glob.glob(f'rl/o{n}-*.png')[0]).convert('RGB'); nw=Image.open(glob.glob(f'rl/n{n}-*.png')[0]).convert('RGB')
    for r in rs:
        b=tuple(int(round(v*S)) for v in r)
        best=None
        for dx in range(-3,4):
            for dy in range(-3,4):
                pb=(b[0]+dx,b[1]+dy,b[2]+dx,b[3]+dy)
                d=ImageChops.difference(pic.crop(pb).convert('L'),o.crop(b).convert('L')).point(lambda v:255 if v>90 else 0)
                bad=sum(1 for v in d.get_flattened_data() if v)
                if best is None or bad<best[0]: best=(bad,dx,dy)
        bad,dx,dy=best
        dn=ImageChops.difference(o.crop(b).convert('L'),nw.crop(b).convert('L')).point(lambda v:255 if v>90 else 0)
        chg=sum(1 for v in dn.get_flattened_data() if v)
        print(n,b,'shift',dx,dy,'old picture vs old page:',bad,'| change:',chg)
        assert bad<=40, 'picture and page disagree here'
        pic.paste(nw.crop(b),(b[0]+dx,b[1]+dy))
    pic.save(f'rl/out/p{n:03d}.webp','WEBP',quality=72,method=5)
