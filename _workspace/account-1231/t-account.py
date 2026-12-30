"""account.html in Chromium at 320, 390 and 1280, Supabase mocked:  python3 t-account.py [site root]"""
import sys, http.server, threading, functools, os
from playwright.sync_api import sync_playwright
ROOT=sys.argv[1] if len(sys.argv)>1 else '.'; SHOT=os.environ.get('SHOT','/tmp')
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory=ROOT); H.log_message=lambda *a:None
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start(); B=f'http://127.0.0.1:{srv.server_port}'
MOCK="""window.calls=[];window.M=Object.assign({who:'account',books:[{id:7,title:'Note Writer Book 1: Around middle C',bought:'2026-12-30T05:41:00Z',free:false,test:true,refunded:false,file:true},{id:8,title:'Rhythm Writer 1',bought:'2026-12-29T05:41:00Z',free:true,test:false,refunded:false,file:true},{id:9,title:'Scales Major',bought:'2026-12-01T05:41:00Z',free:false,test:false,refunded:true,file:true}]},JSON.parse(sessionStorage.M||'{}'));
window.supabase={createClient:()=>({auth:{getSession:async()=>({data:{session:M.session||null}}),signInWithOtp:async a=>{calls.push(['send',a]);return{error:M.sendErr||null}},verifyOtp:async a=>{calls.push(['verify',a]);return a.token==='123456'?{data:{session:{user:{email:a.email}}}}:{data:{},error:{code:'otp_expired',message:'Token has expired or is invalid'}}},signOut:async()=>{calls.push(['out']);return{}}},rpc:async(f,a)=>{calls.push([f,a]);if(f==='pb_my_access')return{data:{who:M.who}};if(f==='pb_my_books')return M.booksErr?{error:{message:'x'}}:{data:{ok:true,books:M.books}};return{data:M.link||{ok:true,token:'ab'.repeat(32)}}}})};"""
n=f=0
def ok(c,m):
    global n,f
    n+=1
    if not c: f+=1; print('FAIL',m)
with sync_playwright() as p:
    br=p.chromium.launch(); 
    for w,h in((320,640),(390,844),(1280,900)):
        def new(state=None):
            c=br.new_context(viewport={'width':w,'height':h}); pg=c.new_page(); pg.errs=[]
            pg.on('pageerror',lambda e:pg.errs.append(str(e)))
            pg.route('**/supabase.min.js',lambda r:r.fulfill(body=MOCK,content_type='text/javascript')); pg.route('**/fonts.g*/**',lambda r:r.abort())
            pg.route('**/buy/success.html*',lambda r:r.fulfill(body='<h1>ok</h1>',content_type='text/html'))
            if state: pg.add_init_script("sessionStorage.M=%r"%state)
            pg.goto(B+'/account.html'); pg.wait_for_selector('#wait',state='hidden'); return pg
        def fits(pg,m): ok(pg.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'{w} no sideways scroll {m}'); pg.screenshot(path=f'{SHOT}/acc-{w}-{m}.png'); ok(not pg.errs,f'{w} errors {pg.errs}')
        pg=new(); ok(pg.is_visible('#s-email') and not pg.is_visible('#s-in'),'starts signed out'); fits(pg,'email')
        pg.fill('#email','  Clara@Example.com '); pg.press('#email','Enter'); pg.wait_for_selector('#s-code',state='visible')
        a=pg.evaluate('calls[0][1]'); ok(a['email']=='clara@example.com' and a['options']['data']=={'role':'learner'} and a['options']['emailRedirectTo'].endswith('/account.html'),'sends only the email, role learner')
        ok(pg.is_disabled('#again'),'a new code waits'); fits(pg,'code')
        pg.type('#code','12 3'); ok(pg.input_value('#code')=='123','numbers only'); pg.press('#code','Enter'); ok(pg.is_visible('#err'),'too short')
        pg.fill('#code','999999'); pg.press('#code','Enter'); pg.wait_for_selector('#err:has-text("not right")'); fits(pg,'wrong')
        pg.fill('#code','123456'); pg.press('#code','Enter'); pg.wait_for_selector('#books li'); fits(pg,'in')
        ok(pg.locator('.dl').count()==2,'a refunded book has no button'); ok(not pg.is_visible('#teacher'),'a buyer sees no dashboard link')
        ok(all(x>=44 for x in pg.evaluate("[...document.querySelectorAll('main button,main input')].filter(e=>e.offsetParent).map(e=>e.getBoundingClientRect().height)")),'targets 44 px')
        pg.click('#out'); ok(pg.is_visible('#s-email') and pg.input_value('#email')=='','signed out, email gone')
        s='{"session":{"user":{"email":"clara@example.com"}}%s}'
        pg=new(s%''); pg.wait_for_selector('.dl'); pg.click('.dl >> nth=0'); pg.wait_for_url('**/buy/success.html?t='+'ab'*32); ok(True,'download opens the saved link')
        pg=new(s%',"link":{"ok":false,"reason":"too_many"}'); pg.click('.dl >> nth=0'); pg.wait_for_selector('#err:has-text("tomorrow")'); ok(True,'limit said')
        pg=new(s%',"books":[],"who":"admin"'); pg.wait_for_selector('#teacher',state='visible'); ok('appear here' in pg.inner_text('#books'),'empty said'); fits(pg,'teacher')
        pg=new(s%',"booksErr":1'); pg.wait_for_selector('#books:has-text("could not load")'); ok(True,'load error said')
        for e,t in(('{"code":"over_email_send_rate_limit"}','Too many'),('{"code":"email_address_not_authorized"}','not open yet'),('{"message":"Failed to fetch"}','did not work')):
            pg=new('{"sendErr":%s}'%e); pg.fill('#email','a@b.co'); pg.press('#email','Enter'); pg.wait_for_selector(f'#err:has-text("{t}")'); ok(pg.is_visible('#s-email'),t)
    br.close()
print(n-f,'passed,',f,'failed'); sys.exit(1 if f else 0)
