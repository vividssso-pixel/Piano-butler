"""The calmer look: help folds, joins beside the title, sizes:  python3 t-look.py [root]"""
import sys, http.server, threading, functools
from playwright.sync_api import sync_playwright
ROOT=sys.argv[1] if len(sys.argv)>1 else '.'; S='mozart-rondo-d-major-k485'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT)); threading.Thread(target=srv.serve_forever,daemon=True).start(); B=f'http://127.0.0.1:{srv.server_port}/analysis/'+S
n=f=0
def ok(c,m):
    global n,f
    n+=1
    if not c: f+=1; print('FAIL',m)
with sync_playwright() as p:
    br=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for w,h in((320,640),(390,844),(820,1180),(1280,800)):
        c=br.new_context(viewport={'width':w,'height':h}); c.route('**/rest/v1/rpc/**',lambda r:r.fulfill(json={'name':'Ann'} if 'student_info' in r.request.url else True if 'can_open' in r.request.url else {'who':'student'},headers={'access-control-allow-origin':'*'})); c.route('**/*google*/**',lambda r:r.abort())
        g=c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.goto(B+'-practice.html#k='+'G'*40); g.wait_for_timeout(900); T=lambda:g.inner_text('#pTitle')
        J=lambda:g.locator('.jns button').all_inner_texts()
        ok(J()==['1+2'],f'{w} piece 1 joins {J()}'); g.click('.jns button'); g.wait_for_timeout(300); ok('1 and 2' in T() and J()==['1','2'] and g.locator('.ptab.near').count()==2,f'{w} join 1+2 {T()} {J()}'); g.click('.jns button >> nth=1'); g.wait_for_timeout(300); ok('Piece 2' in T() and J()==['1+2','2+3'],f'{w} on to 2 {J()}')
        g.click('.ptab:text-is("27")'); g.wait_for_timeout(300); ok('27' in T() and J()==['26+27'],f'{w} 27 {J()}')
        g.evaluate('pbStop()'); g.click('.pbHow summary'); ok(g.locator('.pbHow p').count()==2 and 'join' in g.inner_text('.pbHow'),f'{w} help holds the notes'); ok(g.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'{w} fits')
        bad=g.evaluate("[...document.querySelectorAll('.ptab,.jns button,.cbar button')].filter(e=>e.offsetParent&&e.getBoundingClientRect().height<39.5).map(e=>e.textContent)"); ok(not bad,f'{w} low buttons {bad}')
        for i in range(3): g.click(f'.dot >> nth={i}')
        g.wait_for_timeout(300); ok(g.locator('.ptab .st').count()>=1,f'{w} star')
        g.goto(B+'.html'); g.wait_for_timeout(700); g.click('#pieces ~ .pbHow summary'); ok('orange box' in g.inner_text('#pieces ~ .pbHow'),f'{w} analysis help'); ok(g.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'{w} analysis fits')
        g.evaluate("document.querySelector('#piece7').scrollIntoView()"); g.wait_for_timeout(400); r=g.evaluate("[document.querySelector('#piece7 h3').getBoundingClientRect().top,document.querySelector('#map').getBoundingClientRect().bottom]"); ok(r[0]>=r[1]-1,f'{w} a jump is not hidden under the numbers {r}'); ok(not E,str(E))
    br.close()
print(n-f,'passed,',f,'failed'); sys.exit(1 if f else 0)
