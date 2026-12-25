# a contact sheet of stills:  python3 sheet.py <dir> <out.png> [cols] [tile width] [crop height as a part of the width]
import sys,glob,os
from PIL import Image, ImageDraw
d,out=sys.argv[1],sys.argv[2]; cols=int(sys.argv[3]) if len(sys.argv)>3 else 4; w=int(sys.argv[4]) if len(sys.argv)>4 else 390; ch=float(sys.argv[5]) if len(sys.argv)>5 else 0
fs=sorted(glob.glob(d+'/*.png'),key=lambda f:[float(x) for x in os.path.basename(f)[:-4].split('-')[:2]] if os.path.basename(f)[0].isdigit() and os.path.basename(f)[1]=='-' else [0,0])
ims=[Image.open(f).convert('RGB') for f in fs]
if ch: ims=[im.crop((0,0,im.width,min(im.height,int(im.width*ch)))) for im in ims]
hs=[int(im.height*w/im.width) for im in ims]; h=max(hs); rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*(w+8),rows*(h+20)),'white'); dr=ImageDraw.Draw(S)
for i,(f,im) in enumerate(zip(fs,ims)):
    x=(i%cols)*(w+8); y=(i//cols)*(h+20); S.paste(im.resize((w,int(im.height*w/im.width))),(x,y+16)); dr.text((x+4,y+2),os.path.basename(f)[:-4],fill=(200,0,0))
S.save(out); print(out,S.size,len(fs))
