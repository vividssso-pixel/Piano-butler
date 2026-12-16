import sys, numpy as np
sys.path.insert(0,'/home/claude/pa/site/_workspace/piece-analysis-1215')
from scores import BACH as MOZART
from PIL import Image
from scipy import ndimage as nd
IM=[np.array(Image.open(f'/home/claude/pa/site/_workspace/piece-analysis-1215/score-pages/bach-{i}.png').convert('L')) for i in (1,2,3)]
def sys_lines(sy, x0, x1):
    a=IM[sy['page']]; ylo=sy['y0']-30; yhi=sy['y1']+30
    seg=a[ylo:yhi, x0:x1]<150; r=seg.mean(1)
    out=[]
    for thr in (0.6,0.5,0.4,0.3):
        cand=[i for i in range(len(r)) if r[i]>thr]
        g=[]
        for c in cand:
            if g and c-g[-1][-1]<=2: g[-1].append(c)
            else: g.append([c])
        ys=[ylo+np.mean(x) for x in g]
        mid=(sy['y0']+sy['y1'])/2
        res=[]
        for half in ([y for y in ys if y<mid],[y for y in ys if y>=mid]):
            best=None
            for i in range(len(half)-4):
                f=half[i:i+5]; d=np.diff(f)
                if d.min()>6 and d.max()<11 and d.max()-d.min()<2.6: best=f; break
            res.append(best)
        if res[0] is not None and res[1] is not None: return list(res[0])+list(res[1])
    return []
STEPN='CDEFGAB'
def nm(step): return STEPN[step%7]+str(step//7)
def analyse(bar, verbose=False):
    res=[]
    for sy in MOZART['systems']:
        if bar not in sy['bars']: continue
        a=IM[sy['page']]; i=sy['bars'].index(bar); x0=sy['xs'][i]+2; x1=sy['xs'][i+1]-2
        ys=sys_lines(sy, x0, x1)
        ys2=ys if len(ys)==10 else sys_lines(sy, sy['xs'][0]+5, sy['xs'][-1]-5)
        if len(ys2)!=10:
            for w0 in range(sy['xs'][0]+5, sy['xs'][-1]-150, 100):
                ys2=sys_lines(sy, w0, w0+150)
                if len(ys2)==10: break
        if len(ys2)!=10: res.append(('lines?',[round(y) for y in ys],[round(y) for y in ys2])); 
        if len(ys2)<10: continue
        T=ys2[:5]; B=ys2[-5:]; sp=(np.mean(np.diff(T))+np.mean(np.diff(B)))/2
        ylo=int(T[0]-6*sp); yhi=int(B[4]+6*sp)
        b=a[ylo:yhi, x0:x1]<140
        st=np.ones((max(3,int(sp*0.6)),max(3,int(sp*0.75))),bool)
        op=nd.binary_opening(b,structure=st)
        lab,n=nd.label(op)
        for o in nd.find_objects(lab):
            h=o[0].stop-o[0].start; w=o[1].stop-o[1].start
            if w>sp*1.6 or w<sp*0.8 or h<sp*0.6: continue
            cy=(o[0].start+o[0].stop)/2+ylo; cx=(o[1].start+o[1].stop)/2+x0
            k=max(1,round(h/(sp*0.9)))  # stacked heads
            for j in range(k):
                y=(o[0].start+ (j+0.5)*h/k)+ylo
                dT=abs(y-np.mean(T)); dB=abs(y-np.mean(B))
                if dT<dB: pos=(T[4]-y)/(sp/2); step=round(pos)+2+28  # E4 bottom line: E4 = step 2+28
                else: pos=(B[4]-y)/(sp/2); step=round(pos)+4+14  # G2 bottom line
                res.append(('R' if dT<dB else 'L', int(cx), nm(step), round(pos,1)))
    return res
if __name__=='__main__':
    for b in [int(x) for x in sys.argv[1].split(',')]:
        r=analyse(b)
        R=sorted([x for x in r if x[0]=='R'],key=lambda t:(t[1],-t[3])); L=sorted([x for x in r if x[0]=='L'],key=lambda t:(t[1],-t[3]))
        print(f'bar {b:2d} R:', ' '.join(f'{x[1]}:{x[2]}' for x in R)); print(f'       L:', ' '.join(f'{x[1]}:{x[2]}' for x in L))
        for x in r:
            if x[0]=='lines?': print('   ',x)
