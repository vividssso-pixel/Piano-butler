import sys, pymupdf, numpy as np
IN, OUT = sys.argv[1], sys.argv[2]
bad=0
for name in ["pitch-games","rhythm-activities-games"]:
    a=pymupdf.open(f"{IN}/{name}.pdf"); b=pymupdf.open(f"{OUT}/{name}.pdf")
    assert len(a)==len(b); assert all(a[i].rect==b[i].rect for i in range(len(a)))
    t=b.get_page_text if False else None
    txt="".join(p.get_text() for p in b)
    for w in ["Share the link","not the file","Free for personal"]:
        if w in txt: print("OLD WORDS LEFT", name, w); bad+=1
    n_new=txt.count("© 2026 Piano Butler. All rights reserved.")
    # text identical except the foot
    for i in range(len(a)):
        ta=a[i].get_text().replace("Free for personal and classroom use. Share the link, not the file.","").replace("© Piano Butler","")
        tb=b[i].get_text().replace("© 2026 Piano Butler. All rights reserved.","")
        if ta.split()!=tb.split(): print("TEXT DIFF", name, i+1); bad+=1
        pa=np.frombuffer(a[i].get_pixmap(dpi=200).samples,np.uint8).reshape(-1, a[i].get_pixmap(dpi=200).width,3)
        pb_=np.frombuffer(b[i].get_pixmap(dpi=200).samples,np.uint8).reshape(pa.shape)
        d=np.argwhere((pa!=pb_).any(2))
        if len(d):
            y0,x0=d.min(0)/200*72; y1,x1=d.max(0)/200*72
            ok = y0>780 
            print(name, i+1, "diff region pt x %.0f-%.0f y %.0f-%.0f"%(x0,x1,y0,y1), "OK(foot)" if ok else "OUTSIDE FOOT"); bad+= (not ok)
    print(name, "pages", len(b), "new lines", n_new)
print("problems", bad)
