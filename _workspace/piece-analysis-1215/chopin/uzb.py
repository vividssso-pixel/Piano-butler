# uzb.py SYS BAR part(t|b) frac0 frac1 -> crops/uzb{bar}.png : a slice of the bar (fractions of its width), 7x nearest
import sys; sys.path.insert(0,'..')
from scores import CHOPIN
from PIL import Image
n,bar=int(sys.argv[1]),int(sys.argv[2]); part=sys.argv[3]; f0,f1=float(sys.argv[4]),float(sys.argv[5])
sy=CHOPIN['systems'][n]; im=Image.open(f"../score-pages/{CHOPIN['pages'][sy['page']]}.png").convert('L')
i=sy['bars'].index(bar); xa,xb=sy['xs'][i],sy['xs'][i+1]; w=xb-xa
ya,yb=((sy['y0']-30,sy['y0']+55) if part=='t' else (sy['y1']-80,sy['y1']+10))
c=im.crop((int(xa+f0*w),ya,int(xa+f1*w),yb)); c=c.resize((c.width*7,c.height*7),Image.NEAREST); c.save(f'crops/uzb{bar}{part}.png'); print(c.size)
