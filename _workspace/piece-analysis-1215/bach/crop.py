# crop.py BAR [scale] [part: full|a|b] -> zoom/bNN.png ; crops a bar of the scan (with clefs margin), enlarged
import sys
sys.path.insert(0,'/home/claude/pa/site/_workspace/piece-analysis-1215')
from scores import BACH
from PIL import Image
P='/home/claude/pa/site/_workspace/piece-analysis-1215'
bar=int(sys.argv[1]); sc=float(sys.argv[2]) if len(sys.argv)>2 else 2.0
part=sys.argv[3] if len(sys.argv)>3 else 'full'
for s in BACH['systems']:
    if bar in s['bars']:
        i=s['bars'].index(bar); im=Image.open(f"{P}/score-pages/bach-{s['page']+1}.png").convert('L')
        x0,x1=s['xs'][i]-8,s['xs'][i+1]+8
        if i==0: x0=60
        if part!='full':
            m=(x0+x1)//2
            x0,x1=(x0,m+20) if part=='a' else (m-20,x1)
        c=im.crop((x0,s['y0']-50,x1,s['y1']+45)); c=c.resize((int(c.width*sc),int(c.height*sc)),Image.LANCZOS)
        out=f"{P}/bach/zoom/b{bar:02d}{'' if part=='full' else part}.png"; c.save(out); print(out, c.size)
