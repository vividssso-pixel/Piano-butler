import os as _os
CDL=_os.environ.get('CDL_SCORE', _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import json, numpy as np
from PIL import Image, ImageDraw, ImageFont
import glob
D=CDL+'/'
N=json.load(open(D+'notes.json'))
FROMONT_BARS=[3,4,4,3, 3,3,3,3,2, 2,2,2,2,2, 2,2,2,2,2, 2,2,2,2,2, 3,4,2,2,3]
pages=sorted(glob.glob(D+'out/hi-fromont-breaks-p-*.png'), key=lambda s:int(s.split('-')[-1][:-4]))
crops=[]
for pg in pages:
    im=Image.open(pg).convert('L'); a=np.array(im)<128
    rowdark=a.sum(1)
    staff=rowdark> a.shape[1]*0.5          # staff-line rows
    ys=np.where(staff)[0]
    lines=[]
    for y in ys:
        if lines and y-lines[-1][1]<=2: lines[-1][1]=y
        else: lines.append([y,y])
    groups=[]   # 5 evenly spaced lines = a staff
    i=0
    while i+4<len(lines):
        c=[(l[0]+l[1])/2 for l in lines[i:i+5]]
        g=np.diff(c)
        if g.max()-g.min()<3 and 6<g.mean()<20:
            groups.append([lines[i][0],lines[i+4][1]]); i+=5
        else: i+=1
    # pair staves into systems
    for i in range(0,len(groups)-1,2):
        top=max(0,groups[i][0]-70); bot=min(a.shape[0],groups[i+1][1]+110)
        crops.append(im.crop((0,top,im.width,bot)))
print(len(crops),'systems found')
bar0=1
for k,(n,crop) in enumerate(zip(FROMONT_BARS,crops)):
    b0=bar0; b1=bar0+n-1; bar0+=n
    W=crop.width; H=300; roll=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(roll)
    x0,x1=150,W-60
    lo,hi=24,100
    t0=(b0-1)*3; t1=b1*3
    X=lambda t: x0+(t-t0)/(t1-t0)*(x1-x0)
    Y=lambda p: H-20-(p-lo)/(hi-lo)*(H-40)
    for b in range(b0,b1+2):
        xx=X((b-1)*3); d.line([(xx,10),(xx,H-10)],fill=(150,150,150),width=2)
        if b<=b1: d.text((xx+4,12),str(b),fill=(0,0,0))
        for j in (1,2):
            if b<=b1: xb=X((b-1)*3+j); d.line([(xb,20),(xb,H-15)],fill=(225,225,225),width=1)
    for p in (36,48,60,72,84,96):
        d.line([(x0,Y(p)),(x1,Y(p))],fill=(235,235,235)); d.text((x0-40,Y(p)-6),'C%d'%(p//12-1),fill=(120,120,120))
    for b,l,p,v,h in N:
        if t0-1e-6<=b<t1-1e-6:
            col=(228,87,46) if h==0 else (38,41,107)
            d.rectangle([X(b),Y(p)-3,max(X(b)+3,X(min(b+l,t1))-1),Y(p)+3],fill=col)
    out=Image.new('RGB',(W,crop.height+H+10),'white'); out.paste(crop.convert('RGB'),(0,0)); out.paste(roll,(0,crop.height+10))
    out.save(D+'out/check/sys%02d-bars%02d-%02d.png'%(k+1,b0,b1))
print('done', bar0-1)
