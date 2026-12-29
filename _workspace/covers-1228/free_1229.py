"""The free books' covers (her 29 Dec 2026 18:52-18:55): white, the Note Writer's layout, one frame line, the site's name at the foot. Page 1, and the back cover of Scales and Chords.  python3 free_1229.py [--go]"""
import sys, os, pikepdf
from covers import cover, back, W, H
R='../../'; P=R+'printables/pdf/'; go='--go' in sys.argv
D=('Practice Diary','12 weeks  ·  Plan it, play it, tick it off')
B=[('scales-major.pdf','Scales','Major  ·  Five fingers, chromatic, all 12 majors'),('scales-minor.pdf','Scales','Minor  ·  Natural, harmonic, melodic, all 12 minors'),('scales.pdf','Scales','Major and minor  ·  All 12 majors, all 12 minors'),('chords.pdf','Chords','A chord on every note  ·  Thirds, triads, sevenths'),('practice-diary.pdf',)+D]
def put(src,new,dst,half=False):
    d=pikepdf.open(src); c=pikepdf.open(new); n=len(d.pages); p=d.pages[0]
    if half:   # an A4 sheet folded: the cover is its right half
        x0,y0,x1,y1=map(float,p.mediabox); p.add_overlay(d.copy_foreign(c.pages[0]) if False else c.pages[0], pikepdf.Rectangle((x0+x1)/2,y0,x1,y1))
    else:
        q=d.copy_foreign(c.pages[0].obj)
        for k in ('/Contents','/Resources','/MediaBox'): p.obj[k]=q[k]
        for k in ('/Annots','/StructParents','/CropBox','/Rotate','/Group'):
            if k in p.obj: del p.obj[k]
    if 'scales' in src or 'chords' in src:   # their back cover was cream with two lines
        z=pikepdf.open(back()); e=d.pages[-1]; q=d.copy_foreign(z.pages[0].obj); assert 'Annots' not in e
        for k in ('/Contents','/Resources','/MediaBox'): e.obj[k]=q[k]
    d.remove_unreferenced_resources(); d.save(dst+'.tmp'); d.close(); os.replace(dst+'.tmp',dst); assert len(pikepdf.open(dst).pages)==n; print(dst,n)
out='' if go else '../rhythm-writer-1229/cv/new/'
if out: os.makedirs(out,exist_ok=True)
for f,t,l in B: put(P+f,cover(t,[l],'white'),(P if go else out)+f)
put(P+'practice-diary-booklet.pdf',cover(D[0],[D[1]],'white'),(P if go else out)+'practice-diary-booklet.pdf',True)
