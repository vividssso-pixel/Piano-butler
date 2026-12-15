import sys
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bars import load
from PIL import ImageDraw, ImageFont
k=sys.argv[1]; x0,y0,x1,y1=map(int,sys.argv[2:6]); sc=float(sys.argv[6]) if len(sys.argv)>6 else 2
im=load(k).convert('RGB').crop((x0,y0,x1,y1)); im=im.resize((int(im.width*sc),int(im.height*sc)))
d=ImageDraw.Draw(im); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
step=20
for x in range((x0//step+1)*step, x1, step):
    X=(x-x0)*sc; d.line([(X,0),(X,im.height)],fill=(255,150,150) if x%100 else (255,0,0),width=1)
    if x%100==0: d.text((X+2,2),str(x),fill=(255,0,0),font=f)
for y in range((y0//step+1)*step, y1, step):
    Y=(y-y0)*sc; d.line([(0,Y),(im.width,Y)],fill=(150,150,255) if y%100 else (0,0,255),width=1)
    if y%100==0: d.text((2,Y+2),str(y),fill=(0,0,255),font=f)
im.save(sys.argv[7] if len(sys.argv)>7 else '/tmp/g.png')
