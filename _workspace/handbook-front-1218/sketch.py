import pymupdf as fitz
from fontTools.ttLib import TTFont
F='node_modules/@fontsource/'
for n,s in (('ar','atkinson-hyperlegible/files/atkinson-hyperlegible-latin-400-normal'),('ab','atkinson-hyperlegible/files/atkinson-hyperlegible-latin-700-normal'),('pb','playfair-display/files/playfair-display-latin-700-normal'),('fg','figtree/files/figtree-latin-400-normal')):
    f=TTFont(F+s+'.woff2'); f.flavor=None; f.save(n+'.ttf')
navy=(0x26/255,0x29/255,0x6b/255); cor=(0xe4/255,0x57/255,0x2e/255); gr=(0x6d/255,0x6f/255,0x9c/255); line=(.82,.82,.88)
fonts={n:fitz.Font(fontfile=n+'.ttf') for n in('ar','ab','pb','fg')}
s=fitz.open('hb.pdf'); d=fitz.open()
d.insert_pdf(s,from_page=0,to_page=0)
d.new_page(width=s[1].rect.width,height=s[1].rect.height)
d.insert_pdf(s,from_page=4,to_page=5); d.insert_pdf(s,from_page=16,to_page=16)
def tx(p,x,y,t,f='ar',sz=10.5,c=navy,sp=0,center=False):
    # plain zero from Figtree, as the book prints it
    w=sum((fonts['fg'] if ch=='0' else fonts[f]).text_length(ch,sz)+sp for ch in t)-sp
    if center: x-=w/2
    for ch in t:
        g='fg' if ch=='0' else f
        p.insert_text((x,y),ch,fontname=g,fontfile=g+'.ttf',fontsize=sz,color=c); x+=fonts[g].text_length(ch,sz)+sp
    return x
def wipe(p,r):
    p.add_redact_annot(fitz.Rect(r),fill=(1,1,1)); p.apply_redactions(images=0,graphics=0)
W=s[1].rect.width
# page ii
p=d[1]
y=150
for t,w in (('This book belongs to',300),('My teacher',300),('I started on',150)):
    tx(p,140,y,t,'pb',14); p.draw_line((140,y+36),(140+w,y+36),color=line,width=.8); y+=80
tx(p,140,690,'The Piano Butler Handbook','ab',10.5); tx(p,140,706,'First edition, 2026',sz=10.5)
tx(p,140,726,'© 2026 Piano Butler. All rights reserved.',sz=10.5)
tx(p,140,746,'Independent: not affiliated with any examination board.',sz=9.2,c=gr)
def folio(p,old,new):
    for r in p.search_for(old):
        if r.y0>790: wipe(p,r+(-2,0,2,0))
    tx(p,W/2,817,new,'ab',9.8,center=True)
folio(d[2],'5','iii'); folio(d[3],'6','iv'); tx(p,W/2,817,'ii','ab',9.8,center=True)
c=d[2]
for r in c.search_for('17'):
    if r.y0<200: y17,x1=r.y1,r.x1; wipe(c,r)
w=fonts['ar'].text_length('v',9.8); tx(c,x1-w,y17-2.6,'v',sz=9.8)
# page v: today's p. 17, its empty part filled, nothing above it changed
p=d[4]
for r in p.search_for('17'):
    if r.y0>790: wipe(p,r+(-2,0,2,0))
tx(p,W/2,817,'v','ab',9.8,center=True)
y=606
tx(p,44,y,'Where to start','ab',12.6); p.draw_line((44,y+6),(551,y+6),color=navy,width=.8)
for a,b in (('New to the piano','Posture and hand shape, p. 18, then Part I'),('Coming back after years','the Remember box of each chapter; stop where it stops making sense'),('Stuck on a sign or a word','the Glossary, p. 141, or the Index, p. 144')):
    y+=20; tx(p,44,y,a,'ab',10.5); tx(p,190,y,b,sz=10.5)
    if a[0]!='S': p.draw_line((44,y+6),(551,y+6),color=line,width=.5)
d.subset_fonts(); d.save('front-sketch.pdf',garbage=4,deflate=True)
import subprocess
from PIL import Image
subprocess.run('rm -f o-*.png; pdftoppm -r 110 -png front-sketch.pdf o',shell=True)
ims=[Image.open(f'o-{i}.png') for i in range(1,6)]; w,h=ims[0].size
S=Image.new('RGB',(5*w+60,h+20),'#8f90a8')
for i,m in enumerate(ims): S.paste(m,(10+i*(w+10),10))
S.save('01-the-five-pages.png')
for i in (25,30,34,49,79):
    print(i,[l for l in s[i-1].get_text().splitlines() if any(k in l for k in('QUEEN','KING','DOORK','GUEST','STATIONM','Queen','King','Guest','Station','Doork'))][:4])
