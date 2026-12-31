"""The shop's pages in Chromium 390 and 1280, database and Stripe mocked:  python3 t-shop.py [root]"""
import sys, http.server, threading, functools, os, json
from playwright.sync_api import sync_playwright
ROOT=sys.argv[1] if len(sys.argv)>1 else '.'; SH=os.environ.get('SHOT','/tmp')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT)); threading.Thread(target=srv.serve_forever,daemon=True).start(); B=f'http://127.0.0.1:{srv.server_port}'
T='ab'*32; n=f=0
def ok(c,m):
    global n,f
    n+=1
    if not c: f+=1; print('FAIL',m)
def P(i,t,c): return dict(id=i,title=t,licence='personal',price_cents=c,list_price_cents=None,currency='aud')
ALL=[P(f'note-writer-{i}',f'Note Writer Book {i}',1200) for i in range(1,9)]+[P('note-writer-set','Note Writer, the set: Books 1 to 8',7900),P('rhythm-writer-1','Rhythm Writer Book 1: Simple time',1200),P('scales-both','Scales: Major and Minor',1200),P('piece-mozart-k485','Mozart: Rondo in D, K. 485 (analysis and practice)',1500)]
with sync_playwright() as p:
    br=p.chromium.launch()
    for w,h in((390,844),(1280,900)):
        def ctx(prod=ALL,test=True,ver=None,down=False):
            c=br.new_context(viewport={'width':w,'height':h}); c.sent=[]; c.errs=[]; H={'access-control-allow-origin':'*','access-control-allow-headers':'*'}
            def rpc(r):
                if r.request.method=='OPTIONS': return r.fulfill(status=204,headers=H)
                if down: return r.abort()
                u=r.request.url; b=json.loads(r.request.post_data or '{}')
                if 'products_public' in u: r.fulfill(json=prod,headers=H)
                elif 'shop_test' in u: r.fulfill(json=test,headers=H)
                elif 'can_open' in u: r.fulfill(json=b.get('p_token')==T,headers=H)
                elif 'my_access' in u: r.fulfill(json={'who':'visitor'},headers=H)
                elif 'create-checkout' in u: c.sent.append(b); r.fulfill(json={'ok':True,'url':'https://checkout.stripe.com/c/pay/cs_test_x'},headers=H)
                elif 'verify-session' in u: r.fulfill(json=ver,headers=H)
                else: r.fulfill(json={},headers=H)
            c.route('https://icefqxaccclwasnfzgnp.supabase.co/**',rpc); c.route('https://checkout.stripe.com/**',lambda r:r.fulfill(body='<h1>Stripe</h1>',content_type='text/html')); c.route('**/fonts.g*/**',lambda r:r.abort()); c.route('**/*google*/**',lambda r:r.abort())
            c.on('page',lambda g:g.on('pageerror',lambda e:c.errs.append(str(e)))); return c
        fits=lambda g,m:ok(g.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'{w} fits {m}')
        c=ctx(); g=c.new_page(); g.goto(B+'/buy/index.html'); g.wait_for_selector('.buy'); t=g.inner_text('main')
        ok(g.locator('.buy').count()==12 and 'You save A$17' in t and 'Look inside' in t and 'Try piece 1 free' in t and 'A$15' in t and g.is_visible('#mode'),f'{w} shop list'); fits(g,'shop'); g.screenshot(path=f'{SH}/shop-{w}.png',full_page=True)
        ok(all(x>=43.5 for x in g.evaluate("[...document.querySelectorAll('main button,main li a')].filter(e=>e.offsetParent&&!e.classList.contains('mailus')).map(e=>e.getBoundingClientRect().height)")),f'{w} targets'); g.click('.buy >> nth=8'); g.wait_for_url('https://checkout.stripe.com/**'); ok(c.sent==[{'product_id':'note-writer-set','back':'index.html'}],f'{w} buys the set by its id only'); ok(not c.errs,str(c.errs))
        g=ctx([]).new_page(); g.goto(B+'/buy/index.html?cancelled=1'); g.wait_for_selector('#list:has-text("opens soon")'); ok('Nothing was charged' in g.inner_text('#err'),f'{w} nothing on sale, cancelled')
        g=ctx(test=False).new_page(); g.goto(B+'/buy/index.html'); g.wait_for_selector('.buy'); ok(not g.is_visible('#mode'),f'{w} live: no Test mode'); g.goto(B+'/buy/note-writer-1.html'); g.wait_for_selector('.buy'); g.wait_for_timeout(200); ok(not g.is_visible('#mode') and g.locator('.buy').count()==2,f'{w} book page live, with the set')
        g=ctx(down=True).new_page(); g.goto(B+'/buy/index.html'); g.wait_for_selector('#err:has-text("could not load")'); ok(True,'down')
        V=dict(ok=True,title='X',token=T,test=True,downloads=1,max_downloads=10,expires_at='2027-02-01T00:00:00Z')
        for files,opens,m in(([dict(title='Book',url='https://sb/1.pdf')],[],'one'),([dict(title=f'Book {i}',url=f'https://sb/{i}.pdf') for i in range(1,9)],[],'set'),([],[dict(title='Rondo',url='/analysis/mozart-rondo-d-major-k485.html')],'piece')):
            c=ctx(ver={**V,'files':files,'opens':opens,'url':files[0]['url'] if files else None}); g=c.new_page(); g.goto(B+'/buy/success.html?session_id=cs_test_abcdefgh12'); g.wait_for_selector('.dl'); ok(g.locator('.dl').count()==max(1,len(files)) and g.is_visible('#mode') and '?t='+T in g.url,f'{w} success {m}'); fits(g,m); g.screenshot(path=f'{SH}/success-{m}-{w}.png')
            if m=='piece':
                g.click('.dl'); g.wait_for_url('**/analysis/**'); g.wait_for_timeout(900); ok(g.is_visible('#piece27') and not g.query_selector('#pbBuy') and not g.query_selector('#pbYours') and T not in g.url,f'{w} the buyer has the whole piece, no gift line'); g=c.new_page(); g.goto(B+'/analysis/mozart-rondo-d-major-k485-practice.html'); g.wait_for_timeout(900); ok(not g.query_selector('[data-lock]'),f'{w} and its practice'); g=c.new_page(); g.goto(B+'/analysis/satie-gymnopedie-1.html'); g.wait_for_timeout(900); ok(True,'other piece')
            ok(not c.errs,f'{w} {m} {c.errs}')
        c=ctx(); g=c.new_page(); g.goto(B+'/analysis/mozart-rondo-d-major-k485.html'); g.wait_for_selector('#pbShop button'); ok('Test mode' in g.inner_text('#pbBuy') and 'A$15' in g.inner_text('#pbBuy') and 'not on sale' not in g.inner_text('#pbBuy'),f'{w} Buy on a piece'); g.evaluate("document.querySelector('#pbBuy').scrollIntoView({block:'center'})"); g.wait_for_timeout(200); g.screenshot(path=f'{SH}/piece-buy-{w}.png'); fits(g,'piece'); g.click('#pbShop button'); g.wait_for_url('https://checkout.stripe.com/**'); ok(c.sent[-1]=={'product_id':'piece-mozart-k485','back':'analysis/mozart-rondo-d-major-k485.html'},f'{w} buys the piece {c.sent}')
        g=ctx().new_page(); g.goto(B+'/analysis/satie-gymnopedie-1.html'); g.wait_for_timeout(900); ok(not g.query_selector('#pbShop button') and 'not on sale yet' in g.inner_text('#pbBuy'),f'{w} a piece that is off: no Buy')
        g=ctx().new_page(); g.goto(B+'/privacy.html'); ok('Stripe' in g.inner_text('body') and 'card number' in g.inner_text('body'),'privacy'); fits(g,'privacy')
    br.close()
print(n-f,'passed,',f,'failed'); sys.exit(1 if f else 0)
