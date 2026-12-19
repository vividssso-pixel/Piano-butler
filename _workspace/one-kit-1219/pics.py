# every picture in img/sheets that shows a one-page sheet: matched by looking (old picture against the old PDF drawn at the same size), then cut from the new PDF
import pymupdf,json,glob,os,io,subprocess,shutil,numpy as np
from PIL import Image,JpegImagePlugin
os.makedirs('after/printables/img/sheets',exist_ok=True)
old={}
for f in sorted(glob.glob('after/printables/pdf/sheets/*.pdf')):
    n=os.path.basename(f)[:-4];old[n]='before/printables/pdf/sheets/'+n+'.pdf'
def draw(p,dpi): 
    r=subprocess.run(['pdftoppm','-r',str(dpi),'-png','-singlefile',p],capture_output=True).stdout
    return Image.open(io.BytesIO(r)).convert('L')
cache={(n,d):draw(p,d) for n,p in old.items() for d in (110,73.3)}
un=[];k=0;pairs=[]
for j in sorted(glob.glob('before/printables/img/sheets/*')):
    im=Image.open(j).convert('L');b=os.path.basename(j);best=(99,None)
    for (n,d),q in cache.items():
        if abs(q.size[0]-im.size[0])<=1 and abs(q.size[1]-im.size[1])<=1:
            w,h=min(q.size[0],im.size[0]),min(q.size[1],im.size[1])
            e=np.abs(np.asarray(q.crop((0,0,w,h)),float)-np.asarray(im.crop((0,0,w,h)),float)).mean()
            if e<best[0]: best=(e,(n,d))
    if best[0]>3.3: un.append((b,round(best[0],1)));continue
    n,d=best[1];o='after/printables/img/sheets/'+b;src=Image.open(j)
    r=subprocess.run(['pdftoppm','-r',str(d),'-png','-singlefile',f'after/printables/pdf/sheets/{n}.pdf'],capture_output=True).stdout
    new=Image.open(io.BytesIO(r)).convert('RGB');W,H=src.size;u=d/72
    box=(int(W/2-15*u),int(H-30.5*u),int(W/2+15*u)+1,int(H-8*u))   # the plaque's place only; the rest of the picture stays
    out=src.convert('RGB');out.paste(new.crop(box),box[:2])
    out.save(o,optimize=True,quality=90 if not getattr(src,'quantization',None) else 75,qtables=src.quantization,subsampling=JpegImagePlugin.get_sampling(src))
    A=np.asarray(Image.open(o).convert('L'),float);B=np.asarray(src.convert('L'),float);D=np.abs(A-B)>25;ys,xs=np.where(D)
    assert len(ys) and ys.min()>=box[1]-9 and xs.min()>=box[0]-9 and xs.max()<=box[2]+9,(b,xs.min(),ys.min(),xs.max(),box)
    assert A.shape==B.shape
    pairs.append((b,n));k+=1
print('pictures redone',k);[print('not matched',u) for u in un]

json.dump(pairs,open('pairs.json','w'),indent=0)
