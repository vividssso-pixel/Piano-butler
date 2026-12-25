# python3 fix-viewer-band-multi.py <in.pdf> <out.pdf> [<in> <out> ...]
# fix-viewer-band.py for books: title bands of any height (25 to 45) and booklets, where the band sits inside a form.
# Why: the site's viewer (lib/pdfjs 3.11) paints a ShadingType 1 fill as a solid pink band. Run it after every rebuild of the
# Practice Diary (restyle.py brings the shading back). First used 26 Dec 2026.
import pymupdf,re,sys
# title band: 5 staff lines, CSS gradient period H/5, line from .15H, thickness .05H
PAT=re.compile(rb'/Pattern CS/Pattern cs/(P\d+) SCN/\1 scn\n((?:/G\d+ gs\n)?)([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) re\nf\n')
for f,o in zip(sys.argv[1::2],sys.argv[2::2]):
    d=pymupdf.open(f); src=pymupdf.open(f); n=0
    for x in range(1,d.xref_length()):
        if not d.xref_is_stream(x): continue
        s=d.xref_stream(x)
        def rep(m):
            global n
            X,Y,W,H=[float(m.group(k)) for k in (3,4,5,6)]
            if not (25<H<45 and W>300): return m.group(0)
            n+=1
            return b'.149 .1608 .4196 rg\n'+m.group(2)+b''.join(b'%.3f %.3f %.3f %.3f re\n'%(X,Y+(.2*k+.15)*H,W,.05*H) for k in range(5))+b'f\n'
        t=PAT.sub(rep,s)
        if t!=s: d.update_stream(x,t)
    q=d.tobytes(garbage=0); left=0
    # drop unused pattern entries that hold a type 1 shading
    d=pymupdf.open('pdf',q)
    bad={x for x in range(1,d.xref_length()) if re.search(r'/ShadingType 1\b',d.xref_object(x,compressed=True))}
    for _ in range(4):
        for x in range(1,d.xref_length()):
            ob=d.xref_object(x,compressed=True)
            if '/PatternType 2' in ob and any(int(r) in bad for r in re.findall(r'/Shading (\d+) 0 R',ob)): bad.add(x)
    used=[]
    for x in range(1,d.xref_length()):
        ob=d.xref_object(x,compressed=True)
        for nme,r in re.findall(r'/(P\d+) (\d+) 0 R',ob):
            if int(r) in bad: used.append((x,nme,int(r)))
    print(f,'bands',n,'shading objs',len(bad),'refs',len(used),used[:4])
    for x,nme,r in used:
        ob=d.xref_object(x,compressed=True); d.update_object(x,re.sub(r'/%s %d 0 R'%(nme,r),'',ob))
    q=d.tobytes(garbage=3,deflate=True); e=pymupdf.open('pdf',q)
    print(' type1 left',sum(bool(re.search(r'/ShadingType 1\b',e.xref_object(x,compressed=True))) for x in range(1,e.xref_length())),'text same',[p.get_text() for p in e]==[p.get_text() for p in src],len(q))
    open(o,'wb').write(q)
