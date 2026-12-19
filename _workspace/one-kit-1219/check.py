import pymupdf,glob,os,numpy as np,collections
def px(f,dpi=144):
    p=pymupdf.open(f)[0].get_pixmap(dpi=dpi); return np.frombuffer(p.samples,np.uint8).reshape(p.h,p.w,p.n).astype(int)
bad=0;tot=0
for f in sorted(glob.glob('after/printables/pdf/sheets/*.pdf')):
    n=os.path.basename(f);b='before/printables/pdf/sheets/'+n
    A,B=px(f),px(b);D=np.abs(A-B).max(2)>0;ys,xs=np.where(D);pb=pymupdf.open(b)[0];pa=pymupdf.open(f)[0];H=pb.rect.height;W=pb.rect.width;k=72/144
    box=(xs.min()*k,ys.min()*k,xs.max()*k,ys.max()*k)
    wb=collections.Counter(w[4] for w in pb.get_text('words'));wa=collections.Counter(w[4] for w in pa.get_text('words'))
    # the band is now periodic: middle equals a stretch one period away
    ok=A.shape==B.shape and box[0]>W/2-14 and box[2]<W/2+14 and box[1]>H-30 and wb-wa==collections.Counter({'1':1}) and not wa-wb and [l.get('uri') for l in pa.get_links()]==[l.get('uri') for l in pb.get_links()] and len(pymupdf.open(f))==1
    tot+=1
    if not ok: bad+=1;print('BAD',n,box,wb-wa,wa-wb)
print(tot,'sheets, bad',bad)
