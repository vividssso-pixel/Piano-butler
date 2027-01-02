"""The lock on every piece page: a visitor, a student, 390 px:  python3 t-all.py [site root]"""
import sys, http.server, threading, functools, json, importlib.util, re, os
from playwright.sync_api import sync_playwright
ROOT=sys.argv[1] if len(sys.argv)>1 else '.'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT)); threading.Thread(target=srv.serve_forever,daemon=True).start(); B=f'http://127.0.0.1:{srv.server_port}/analysis/'
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pages.py')).read(); P=re.findall(r"'([a-z0-9-]+)':'",src); G='G'*40; n=f=0
def ok(c,m):
    global n,f
    n+=1
    if not c: f+=1; print('FAIL',m)
with sync_playwright() as p:
    br=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for s in P:
        def go(tail,student):
            c=br.new_context(viewport={'width':390,'height':844}); asked=[]
            def rpc(r):
                a=json.loads(r.request.post_data); g=a.get('p_token')==G; asked.append(a.get('p_id')); u=r.request.url
                r.fulfill(json=[] if 'products_public' in u else {'name':'Ann'} if 'student_info' in u else g if 'can_open' in u else {'who':'student' if g else 'visitor'},headers={'access-control-allow-origin':'*'})
            c.route('**/rest/v1/rpc/**',rpc); c.route('**/*google*/**',lambda r:r.abort()); c.route('**/fonts.g*/**',lambda r:r.abort())
            g=c.new_page(); g.errs=[]; g.on('pageerror',lambda e:g.errs.append(str(e))); g.goto(B+s+tail+('#k='+G if student else '')); g.wait_for_timeout(600); g.asked=asked; return g
        g=go('.html',0); N=g.locator('.lp').count(); F=1 if N<=8 else 2 if N<=18 else 3
        ok(f'all {N} pieces' in g.inner_text('#pbBuy') and g.is_visible('#piece1 .score') and g.is_visible(f'#piece{F}') and not g.is_visible(f'#piece{F+1}') and not g.is_visible('#whole') and not g.is_visible('#playWhole') and not g.is_visible('#check'),s+' visitor')
        ok(any((x or '').startswith('piece/') for x in g.asked),s+' asks its own name'); g.evaluate('f=>document.querySelector(`.lp[data-p="${f}"]`).click()',F); g.wait_for_timeout(500); ok(g.evaluate('!pbCur()'),s+' the next is locked'); g.click('#listenFirst'); g.wait_for_timeout(1500); ok(g.evaluate('pbCur()&&pbCur().o.whole&&!!document.querySelector(".fw:not([hidden]) .score svg")'),s+' the whole piece plays, with its score'); g.evaluate('pbStop()'); g.evaluate('scrollTo(0,0)'); g.click('.lp[data-p="0"]'); g.wait_for_timeout(300); ok(g.evaluate('!!pbCur()'),s+' 1 plays'); ok(g.evaluate('document.documentElement.scrollWidth<=innerWidth') and not g.errs,s+' fits '+str(g.errs))
        g=go('-practice.html',0); ok(g.is_visible('#pbBuy') and g.locator('.ptab:not([data-lock])').count()==2*F-1 and not g.errs,s+' practice visitor'); t=g.inner_text('#pTitle'); g.evaluate('k=>document.querySelectorAll(".ptab")[k].click()',2*F); ok(g.inner_text('#pTitle')==t,s+' practice: the next is locked')
        if F>1: g.evaluate('document.querySelectorAll(".ptab")[1].click()'); ok(g.inner_text('#pTitle')!=t,s+' practice: the free join opens')
        g=go('.html',1); ok(not g.query_selector('#pbBuy') and g.is_visible(f'#piece{N}') and g.is_visible('#whole') and 'Hi Ann!' in g.inner_text('#pbYours') and not g.errs,s+' student')
        g=go('-practice.html',1); ok(not g.query_selector('[data-lock]') and not g.query_selector('#pbBuy'),s+' practice student')
    br.close()
print(len(P),'pieces:',n-f,'passed,',f,'failed'); sys.exit(1 if f else 0)
