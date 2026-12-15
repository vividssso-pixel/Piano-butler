from PIL import Image
import numpy as np, glob, json, os
ROT={'chopin-1':-0.1,'chopin-2':0.4}
def load(k):
    im=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','score-pages',k+'.png'))
    if k in ROT: im=im.rotate(ROT[k],resample=Image.BICUBIC,fillcolor=255)
    return im
def runs(k, minlen=95):
    a=np.asarray(load(k))<150
    d=a.copy(); d[:,1:]|=a[:,:-1]; d[:,:-1]|=a[:,1:]   # tolerate 1px skew
    H,W=a.shape; out=[]
    for x in range(W):
        col=d[:,x]; y=0
        while y<H:
            if col[y]:
                y0=y
                while y<H and col[y]: y+=1
                if y-y0>=minlen: out.append((x,y0,y))
            else: y+=1
    return out
def group(rs):
    # cluster by (y0,y1) bands and adjacent x
    systems=[]
    for x,y0,y1 in rs:
        for s in systems:
            if abs(s['y0']-y0)<25 and abs(s['y1']-y1)<25: s['xs'].append(x); break
        else: systems.append({'y0':y0,'y1':y1,'xs':[x]})
    res=[]
    for s in sorted(systems,key=lambda s:s['y0']):
        xs=sorted(s['xs']); g=[]
        for x in xs:
            if g and x-g[-1][-1]<=3: g[-1].append(x)
            else: g.append([x])
        res.append({'y0':s['y0'],'y1':s['y1'],'bl':[round((q[0]+q[-1])/2) for q in g],'w':[len(q) for q in g]})
    return res
if __name__=='__main__':
    allr={}
    for k in ['bach-1','bach-2','bach-3','mozart-1','mozart-2','chopin-1','chopin-2']:
        r=group(runs(k)); allr[k]=r
        print(k)
        for s in r: print('  ',s['y0'],s['y1'],s['bl'],s['w'])
    json.dump(allr,open('/home/claude/pa/bars-raw.json','w'))
