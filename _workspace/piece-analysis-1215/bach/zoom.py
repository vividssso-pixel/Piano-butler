# zoom.py BAR [f0 f1] [scale] -> bach/zoom/zBAR_f0.png : crop of the bar (fraction f0..f1 of its width), enlarged,
# with a pitch ruler: faint guide lines at ledger positions and pitch labels at the left edge.
import sys, numpy as np
P='/home/claude/pa/site/_workspace/piece-analysis-1215'
sys.path.insert(0,P)
from scores import BACH
from PIL import Image, ImageDraw, ImageFont
import os; CLEF2=os.environ.get("CLEF2","b")
bar=int(sys.argv[1]); f0=float(sys.argv[2]) if len(sys.argv)>2 else 0; f1=float(sys.argv[3]) if len(sys.argv)>3 else 1
sc=float(sys.argv[4]) if len(sys.argv)>4 else 3
def lines(a, sy, x0, x1):
    ylo=sy['y0']-30; yhi=sy['y1']+30
    r=(a[ylo:yhi,x0:x1]<150).mean(1)
    for thr in (0.6,0.5,0.4,0.3):
        g=[]
        for c in [i for i in range(len(r)) if r[i]>thr]:
            if g and c-g[-1][-1]<=2: g[-1].append(c)
            else: g.append([c])
        ys=[ylo+np.mean(x) for x in g]; mid=(sy['y0']+sy['y1'])/2; res=[]
        for half in ([y for y in ys if y<mid],[y for y in ys if y>=mid]):
            best=None
            for i in range(len(half)-4):
                f=half[i:i+5]; d=np.diff(f)
                if d.min()>6 and d.max()<12 and d.max()-d.min()<2.6: best=f; break
            res.append(best)
        if res[0] is not None and res[1] is not None: return list(res[0])+list(res[1])
    return None
for sy in BACH['systems']:
    if bar not in sy['bars']: continue
    im=Image.open(f"{P}/score-pages/bach-{sy['page']+1}.png").convert('L'); a=np.array(im)
    i=sy['bars'].index(bar); bx0,bx1=sy['xs'][i],sy['xs'][i+1]
    ys=None
    for w in range(sy['xs'][0]+5, sy['xs'][-1]-120, 60):
        ys=lines(a,sy,w,w+120)
        if ys: break
    T=ys[:5]; B=ys[5:]; spT=np.mean(np.diff(T))/2; spB=np.mean(np.diff(B))/2
    x0=int(bx0+(bx1-bx0)*f0)-6; x1=int(bx0+(bx1-bx0)*f1)+6
    ytop=int(T[0]-7*spT); ybot=int(B[4]+7*spB)
    c=im.crop((x0,ytop,x1,ybot)).convert('RGB'); c=c.resize((int(c.width*sc),int(c.height*sc)),Image.LANCZOS)
    L=60; out=Image.new('RGB',(c.width+L,c.height),'white'); out.paste(c,(L,0)); d=ImageDraw.Draw(out)
    try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',int(5*sc))
    except: font=ImageFont.load_default()
    N='CDEFGAB'
    def lab(step):
        return N[step%7]+str(step//7)
    # treble: bottom line E4 = step 4*7+2=30; bass: bottom line G2 = 2*7+4=18
    for (bot,sp,base) in ((T[4],spT,30),(B[4],spB,(30 if CLEF2=="t" else 18))):
        for k in range(-8,17):
            y=(bot-k*sp-ytop)*sc; st=base+k
            if y<0 or y>out.height: continue
            col=(255,0,0) if (k%2==0 and (k<0 or k>8)) else (0,0,255)
            if k%2==0 and (k<0 or k>8):
                for xx in range(L,out.width,8): d.line([(xx,y),(xx+3,y)],fill=(255,150,150))
            d.text((2 if k%2==0 else 30,y-3*sc),lab(st),fill=col,font=font)
    fn=f"{P}/bach/zoom/z{bar:02d}_{int(f0*100):02d}.png"; out.save(fn); print(fn,out.size)
