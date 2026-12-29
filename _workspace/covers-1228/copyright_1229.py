"""The one copyright line (her 18 Dec 2026) on every PDF that missed it (her 29 Dec 22:45: 'the free Scales has no copyright line').
Every inside page of the Scales and Chords books and their back cover; the reference sheets and checklists, in an empty strip at the foot.
Safe to repeat: a page that has the line is left alone. Run it after free_1229.py and after any rebuild of a sheet.   python3 copyright_1229.py [--go]"""
import io,os,re,subprocess,sys,glob,tempfile
import pikepdf; from PIL import Image
from reportlab.pdfgen import canvas
from covers import pdfmetrics, SOFT
T='© 2026 Piano Butler. All rights reserved.'; go='--go' in sys.argv; P='../../printables/pdf/'
def has(f,i): return '©' in subprocess.run(['pdftotext','-f',str(i),'-l',str(i),f,'-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True).stdout
def stamp(w,h,x,y,z,mode):
    b=io.BytesIO(); c=canvas.Canvas(b,pagesize=(w,h)); c.setFont('R',z); c.setFillColor(SOFT); (c.drawRightString if mode=='r' else c.drawCentredString)(x,h-y,T); c.save(); b.seek(0); return pikepdf.open(b)
def ink(f,i,w,h):   # rows and columns at 1 px a point, darkest value
    d=tempfile.mkdtemp(); subprocess.run(['pdftoppm','-r','144','-f',str(i),'-l',str(i),'-gray',f,d+'/p'],check=True,stderr=subprocess.DEVNULL); return Image.open(glob.glob(d+'/*')[0])
def clear(im,x0,y0,x1,y1): return im.crop([int(v*2) for v in (x0,y0,x1,y1)]).getextrema()[0]>=250
def run(f,book=False,back=True):
    d=pikepdf.open(f,allow_overwriting_input=True); n=len(d.pages); rep=[]
    for i,p in enumerate(d.pages,1):
        x0,y0,w,h=map(float,p.mediabox)
        if has(f,i) or (book and i==1): continue
        if book and i==n:
            if not back: continue
            w2,h2=w,h; s=stamp(w,h,w/2,470,7,'c'); at=('back',470)
        else:
            im=ink(f,i,w,h); at=None   # books: beside the page number; sheets: on the 'Free at' line, left of the QR code
            for z in (6.6,6.2,5.8):
                L=pdfmetrics.stringWidth(T,'R',z)
                for y,R in ([(815.5,553)] if book else [(809.3,511),(815.5,515)]):
                    if not at and clear(im,R-L-5,y-z-1,R+3,y+2.5): at=('r',y,R,z)
            if not at: rep.append((i,'NO ROOM')); continue
            s=stamp(w,h,at[2],at[1],at[3],'r')
        if book and i==2:   # her name once, inside the book (D22, 11 Dec 2026)
            b=io.BytesIO(); c=canvas.Canvas(b,pagesize=(w,h)); c.setFont('R',6.6); c.setFillColor(SOFT); assert clear(im,40,807,180,818); c.drawString(42,h-815.5,'Written by Clara Sohyun Park'); c.save(); b.seek(0)
            by=pikepdf.open(b); p.add_overlay(by.pages[0],pikepdf.Rectangle(x0,y0,x0+w,y0+h))
        p.add_overlay(s.pages[0],pikepdf.Rectangle(x0,y0,x0+w,y0+h)); rep.append((i,)+tuple(round(v,1) if isinstance(v,float) else v for v in at))
    if go and any('NO ROOM' not in r for r in rep):
        d.save(f+'.tmp'); d.close(); os.replace(f+'.tmp',f); assert len(pikepdf.open(f).pages)==n
    print(os.path.basename(f),n,rep if len(rep)<3 else (rep[0],'…',rep[-1],len(rep)),[r for r in rep if 'NO ROOM' in r] or '')
if __name__=='__main__':
    B=[P+x+'.pdf' for x in ('scales','scales-major','scales-minor','chords')]+[x for x in ('../scales-new-1229/Scales Major.pdf','../scales-new-1229/Scales Minor.pdf') if os.path.exists(x)]
    for f in B: run(f,True)
    for f in sorted(glob.glob(P+'sheets/*.pdf')): run(f)
