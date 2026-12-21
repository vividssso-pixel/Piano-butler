import json,sys,numpy as np
from PIL import Image,ImageDraw
import importlib.util
spec=importlib.util.spec_from_file_location('m','measure.py')
src=open('measure.py').read().split('TH=150\nres={}')[0]
ns={};exec(src,ns);ns['TH']=150
s,w,idx=sys.argv[1],int(sys.argv[2]),[int(x) for x in sys.argv[3].split(',')]
L=json.load(open(f'p4/{s}-{w}.json'))
for i in idx:
  l=L[i];im=Image.open(l['img']).convert('RGB');a=np.array(im.convert('L')).astype(int)
  g=ns['staves'](a);y0,y1=int(g[1])+4,int(g[2])-4;my=(y1-y0)//2;W=a.shape[1];band=a[y0:y1]<150
  d=ImageDraw.Draw(im)
  for bar,b,lf,wd in l['cells']:
    c=(lf+wd/2)/100*W;bw=bh=14
    box=band[max(0,my-int(bh*1.5)):my+int(bh*1.5),int(max(0,c-bw*1.5)):int(min(W,c+bw*1.5))]
    col=(0,170,0) if box.sum()<12 else (230,0,0)
    d.rectangle([c-bw*1.5,y0+my-bh*1.5,c+bw*1.5,y0+my+bh*1.5],outline=col,width=4)
  im.save(f'chk-{s[:6]}-{w}-{i}.png')
