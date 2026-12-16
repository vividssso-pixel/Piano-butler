# crop.py SYS [BAR_FROM BAR_TO] [scale] -> crops/sNN_a-b.png, with pitch labels in the margins
import sys; sys.path.insert(0,'..')
from scores import CHOPIN
from PIL import Image, ImageDraw
import numpy as np
n=int(sys.argv[1]); sy=CHOPIN['systems'][n]
im=Image.open(f"../score-pages/{CHOPIN['pages'][sy['page']]}.png").convert('L')
A=np.array(im)<128
bars=sy['bars']; xs=sy['xs']
a=int(sys.argv[2]) if len(sys.argv)>2 else bars[0]; b=int(sys.argv[3]) if len(sys.argv)>3 else bars[-1]
sc=float(sys.argv[4]) if len(sys.argv)>4 else 2.5
ia=bars.index(a); ib=bars.index(b)
x0=xs[ia]-8 if ia else 0; x1=min(xs[ib+1]+8,im.width)
def lines(xa,xb):
    reg=A[sy['y0']-10:sy['y1']+11, xa:xb]; r=reg.mean(1)
    ys=[i+sy['y0']-10 for i in range(len(r)) if r[i]>0.45]
    cl=[]
    for y in ys:
        if cl and y-cl[-1][-1]<=2: cl[-1].append(y)
        else: cl.append([y])
    return [sum(c)/len(c) for c in cl]
def fit(L,top):
    # want 5 lines treble near y0, 5 bass near y1
    if top: c=[y for y in L if y<sy['y0']+45]
    else: c=[y for y in L if y>sy['y1']-45]
    return c
YT=y0=sy['y0']-62; Y1=sy['y1']+80
out=[]
for xa,xb in [(x0,x0+ (x1-x0)//2),(x0+(x1-x0)//2,x1)]:
    L=lines(xa+10,xb-10); out.append((fit(L,1),fit(L,0)))
crop=im.crop((x0,YT,x1,Y1)).resize((int((x1-x0)*sc),int((Y1-YT)*sc)),Image.LANCZOS)
M=70
can=Image.new('RGB',(crop.width+2*M,crop.height),'white'); can.paste(crop.convert('RGB'),(M,0))
d=ImageDraw.Draw(can)
tn=['F5','E5','D5','C5','B4','A4','G4','F4','E4','D4','C4','B3','A3']
tn_up=['C6','B5','A5','G5','F5']  # above
bn=['A3','G3','F3','E3','D3','C3','B2','A2','G2','F2','E2','D2','C2','B1','A1','G1','F1']
bn_up=['E4','D4','C4','B3','A3']
for side,(T,B) in zip((0,1),out):
    if len(T)<5 or len(B)<5: print('warn lines',T,B); 
    if len(T)>=5:
        top=T[0]; sp=(T[-1]-T[0])/(len(T)-1)
        names=['C6','B5','A5','G5','F5','E5','D5','C5','B4','A4','G4','F4','E4','D4','C4','B3','A3','G3']
        for k,nm in enumerate(names):
            y=top+(k-4)*sp/2
            yy=(y-YT)*sc; xx=4 if side==0 else can.width-M+4
            col=(200,0,0) if (k-4)%2==0 else (0,0,200)
            d.text((xx,yy-6),nm,fill=col); d.line((xx+30 if side==0 else xx-4, yy, M-2 if side==0 else xx+24, yy) if side==0 else (xx-4,yy,xx+0,yy),fill=col)
    if len(B)>=5:
        top=B[0]; sp=(B[-1]-B[0])/(len(B)-1)
        names=['G4','F4','E4','D4','C4','B3','A3','G3','F3','E3','D3','C3','B2','A2','G2','F2','E2','D2','C2','B1','A1','G1','F1','E1']
        for k,nm in enumerate(names):
            y=top+(k-6)*sp/2
            yy=(y-YT)*sc; xx=4 if side==0 else can.width-M+4
            col=(200,0,0) if (k-6)%2==0 else (0,120,0)
            d.text((xx,yy-6),nm,fill=col)
            if side==0: d.line((xx+30,yy,M-2,yy),fill=col)
p=f'crops/s{n:02d}_{a}-{b}.png'; can.save(p); print(p,can.size)
