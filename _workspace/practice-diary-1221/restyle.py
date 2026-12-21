# Restyle the Practice Diary on the shared sheet template (running head, double rule + dotted band,
# title in staff lines, chequered foot with the page plaque); white covers. Content unchanged.
import re,sys,urllib.parse
src,out=sys.argv[1:3]; s=open(src).read()
dots="data:image/svg+xml,"+urllib.parse.quote('<svg xmlns="http://www.w3.org/2000/svg" width="7" height="4"><rect width="3.6" height="4" fill="#26296b"/></svg>')
chq="data:image/svg+xml,"+urllib.parse.quote('<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16"><rect width="8" height="8" fill="#26296b"/><rect x="8" y="8" width="8" height="8" fill="#26296b"/></svg>')
css=f"""
@media print{{body{{background:#fff}} section.pg:not(.fcover){{background:transparent}}}}
.top{{font-size:8.6px;font-weight:700;letter-spacing:.17em;text-transform:uppercase;color:#6d6f9c;align-items:baseline}}
.top b{{color:#26296b;font-weight:800}}
.rule{{height:auto;border:0;margin:5px 0 14px}}
.rule i{{display:block;border-top:2.2px solid #26296b}}
.rule i+i{{border-top-width:.7px;margin-top:1.6px}}
.rule u{{display:block;height:4px;margin-top:1.6px;background:url("{dots}") repeat-x;opacity:.85}}
h1.st{{font-family:'PF',Georgia,serif;font-weight:700;font-size:19px;letter-spacing:.02em;text-transform:uppercase;line-height:1;
  height:36px;display:flex;align-items:center;margin:2px 0 8px!important;
  background-image:repeating-linear-gradient(to bottom,transparent 0 4.4px,#26296b 4.4px 6px);background-size:100% 30px;background-repeat:no-repeat;background-position:0 3px}}
h1.st span{{background:#fff;padding:0 10px 0 4px;margin-left:12px}}
.foot{{bottom:0;height:60px}}
.foot::before{{content:"";position:absolute;left:57px;right:57px;bottom:17px;height:16px;border-top:.8px solid #26296b;border-bottom:.8px solid #26296b;background:url("{chq}");background-size:8px 8px;opacity:.9}}
.foot span{{position:absolute;left:0;right:0;margin:0 auto;bottom:15px;width:max-content;min-width:28px;background:#fff;padding:0 6px;line-height:20px;
  box-shadow:0 0 0 1px #26296b,0 0 0 2.6px #fff,0 0 0 3.2px #26296b;font:700 13px 'PF',Georgia,serif;font-variant-numeric:lining-nums;letter-spacing:0}}
section.pg.fcover{{background:#fff!important}} .wkh{{justify-content:flex-end!important;margin:-4px 0 2px}}
section.pg.fcover .fcv{{color:#26296b!important;border:3px double #26296b!important}}
section.pg .fck,section.pg .fct{{color:#26296b!important}}
section.pg .fcs{{color:#4a4d7f!important}} section.pg .fcf{{color:#6d6f9c!important}} section.pg.fback .fbu{{color:#26296b!important}}
"""
s=s.replace('</style>',css+'</style>',1)
n=0
def page(m):
    global n
    a,x=m.group(1),m.group(2)
    if 'fcover' in a:
        return a+x.replace('stroke="#fff"','stroke="#26296b"')+'</section>'
    k=re.search(r'<div class="kick">(.*?)</div>',x); kick=k.group(1) if k else ''
    x=re.sub(r'<div class="kick">.*?</div>','',x,count=1)
    x=x.replace('<div class="top"><span>THE PIANO BUTLER</span><span>PRACTICE DIARY</span></div>',
        f'<div class="top"><span><b>Piano Butler</b> · Practice Diary</span><span>{kick}</span></div>',1)
    x=x.replace('<div class="rule"></div>','<div class="rule"><i></i><i></i><u></u></div>',1)
    x,c=re.subn(r'<h1([^>]*)>(.*?)</h1>',lambda h:f'<h1 class="st"{h.group(1)}><span>{h.group(2)}</span></h1>',x,count=1)
    n+=c
    x=re.sub(r'(<div class="wkh">.*?</div>)(<h1 class="st".*?</h1>)',r'\2\1',x,count=1,flags=re.S)
    return a+x+'</section>'
s=re.sub(r'(<section class="pg[^"]*"[^>]*>)(.*?)</section>',page,s,flags=re.S)
a='<svg viewBox="-16 -2 372 358" style="width:100%;max-width:560px;height:auto;display:block;margin:0 auto">'
assert s.count(a)==1
s=s.replace(a,a.replace('margin:0 auto','margin:79px auto 0'))
open(out,'w').write(s); print('titles',n)
