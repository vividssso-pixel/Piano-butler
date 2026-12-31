"""The look on every piece: joins, help, widths:  python3 t-look-all.py [root] [shots]"""
import sys, http.server, threading, functools, glob, os
from playwright.sync_api import sync_playwright
ROOT=sys.argv[1] if len(sys.argv)>1 else '.'; SH=sys.argv[2] if len(sys.argv)>2 else None
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT)); threading.Thread(target=srv.serve_forever,daemon=True).start(); B=f'http://127.0.0.1:{srv.server_port}/analysis/'
P=[os.path.basename(p)[:-14] for p in sorted(glob.glob(ROOT+'/analysis/*-practice.html')) if 'pb-piece.css' in open(p).read()]; n=f=0
def ok(c,m):
    global n,f
    n+=1
    if not c: f+=1; print('FAIL',m)
with sync_playwright() as p:
    br=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for s in P:
        for w,h in((320,640),(390,844),(820,1180),(1280,800)):
            c=br.new_context(viewport={'width':w,'height':h}); c.route('**/rest/v1/rpc/**',lambda r:r.fulfill(json={'name':'Ann'} if 'student_info' in r.request.url else True if 'can_open' in r.request.url else {'who':'student'},headers={'access-control-allow-origin':'*'})); c.route('**/*google*/**',lambda r:r.abort())
            g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.goto(B+s+'-practice.html#k='+'G'*40); g.wait_for_timeout(600)
            if SH and w in(390,820): g.screenshot(path=f'{SH}/{s}-p-{w}.png')
            J=g.locator('.jns button').all_inner_texts(); ok(J==['1+2'],f'{s} {w} joins {J}'); g.click('.jns button'); g.wait_for_timeout(250); ok('1 and 2' in g.inner_text('#pTitle'),f'{s} {w} join plays'); ok(g.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'{s} {w} practice fits')
            ok(g.locator('.ptab:not(.join)').evaluate_all('e=>e.every(x=>x.offsetParent)') and not g.locator('.ptab.join').evaluate_all('e=>e.some(x=>x.offsetParent)'),f'{s} {w} numbers only'); ok(g.locator('main>.sub').inner_text().count('.')<=2,f"{s} {w} sub: {g.locator('main>.sub').inner_text()}")
            g.goto(B+s+'.html'); g.wait_for_timeout(500)
            if SH and w in(390,820): g.screenshot(path=f'{SH}/{s}-a-{w}.png')
            ok(g.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'{s} {w} analysis fits'); g.evaluate("document.querySelector('#piece3').scrollIntoView()"); g.wait_for_timeout(250); r=g.evaluate("[document.querySelector('#piece3 h3').getBoundingClientRect().top,document.querySelector('#map').getBoundingClientRect().bottom]"); ok(r[0]>=r[1]-1,f'{s} {w} jump {r}'); ok(not E,f'{s} {w} {E}'); c.close()
    br.close()
print(len(P),'pieces:',n-f,'passed,',f,'failed'); sys.exit(1 if f else 0)
