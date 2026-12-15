import sys; import os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,os.path.join(H,'..'))
from bars import load
from scores import SCORES
from PIL import ImageDraw, ImageFont
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
for slug,S in SCORES.items():
    for pi,k in enumerate(S['pages']):
        im=load(k).convert('RGB'); d=ImageDraw.Draw(im)
        for s in S['systems']:
            if s['page']!=pi: continue
            for j,b in enumerate(s['bars']):
                x0,x1=s['xs'][j],s['xs'][j+1]
                d.rectangle([x0+2,s['y0']-3,x1-2,s['y1']+3],outline=(0,160,0) if j%2 else (0,90,220),width=2)
                d.text((x0+4,s['y0']-18),str(b),fill=(0,120,0),font=f)
        for key,p,(a,b_,c,e) in S['spots']:
            if p!=pi: continue
            d.rectangle([a,b_,c,e],outline=(230,60,30),width=2); d.text((c+2,b_-4),key,fill=(230,60,30),font=f)
        im.save(f'/tmp/chk-{k}.png')
