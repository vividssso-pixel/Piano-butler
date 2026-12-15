import sys, subprocess
from PIL import Image
# args: out then groups of k,x0,y0,x1,y1,scale
out=sys.argv[1]; specs=sys.argv[2:]; ims=[]
for i,s in enumerate(specs):
    k,x0,y0,x1,y1,sc=s.split(',')
    p=f'/tmp/m{i}.png'; subprocess.run(['python3',__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'grid.py'),k,x0,y0,x1,y1,sc,p],check=True); ims.append(Image.open(p))
W=max(i.width for i in ims); H=sum(i.height+12 for i in ims)
c=Image.new('RGB',(W,H),'white'); y=0
for i in ims: c.paste(i,(0,y)); y+=i.height+12
c.save(out)
