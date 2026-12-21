# S-minor.webp: "half steps" -> "semitones", the step labels ½ -> S and 1½ -> T+S (the app's wording since e50b66c). Every frame, durations and loop kept.
import struct, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageSequence
SRC='/mnt/user-data/uploads/Piano Butler/books/pictures/S-minor.webp'
d=open(SRC,'rb').read();p=12;durs=[]
while p<len(d):
    t=d[p:p+4];n=struct.unpack('<I',d[p+4:p+8])[0]
    if t==b'ANMF':durs.append(int.from_bytes(d[p+8+12:p+8+15],'little'))
    p+=8+n+(n&1)
im=Image.open(SRC);frames=[f.convert('RGB').copy() for f in ImageSequence.Iterator(im)];assert len(frames)==len(durs)==104
F4=ImageFont.truetype('ttf/figtree-latin-400-normal.ttf',17.75)
F7=ImageFont.truetype('ttf/figtree-latin-700-normal.ttf',15)
a0=np.array(frames[0]).astype(int)
# --- subtitle: words at x 228-303 'half steps'; tail from 310
NAVY=(38,40,72)
def sub(img):
    A=np.array(img).copy();tail=A[70:97,308:518].copy()
    A[70:97,226:530]=255;dx=OFF['dx'];A[70:97,308+dx:518+dx]=np.minimum(A[70:97,308+dx:518+dx],tail)
    o=Image.fromarray(A.astype('uint8'));ImageDraw.Draw(o).text((OFF['x'],OFF['y']),'semitones',font=F4,fill=NAVY);return o
# find x,y offset of the font against 'half' (x 228-256)
reg=255-np.array(frames[0].convert('L')).astype(float)[70:97,224:262]
best=None
for y in np.arange(64,80,.25):
  for x in np.arange(224,232,.25):
    t=Image.new('L',(1000,120),0);ImageDraw.Draw(t).text((x,y),'half',font=F4,fill=255);r=np.array(t).astype(float)[70:97,224:262]
    c=np.corrcoef(r.ravel(),reg.ravel())[0,1]
    if best is None or c>best[0]:best=(c,x,y)
print('half fit',best)
x=best[1];t=Image.new('L',(1000,120),0);ImageDraw.Draw(t).text((x,best[2]),'semitones',font=F4,fill=255);ink_end=np.nonzero(np.array(t)[70:97].max(0)>100)[0].max()
OFF={'x':x,'y':best[2],'dx':int(round(ink_end+1+6-310))};print(OFF)
# --- labels
BARS=[(198,402,'S'),(405,282,'S'),(645,435,'S'),(801,351,'S'),(853,320,'T+S'),(905,282,'S')]
def glyph_mask(A,bx,by,lab):
    y0=by+1 if lab=='S' else by-4;y1=by+17 if lab=='S' else by+14
    r=A[y0:y1,bx+2:bx+40];bg=np.median(r.reshape(-1,3),0)
    m=np.zeros(r.shape[:2],bool);m[:,8:]=True;m&=(np.abs(r-bg).sum(2)>45)&(r[...,0]-r[...,2]>25)&(r[...,0]>120)
    return y0,y1,m
MASKS=[]
for bx,by,lab in BARS:
    y0,y1,m=glyph_mask(a0,bx,by,lab);m2=glyph_mask(np.array(frames[-1]).astype(int),bx,by,lab)[2];m=m|m2
    ys,xs=np.nonzero(m);MASKS.append((y0,y1,m));print(lab,(bx,by),'glyph x',xs.min()+bx+2,xs.max()+bx+2,'y',ys.min()+y0,ys.max()+y0,m.sum())
COL=(170,92,62)
def labels(img):
    A=np.array(img).astype(int)
    for (bx,by,lab),(y0,y1,m) in zip(BARS,MASKS):
        from scipy.ndimage import binary_dilation
        md=binary_dilation(m,iterations=1)
        r=A[y0:y1,bx+2:bx+40]
        for yy in range(r.shape[0]):
            row=r[yy];keep=~md[yy]
            if md[yy].any():
                bg=np.median(row[keep][-12:],0) if keep.sum()>=4 else np.median(row,0)
                row[md[yy]]=bg
        A[y0:y1,bx+2:bx+40]=r
    o=Image.fromarray(A.astype('uint8'));D=ImageDraw.Draw(o)
    for (bx,by,lab),(y0,y1,m) in zip(BARS,MASKS):
        ys,xs=np.nonzero(m);gx=bx+13;gy0=ys.min()+y0;gy1=ys.max()+y0
        bb=F7.getbbox(lab);D.text((gx-bb[0],(gy0+gy1)/2-(bb[1]+bb[3])/2),lab,font=F7,fill=COL)
    return o
out=[labels(sub(f)) for f in frames]
out[0].save('/home/claude/sm/S-minor.webp',save_all=True,append_images=out[1:],duration=durs,loop=1,quality=92,method=6,lossless=False)
for i in [0,20,50,103]:out[i].save(f'n{i}.png')
