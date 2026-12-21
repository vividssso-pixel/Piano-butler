# learn-preview/cover/S-major.webp: the old cover kept; only the two label areas taken from the fixed frame 0 (same crop as the old cover, found by search).
import sys, numpy as np
from PIL import Image, ImageSequence
OLD_SRC,NEW_SRC,OLD_COVER,OUT=sys.argv[1:5]
o0=next(ImageSequence.Iterator(Image.open(OLD_SRC))).convert('RGB')
n0=next(ImageSequence.Iterator(Image.open(NEW_SRC))).convert('RGB')
old=np.array(Image.open(OLD_COVER).convert('RGB')).astype(float)
best=None
for w in np.arange(926,939,1.0):
  h=w*261/640
  for x0 in np.arange(38,47,1.0):
    for y0 in np.arange(160,169,1.0):
      c=np.array(o0.resize((640,261),Image.BILINEAR,box=(x0,y0,x0+w,y0+h))).astype(float)
      e=np.abs(c-old).mean()
      if best is None or e<best[0]:best=(e,x0,y0,w,h)
print('crop',best)
e,x0,y0,w,h=best
s=640/w
newc=np.array(n0.resize((640,261),Image.BILINEAR,box=(x0,y0,x0+w,y0+h))).astype(float)
out=old.copy()
for (bx0,by0,bx1,by1) in [(250,406,282,428),(498,280,530,302)]:
    X0=int((bx0-x0)*s)-1;X1=int((bx1-x0)*s)+2;Y0=int((by0-y0)*s)-1;Y1=int((by1-y0)*s)+2
    out[Y0:Y1,X0:X1]=newc[Y0:Y1,X0:X1];print('patched',X0,Y0,X1,Y1)
Image.fromarray(out.clip(0,255).astype('uint8')).save(OUT,quality=85,method=6)
