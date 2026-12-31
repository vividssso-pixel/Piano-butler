"""The lock on the K. 485 pages, Chromium 390 and 1280, the database mocked:  python3 t-lock.py [site root]"""
import sys, http.server, threading, functools, os, json
from playwright.sync_api import sync_playwright
ROOT=sys.argv[1] if len(sys.argv)>1 else '.'; SHOT=os.environ.get('SHOT','/tmp')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT)); threading.Thread(target=srv.serve_forever,daemon=True).start(); B=f'http://127.0.0.1:{srv.server_port}/analysis/mozart-rondo-d-major-k485'
GOOD='G'*40; BAD='B'*40; n=f=0
def ok(c,m):
    global n,f
    n+=1
    if not c: f+=1; print('FAIL',m)
SB="window.supabase={createClient:()=>({auth:{getSession:async()=>({data:{session:{access_token:'HER'}}})},from:()=>({select(){return this},eq(){return this},order:async()=>({data:[{display_name:'Ann',token:'%s'},{display_name:'Ben',token:'%s'}]})})})};"%(GOOD,'C'*40)
with sync_playwright() as p:
    br=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for w,h in((390,844),(1280,900)):
        def ctx():
            c=br.new_context(viewport={'width':w,'height':h}); c.net=True; c.errs=[]
            def rpc(r):
                if not c.net: return r.abort()
                a=json.loads(r.request.post_data); her='HER' in r.request.headers['authorization']; good=a.get('p_token')==GOOD
                r.fulfill(json={'name':'Ann'} if 'student_info' in r.request.url else (her or good) if 'pb_can_open' in r.request.url else {'who':'admin' if her else 'student' if good else 'visitor'},headers={'access-control-allow-origin':'*'})
            c.route('**/rest/v1/rpc/**',rpc); c.route('**/supabase.min.js',lambda r:r.fulfill(body=SB,content_type='text/javascript')); c.route('**/*google*/**',lambda r:r.abort()); c.route('**/fonts.g*/**',lambda r:r.abort())
            c.on('page',lambda g:g.on('pageerror',lambda e:c.errs.append(str(e)))); return c
        def go(c,tail): g=c.new_page(); g.goto(B+tail); g.wait_for_timeout(700); return g
        fits=lambda g:g.evaluate('document.documentElement.scrollWidth<=innerWidth')
        c=ctx(); g=go(c,'.html')
        ok(g.is_visible('#pbBuy') and 'A$15' in g.inner_text('#pbBuy') and 'all 27 pieces' in g.inner_text('#pbBuy'),'visitor: the price')
        ok(g.is_visible('#piece1 .score') and not g.is_visible('#piece2') and not g.is_visible('#whole') and not g.is_visible('#piece27'),'visitor: piece 1 only'); ok(g.is_visible('#know') and g.is_visible('.src'),'the story and the sources stay')
        g.screenshot(path=f'{SHOT}/lock-{w}-top.png'); g.click('.lp[data-p="4"]'); g.wait_for_timeout(700)
        ok(g.evaluate('!pbCur()') and g.evaluate("(r=>r.top>=0&&r.top<innerHeight)(document.querySelector('#pbBuy').getBoundingClientRect())"),'a locked number does not play, it goes to the price'); g.screenshot(path=f'{SHOT}/lock-{w}-buy.png')
        g.click('#listenFirst'); ok(g.evaluate('!pbCur()'),'whole piece locked'); g.click('.lp[data-p="0"]'); g.wait_for_timeout(400); ok(g.evaluate('!!pbCur()'),'piece 1 plays'); ok(fits(g),'no sideways scroll')
        g=go(c,'-practice.html#5'); ok(g.locator('.ptab[data-lock]').count()==52 and '1' in g.inner_text('#pTitle') and 'heme' in g.inner_text('#pTitle'),'practice: a deep link stays on piece 1 / '+g.inner_text('#pTitle'))
        t=g.inner_text('#pTitle'); g.click('.ptab >> nth=2'); ok(g.inner_text('#pTitle')==t,'practice: piece 2 locked'); g.click('#pPlay'); g.wait_for_timeout(400); ok(g.evaluate('!!pbCur()'),'practice: piece 1 plays'); g.evaluate('pbStop()'); g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(300); g.screenshot(path=f'{SHOT}/lock-{w}-practice.png'); ok(fits(g),'no sideways scroll, practice')
        c=ctx(); g=go(c,'.html#k='+GOOD); ok(not g.query_selector('#pbBuy') and g.is_visible('#piece27') and g.is_visible('#whole'),'student: everything'); ok('A gift for Ann, from your teacher' in g.inner_text('#pbYours'),'student: told it is a gift'); ok('k=' not in g.url,'the token leaves the address'); g.screenshot(path=f'{SHOT}/lock-{w}-student.png')
        g=go(c,'-practice.html#5'); ok('5' in g.inner_text('.ptab.on, .ptab.sel, #pTitle') and not g.query_selector('[data-lock]'),'student: practice opens too, at piece 5'); g.click('.ptab >> nth=2'); ok(g.inner_text('#pTitle')!='','student: piece 2')
        c.net=False; g=go(c,'.html'); ok(g.is_visible('#piece27'),'student, no internet: still open'); c.net=True
        c=ctx(); g=go(c,'.html#k='+BAD); ok(g.is_visible('#pbWhy') and 'new one' in g.inner_text('#pbWhy') and not g.is_visible('#piece2'),'an old link: closed and said')
        c=ctx(); c.net=False; g=go(c,'.html#k='+GOOD); ok('could not check' in g.inner_text('#pbWhy'),'no internet the first time: said')
        c=ctx(); c.add_init_script("if(location.protocol==='http:')localStorage['sb-icefqxaccclwasnfzgnp-auth-token']='x'"); g=go(c,'.html'); ok(g.is_visible('#piece27') and g.locator('#pbGive option').count()==2,'she: open, and her students'); g.evaluate("window.w='';navigator.clipboard.writeText=async t=>{w=t}"); g.click('#pbGive button'); g.wait_for_timeout(100); ok(g.evaluate('w').endswith('k485.html#k='+GOOD),'the copied link'); ok(fits(g),'fits'); g.screenshot(path=f'{SHOT}/lock-{w}-her.png'); ok(not c.errs,str(c.errs))
    br.close()
print(n-f,'passed,',f,'failed'); sys.exit(1 if f else 0)
