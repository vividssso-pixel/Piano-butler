# uz.py SYS BAR x_from x_to y_from y_to  (x relative to bar start, y relative to y0) scale 8
import sys; sys.path.insert(0,'..')
from scores import CHOPIN
from PIL import Image
n,bar,xa,xb,ya,yb=map(int,sys.argv[1:7]); sy=CHOPIN['systems'][n]
im=Image.open(f"../score-pages/{CHOPIN['pages'][sy['page']]}.png").convert('L')
x0=sy['xs'][sy['bars'].index(bar)]
c=im.crop((x0+xa,sy['y0']+ya,x0+xb,sy['y0']+yb)); c=c.resize((c.width*8,c.height*8),Image.NEAREST); c.save(f'crops/uz{bar}.png'); print(c.size)
