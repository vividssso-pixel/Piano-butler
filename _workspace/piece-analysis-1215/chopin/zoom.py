# zoom.py SYS BAR [part: t|b|a] [scale] -> crops/z{bar}{part}.png with pitch labels at both sides
import sys; sys.path.insert(0,'..')
from scores import CHOPIN
from PIL import Image, ImageDraw
import numpy as np
n=int(sys.argv[1]); bar=int(sys.argv[2]); part=sys.argv[3] if len(sys.argv)>3 else 'a'; sc=float(sys.argv[4]) if len(sys.argv)>4 else 4
sy=CHOPIN['systems'][n]; im=Image.open(f"../score-pages/{CHOPIN['pages'][sy['page']]}.png").convert('L'); A=np.array(im)<140
i=sy['bars'].index(bar); x0=sy['xs'][i]-6; x1=sy['xs'][i+1]+6
mid=(sy['y0']+sy['y1'])//2
y0,y1={'t':(sy['y0']-45,mid+5),'b':(mid-5,sy['y1']+45),'a':(sy['y0']-45,sy['y1']+45)}[part]
def staff(xa,xb):
    r=A[sy['y0']-15:sy['y1']+16, xa:xb].mean(1)
    for thr in (0.7,0.6,0.5,0.4,0.3):
        cand=[k for k in range(len(r)) if r[k]>thr]; g=[]
        for c in cand:
            if g and c-g[-1][-1]<=2: g[-1].append(c)
            else: g.append([c])
        ys=[sy['y0']-15+np.mean(q) for q in g]
        out=[]
        for half in ([y for y in ys if y<mid],[y for y in ys if y>=mid]):
            best=None
            for k in range(len(half)-4):
                f=half[k:k+5]; d=np.diff(f)
                if d.min()>6.5 and d.max()<11 and d.max()-d.min()<2.6: best=f
            out.append(best)
        if out[0] is not None and out[1] is not None: return out
    return None
c=im.crop((x0,y0,x1,y1)); c=c.resize((int(c.width*sc),int(c.height*sc)),Image.LANCZOS).convert('RGB')
M=40; can=Image.new('RGB',(c.width+2*M,c.height),'white'); can.paste(c,(M,0)); d=ImageDraw.Draw(can)
w=x1-x0
for side,(xa,xb) in enumerate([(x0+4,x0+w//2),(x0+w//2,x1-4)]):
    st=staff(xa,xb) or staff(sy['xs'][0]+5,sy['xs'][-1]-5)
    if not st: print('no staff'); continue
    T,B=st
    tn='C7 B6 A6 G6 F6 E6 D6 C6 B5 A5 G5 F5 E5 D5 C5 B4 A4 G4 F4 E4 D4 C4 B3 A3 G3 F3 E3'.split()  # F5 = index 11
    bn='G4 F4 E4 D4 C4 B3 A3 G3 F3 E3 D3 C3 B2 A2 G2 F2 E2 D2 C2 B1 A1 G1 F1 E1'.split()  # A3 = 6
    for names,lines,ref in ((tn,T,11),(bn,B,6)):
        sp=(lines[-1]-lines[0])/4
        for k,nm in enumerate(names):
            y=lines[0]+(k-ref)*sp/2
            if y<y0 or y>y1: continue
            if lines is T and y>mid: continue
            if lines is B and y<mid-sp: continue
            yy=(y-y0)*sc; online=(k-ref)%2==0
            col=(200,0,0) if online else (0,0,220)
            xx=1 if side==0 else can.width-M+2
            d.text((xx,yy-5),nm,fill=col)
            if online: d.line((M-6,yy,M,yy) if side==0 else (can.width-M,yy,can.width-M+6,yy),fill=col,width=2)
p=f'crops/z{bar}{part}.png'; can.save(p); print(p,can.size)
