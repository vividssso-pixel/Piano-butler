import fitz,sys
def booklet(src,dst):
    d=fitz.open(src); n=len(d); N=(n+3)//4*4
    W,H=fitz.paper_size('a4-l'); out=fitz.open()
    L=fitz.Rect(0,0,W/2,H); R=fitz.Rect(W/2,0,W,H)
    def put(pg,i,r):
        if i<n: pg.show_pdf_page(r,d,i)
    for s in range(N//4):
        f=out.new_page(width=W,height=H); put(f,N-1-2*s,L); put(f,2*s,R)
        b=out.new_page(width=W,height=H); put(b,2*s+1,L); put(b,N-2-2*s,R)
    out.save(dst,garbage=3,deflate=True); print(dst,n,'->',len(out),'sheets',len(out)//2)
booklet('/tmp/dy/year.pdf','/tmp/dy/year-booklet.pdf')
booklet('/mnt/user-data/outputs/dia-practice-diary.pdf','/tmp/dy/pd-booklet.pdf')
