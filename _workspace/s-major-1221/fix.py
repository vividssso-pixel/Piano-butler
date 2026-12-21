# S-major.webp: the two step labels ½ -> S (the app's tone / semitone words since e50b66c; as S-minor.webp in cd1d812).
# Every frame, frame durations and loop kept. Usage: python3 fix.py SRC OUT FONT700
import sys, struct, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageSequence
from scipy.ndimage import binary_dilation
SRC,OUT,FONT=sys.argv[1:4]
d=open(SRC,'rb').read();p=12;durs=[];loop=None
while p<len(d):
    t=d[p:p+4];n=struct.unpack('<I',d[p+4:p+8])[0]
    if t==b'ANIM':loop=struct.unpack('<H',d[p+8+4:p+8+6])[0]
    if t==b'ANMF':durs.append(int.from_bytes(d[p+8+12:p+8+15],'little'))
    p+=8+n+(n&1)
im=Image.open(SRC);frames=[f.convert('RGB').copy() for f in ImageSequence.Iterator(im)]
assert len(frames)==len(durs)==8,(len(frames),len(durs))
print('durations',durs,'loop',loop)
F7=ImageFont.truetype(FONT,15)
COL=(170,92,62)
# label boxes (x0,y0,x1,y1): right of the coral riser bar, below the step's top line
BOXES=[(254,410,278,424),(502,284,526,298)]
def glyph(A,b):
    x0,y0,x1,y1=b;r=A[y0:y1,x0:x1]
    m=(r[...,0]-r[...,2]>40)&(r[...,0]>150)&(r[...,1]<190)   # coral ink, not the peach fill
    return m
# the glyph read off frame 0 (no figure near either label; the label never moves)
arrs=[np.array(f).astype(int) for f in frames]
MASK=[glyph(arrs[0],b) for b in BOXES]
for A in arrs:
    for b,m in zip(BOXES,MASK):
        g=glyph(A,b);extra=g&~binary_dilation(m,iterations=2)
        print('frame glyph px',g.sum(),'outside the frame-0 glyph',extra.sum());assert extra.sum()<=2
for b,m in zip(BOXES,MASK):
    ys,xs=np.nonzero(m);print('glyph',b,'x',xs.min()+b[0],xs.max()+b[0],'y',ys.min()+b[1],ys.max()+b[1],'px',m.sum())
def fix(A):
    A=A.copy()
    for (x0,y0,x1,y1),m in zip(BOXES,MASK):
        md=binary_dilation(m,iterations=2);r=A[y0:y1,x0:x1]
        for yy in range(r.shape[0]):
            if md[yy].any():
                keep=~md[yy];row=r[yy]
                row[md[yy]]=np.median(row[keep],0) if keep.sum()>=4 else np.median(row,0)
        A[y0:y1,x0:x1]=r
    o=Image.fromarray(A.astype('uint8'));D=ImageDraw.Draw(o)
    for (x0,y0,x1,y1),m in zip(BOXES,MASK):
        ys,xs=np.nonzero(m);gx=xs.min()+x0;gy=(ys.min()+ys.max())/2+y0
        bb=F7.getbbox('S');D.text((gx-bb[0],gy-(bb[1]+bb[3])/2),'S',font=F7,fill=COL)
    return o
out=[fix(A) for A in arrs]
out[0].save(OUT,save_all=True,append_images=out[1:],duration=durs,loop=loop if loop is not None else 0,quality=92,method=6,lossless=False)
