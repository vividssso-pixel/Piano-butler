import json,sys,numpy as np
from PIL import Image
S=['burgmuller-arabesque-op100-2','beethoven-fur-elise','mozart-minuet-f-major-k2','mozart-rondo-sonata-c-major-k545','debussy-clair-de-lune']
def staves(a):
    h,w=a.shape; d=a[:, int(w*.1):int(w*.95)]<TH
    f=d.mean(1); f=np.maximum(f,np.maximum(np.roll(f,1),np.roll(f,-1)))
    best=None
    for sp10 in range(150,420,2):
        sp=sp10/10; off=[int(round(k*sp)) for k in range(5)]; n=h-off[4]-2
        if n<10: continue
        sc=sum(f[o:o+n] for o in off)-.8*sum(f[int(round((k+.5)*sp)):int(round((k+.5)*sp))+n] for k in range(4))
        y=int(sc.argmax()); v=sc[y]; m=sc.copy(); m[max(0,y-int(5.2*sp)):y+int(5.2*sp)]=-9; y2=int(m.argmax()); t=min(v,m[y2])*2+v+m[y2]
        if best is None or t>best[0]: best=(t,sp,*sorted((y,y2)),m[y2],v)
    t,sp,y,y2,v2,v=best
    if min(v,v2)<1.6: return None
    return y,y+4*sp,y2,y2+4*sp
TH=150
res={}
for w in (1280,390):
  for s in S:
    L=json.load(open(f'p4/{s}-{w}.json')); tot=[0,0,0,0]; bad={};skip=0; gaps=[]
    for l in L:
        a=np.array(Image.open(l['img']).convert('L')).astype(int); TH=195 if 'clair' in s or 'rondo' in s else 150; g=staves(a)
        if g is None: 
            skip+=len(l['cells']); continue
        y0,y1=int(g[1])+4,int(g[2])-4; gaps.append((y1-y0)/3); band=a[y0:y1]<TH
        # bar lines: columns dark through the whole gap
        col=band.mean(0)>.97; band=band.copy(); 
        for x in np.where(col)[0]: band[:,max(0,x-1):x+2]=False
        W=a.shape[1]; my=(y1-y0)//2
        for bar,b,lf,wd in l['cells']:
            x0=lf/100*W; x1=(lf+wd)/100*W; c=(x0+x1)/2
            tot[0]+=1
            whole=band[:,int(max(0,x0)):int(min(W,x1))]
            if whole.sum()<30: tot[1]+=1
            def box(bw,bh):
                return band[max(0,my-int(bh*1.5)):my+int(bh*1.5), int(max(0,c-bw*1.5)):int(min(W,c+bw*1.5))]
            # current label 24x22 ; small label 14x14
            if box(24,22).sum()<12 and (y1-y0)/3>=20: tot[2]+=1
            if box(14,14).sum()<12: tot[3]+=1
            else: bad.setdefault(str(bar),set()).add(b)
    n=tot[0] or 1
    print(w,s[:22],'beats',tot[0],'unread',skip,'gap px %.0f-%.0f'%(min(gaps or[0]),max(gaps or[0])),'| gap empty %d%%'%(100*tot[1]/n),'label 24x22 free %d%%'%(100*tot[2]/n),'small 14x14 free %d%%'%(100*tot[3]/n),'bars with a clash',len(bad),'of',len({str(c[0]) for l in L for c in l['cells']}))
    res[f'{s}-{w}']=bad
    if w==1280: print('   ',' '.join(sorted(bad,key=lambda x:(len(x),x))))
