from PIL import Image, ImageDraw, ImageFont
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
NAVY=(38,41,107); CORAL=(228,87,46); BG=(238,238,244)
def tile(path, w, label, sub, col, crop=None):
    im=Image.open(path).convert('RGB')
    if crop: im=im.crop(crop)
    im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
    head=64; t=Image.new('RGB',(w,im.height+head),BG); d=ImageDraw.Draw(t)
    d.text((2,2),label,font=ImageFont.truetype(B,24),fill=col); d.text((2,34),sub,font=ImageFont.truetype(R,15),fill=NAVY)
    t.paste(im,(0,head)); d.rectangle([0,head,w-1,head+im.height-1],outline=(190,190,205)); return t
def row(tiles,out,gap=28,pad=22):
    H=max(t.height for t in tiles); W=sum(t.width for t in tiles)+gap*(len(tiles)-1)+2*pad
    S=Image.new('RGB',(W,H+2*pad),BG); x=pad
    for t in tiles: S.paste(t,(x,pad)); x+=t.width+gap
    S.save(out); print(out,S.size)
s='shots/'; o='out/'
import os; os.makedirs('out',exist_ok=True)
row([tile(s+'B1-first.png',430,'Before','Open the page: no Play button. It is 1.6 screens down.',NAVY),
     tile(s+'A1-first.png',430,'After','Open the page: the screen, with Play, is here.',CORAL)],o+'Lesson-screen-1-first-screen-phone.png')
row([tile(s+'B2-example.png',430,'Before','The Butler asks about a picture. It is above the screen.',NAVY),
     tile(s+'A2-example.png',430,'After','The picture he asks about is on the screen.',CORAL)],o+'Lesson-screen-2-example-phone.png')
row([tile(s+'A3-families.png',380,'After','The keys light up as he names them.',CORAL,(0,0,1170,2050)),
     tile(s+'A4-letters.png',380,'After','The next picture comes by itself.',CORAL,(0,0,1170,2050)),
     tile(s+'m-parts.png',380,'After','The seven parts, behind one tap.',CORAL,(0,0,1170,2050))],o+'Lesson-screen-3-while-listening-phone.png')
row([tile(s+'m-result-3.png',430,'After: under 8','What to hear again, then Go again.',CORAL),
     tile(s+'mp-result-9.png',430,'After: 8 or more','One clear button to the next chapter.',CORAL)],o+'Lesson-screen-4-drill-result-phone.png')
row([tile(s+'B5-laptop.png',760,'Before (laptop)','Play is 2 screens down.',NAVY),
     tile(s+'A5-laptop.png',760,'After (laptop)','Title, screen, words and Play on the first screen.',CORAL)],o+'Lesson-screen-5-laptop.png')
