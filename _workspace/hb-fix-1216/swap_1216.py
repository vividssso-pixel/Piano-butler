# 16 Dec 2026: swap the changed Handbook and Workbook pages into the shelf PDFs and the January bundles,
# only where the page there is the old page (same text, same picture at 40 dpi).
import pymupdf as fitz, glob, os
W=fitz.open('Books - latest/2 Workbook/The Piano Butler Workbook (whole).pdf')
H=fitz.open('Books - latest/1 Handbook/The Piano Butler Handbook (whole).pdf')
HN=fitz.open('/home/claude/hw/hb-new.pdf')
def num(p):
    t=[x.strip() for x in p.get_text().split('\n') if x.strip()]
    return next((int(x) for x in reversed(t) if x.isdigit()),None)
NEWW={}
for part in 'expression chords shape harmony'.split():
    d=fitz.open(f'/tmp/wbs/out-{part}.pdf')
    for k,p in enumerate(d):
        if num(p) in (66,72,87,112,114,115): NEWW[num(p)]=(d,k)
assert sorted(NEWW)==[66,72,87,112,114,115]
OLD={('wb',n):W[n-1] for n in NEWW}; OLD.update({('hb',n):H[n-1] for n in [6,9,10,36,69,74,115]})
NEW={('wb',n):NEWW[n] for n in NEWW}; NEW.update({('hb',n):(HN,n-1) for n in [6,9,10,36,69,74,115]})
OT={k:v.get_text() for k,v in OLD.items()}
def diff(a,b,dpi=40):
    pa=a.get_pixmap(dpi=dpi,colorspace=fitz.csGRAY); pb=b.get_pixmap(dpi=dpi,colorspace=fitz.csGRAY)
    if (pa.width,pa.height)!=(pb.width,pb.height): return 999999
    return sum(1 for x,y in zip(pa.samples,pb.samples) if abs(x-y)>40)
files=sorted(glob.glob('Print - January/*.pdf'))+sorted(glob.glob('Books - latest/1 Handbook/**/*.pdf',recursive=True))+sorted(glob.glob('Books - latest/2 Workbook/**/*.pdf',recursive=True))
O='/home/claude/hw/out/'; log=[]
for f in files:
    src=fitz.open(f); out=fitz.open(); out.insert_pdf(src); hits=[]
    for i in range(len(out)):
        t=out[i].get_text()
        for k,ot in OT.items():
            if t==ot and diff(out[i],OLD[k])<=30:
                d,j=NEW[k]; out.delete_page(i); out.insert_pdf(d,from_page=j,to_page=j,start_at=i); hits.append(f'{k[0]} p. {k[1]}'); break
    if not hits: continue
    assert len(out)==len(src)
    o=O+f; os.makedirs(os.path.dirname(o),exist_ok=True); out.save(o,garbage=3,deflate=True)
    log.append(f'{f}: {", ".join(hits)}'); print(hits,f)
open(O+'swap-log.txt','w').write('\n'.join(log)+'\n')
