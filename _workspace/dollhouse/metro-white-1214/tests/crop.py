import sys
from PIL import Image
# rule read off 462b948's picture: the watch centred left-right, the panel's top 10 px and the three menus' foot 442 px from the top; 600 x 450
src, out = sys.argv[1], sys.argv[2]
cx, ringW, cardTop = 639.99998, 300.1584777832031, 206.859375   # css px, from pic.js at 1280 (same for both builds)
s = 432/(791.3125 - cardTop); w = 600/s; h = 450/s; left = cx - w/2; top = cardTop - 10/s
im = Image.open(src).convert('RGB').crop(tuple(round(v*3) for v in (left, top, left+w, top+h))).resize((600,450), Image.LANCZOS)
im.save(out, quality=88, optimize=True, progressive=False)
print(out, im.size)
