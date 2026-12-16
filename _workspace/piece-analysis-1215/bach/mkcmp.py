# side-by-side: each system of the BGA scan above our engraving of the same bars -> cmpNN.png
from PIL import Image
import numpy as np, sys, glob
P='/home/claude/pa/site/_workspace/piece-analysis-1215'
sys.path.insert(0,P)
from scores import BACH
systems=[]
for f in sorted(glob.glob(f'{P}/bach/bach-page*.png'), key=lambda s:int(s.split('page')[1][:-4])):
    im=Image.open(f).convert('L'); a=np.array(im)<128; rows=a.mean(1)
    ink=np.where(rows>0.002)[0]; groups=[]; s=ink[0]; prev=ink[0]
    for y in ink[1:]:
        if y-prev>60: groups.append((s,prev)); s=y
        prev=y
    groups.append((s,prev))
    for g in groups:
        if g[1]-g[0]>100: systems.append(im.crop((0,max(0,g[0]-5),im.width,g[1]+5)))
assert len(systems)==20, len(systems)
scan=[Image.open(f'{P}/score-pages/bach-{i}.png').convert('L') for i in (1,2,3)]
for n,sy in enumerate(BACH['systems']):
    sc=scan[sy['page']].crop((60,sy['y0']-55,1228,sy['y1']+50))
    ours=systems[n]; ours=ours.resize((sc.width, int(ours.height*sc.width/ours.width)))
    out=Image.new('L',(sc.width, sc.height+ours.height+10),255); out.paste(sc,(0,0)); out.paste(ours,(0,sc.height+10))
    out.save(f'{P}/bach/cmp{n:02d}.png')
print('ok')
