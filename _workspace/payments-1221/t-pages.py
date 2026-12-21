# The shop's three pages in Chromium at 390 and 1280 with the database and Stripe MOCKED (no key, no network).
# Run from the repo root:  python3 _workspace/payments-1221/t-pages.py <path to supabase.js UMD> <out dir for pictures>
import asyncio, json, sys, os, threading, http.server, functools, re
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
UMD = sys.argv[1]; OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
PORT = 8765
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), functools.partial(Quiet, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{PORT}'
SB = 'https://icefqxaccclwasnfzgnp.supabase.co'
PRODUCTS = [
  {"id": "note-writer-1", "title": "Note Writer Book 1: Around middle C", "licence": "personal", "price_cents": 499, "list_price_cents": 999, "currency": "aud", "file_path": "note-writer/book-1.pdf", "active": True, "sort": 10},
  {"id": "note-writer-1-studio", "title": "Note Writer Book 1: Around middle C (studio licence)", "licence": "studio", "price_cents": 1999, "list_price_cents": None, "currency": "aud", "file_path": "note-writer/book-1.pdf", "active": True, "sort": 11},
]
TOK = 'a' * 64
passed = failed = 0
def ok(c, m):
    global passed, failed
    if c: passed += 1; print('PASS', m)
    else: failed += 1; print('FAIL', m)

def purchases():
    from datetime import datetime, timedelta, timezone
    now = datetime.now(timezone.utc)
    def row(i, pid, email, amt, days_ago, kind='paid', live=False, dl=1, refunded=False, exp_days=30, note=None):
        c = now - timedelta(days=days_ago, hours=i)
        return {"id": i, "product_id": pid, "kind": kind, "source": "checkout" if kind == 'paid' else 'grant', "buyer_email": email,
                "amount_cents": amt, "currency": "aud", "livemode": live, "downloads": dl, "max_downloads": 10,
                "expires_at": (c + timedelta(days=exp_days)).isoformat(), "refunded_at": (now.isoformat() if refunded else None),
                "created_at": c.isoformat(), "note": note, "stripe_session_id": f"cs_test_{i:04d}x" if kind == 'paid' else None}
    return [row(1, 'note-writer-1', 'parent.one@example.test', 499, 0, dl=2), row(2, 'note-writer-1-studio', 'teacher@example.test', 1999, 0),
            row(3, 'note-writer-1', 'a.very.long.email.address.for.testing@example-family.test', 499, 3, dl=10),
            row(4, 'note-writer-1', 'late@example.test', 499, 40, exp_days=30, dl=4), row(5, 'note-writer-1', 'refund@example.test', 499, 5, refunded=True),
            row(6, 'note-writer-1', 'kid@example.test', 0, 1, kind='free', note='my student')]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for w in (390, 1280):
            h = 844 if w == 390 else 900
            # ── buy page ──
            ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2 if w == 390 else 1)
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            await ctx.route(re.compile(r'https://fonts\.(googleapis|gstatic)\.com/.*'), lambda r: r.fulfill(status=200, body=''))
            sent = {}
            async def prod(r): await r.fulfill(status=200, content_type='application/json', body=json.dumps([{k: v for k, v in x.items() if k not in ('file_path', 'active', 'sort')} for x in PRODUCTS]), headers={'access-control-allow-origin': '*'})
            async def cc(r):
                if r.request.method == 'OPTIONS': return await r.fulfill(status=200, headers={'access-control-allow-origin': '*', 'access-control-allow-headers': '*'})
                sent['body'] = json.loads(r.request.post_data); sent['auth'] = r.request.headers.get('authorization', '')
                await r.fulfill(status=200, content_type='application/json', body=json.dumps({"ok": True, "url": "https://checkout.stripe.com/c/pay/cs_test_mock"}), headers={'access-control-allow-origin': '*'})
            await ctx.route(SB + '/rest/v1/rpc/pb_products_public', prod)
            await ctx.route(SB + '/functions/v1/create-checkout', cc)
            await ctx.route('https://checkout.stripe.com/**', lambda r: r.fulfill(status=200, content_type='text/html', body='<title>Stripe mock</title><h1>Stripe Checkout (mock)</h1>'))
            await pg.goto(BASE + '/buy/note-writer-1.html'); await pg.wait_for_selector('.buy')
            txt = await pg.inner_text('body')
            ok('A$4.99' in txt and 'A$9.99' in txt and 'A$19.99' in txt and 'test mode' in txt.lower(), f'{w}: buy page shows both prices, list price and Test mode')
            ok(await pg.evaluate('document.querySelector(\'meta[name=robots]\').content') == 'noindex, nofollow', f'{w}: buy page noindex, nofollow')
            ok(not await pg.evaluate('document.documentElement.scrollWidth > innerWidth'), f'{w}: buy page no sideways scroll')
            await pg.screenshot(path=f'{OUT}/01-buy-{w}.png', full_page=True)
            await pg.click('.opt:nth-child(2) .buy'); await pg.wait_for_url('https://checkout.stripe.com/**')
            ok(sent.get('body') == {"product_id": "note-writer-1-studio", "back": "note-writer-1.html"} and sent['auth'].startswith('Bearer ey'), f'{w}: Buy sends only the product id (no price) and opens Stripe')
            await pg.goto(BASE + '/buy/note-writer-1.html?cancelled=1'); await pg.wait_for_selector('.buy')
            ok('Payment cancelled. Nothing was charged.' in await pg.inner_text('body'), f'{w}: cancelled message')
            await ctx.unroute(SB + '/functions/v1/create-checkout')
            await ctx.route(SB + '/functions/v1/create-checkout', lambda r: r.fulfill(status=503, content_type='application/json', body='{"ok":false,"reason":"not_set_up"}', headers={'access-control-allow-origin': '*'}))
            await pg.click('.opt:nth-child(1) .buy'); await pg.wait_for_selector('#err:not([hidden])')
            ok('The shop is not open yet.' in await pg.inner_text('#err') and await pg.is_enabled('.opt:nth-child(1) .buy'), f'{w}: before her keys: "not open yet", buttons back')
            ok(errs == [] or all('503' in e or 'Failed to load resource' in e for e in errs), f'{w}: buy page console clean ({errs})')
            await ctx.close()

            # ── success page ──
            ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2 if w == 390 else 1)
            await ctx.route(re.compile(r'https://fonts\.(googleapis|gstatic)\.com/.*'), lambda r: r.fulfill(status=200, body=''))
            calls = []
            async def vs(r):
                body = json.loads(r.request.post_data); calls.append(body)
                if body.get('session_id') == 'cs_test_paid123456' or body.get('token') == TOK:
                    res = {"ok": True, "url": "https://sb.example/storage/v1/object/sign/pb-products/note-writer/book-1.pdf?token=x&download=Note%20Writer%20Book%201.pdf",
                           "title": "Note Writer Book 1: Around middle C", "token": TOK, "downloads": 1 if 'session_id' in body else 2, "max_downloads": 10, "expires_at": "2027-01-20T11:00:00Z"}
                    st = 200
                elif body.get('session_id') == 'cs_test_unpaid12345': res, st = {"ok": False, "reason": "unpaid"}, 402
                elif body.get('token') == 'b' * 64: res, st = {"ok": False, "reason": "expired"}, 403
                else: res, st = {"ok": False, "reason": "session"}, 404
                await r.fulfill(status=st, content_type='application/json', body=json.dumps(res), headers={'access-control-allow-origin': '*'})
            await ctx.route(SB + '/functions/v1/verify-session', vs)
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
            await pg.goto(BASE + '/buy/success.html?session_id=cs_test_paid123456'); await pg.wait_for_selector('#dl')
            ok((await pg.get_attribute('#dl', 'href')).startswith('https://sb.example/') and '9 of 10 downloads left' in await pg.inner_text('#meta'), f'{w}: paid: Download button + "9 of 10 left"')
            ok(pg.url.endswith('?t=' + TOK) and 'cs_test' not in pg.url, f'{w}: the address bar now holds the saved link, not the session id')
            ok(await pg.evaluate('document.querySelector(\'meta[name=referrer]\').content') == 'no-referrer', f'{w}: success page sends no referrer')
            ok(not await pg.evaluate('document.documentElement.scrollWidth > innerWidth'), f'{w}: success page no sideways scroll')
            await pg.screenshot(path=f'{OUT}/02-success-{w}.png', full_page=True)
            await pg.reload(); await pg.wait_for_selector('#dl')
            ok(calls[-1] == {"token": TOK} and '8 of 10' in await pg.inner_text('#meta'), f'{w}: reopening asks again with the token: a fresh link')
            await pg.goto(BASE + '/buy/success.html?t=' + 'b' * 64); await pg.wait_for_selector('.msg.warn')
            ok('This link has expired' in await pg.inner_text('h1'), f'{w}: expired link message')
            await pg.goto(BASE + '/buy/success.html?session_id=cs_test_unpaid12345'); await pg.wait_for_selector('.msg.warn', timeout=15000)
            ok('Payment not finished' in await pg.inner_text('h1') and sum(1 for c in calls if c.get('session_id') == 'cs_test_unpaid12345') == 3, f'{w}: unpaid / declined: "Payment not finished" after 3 tries')
            await pg.screenshot(path=f'{OUT}/03-unpaid-{w}.png')
            await pg.goto(BASE + '/buy/success.html'); await pg.wait_for_selector('.msg.warn')
            ok('Link not recognised' in await pg.inner_text('h1'), f'{w}: no session id: not recognised')
            ok(errs == [], f'{w}: success page console clean ({errs})')
            await ctx.close()

            # ── admin page ──
            for who in ('admin', 'other', 'nobody'):
                ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2 if w == 390 else 1)
                await ctx.route(re.compile(r'https://fonts\.(googleapis|gstatic)\.com/.*'), lambda r: r.fulfill(status=200, body=''))
                await ctx.route('https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/dist/umd/supabase.min.js', lambda r: r.fulfill(status=200, content_type='application/javascript', path=UMD))
                state = {"P": purchases(), "PR": [dict(x) for x in PRODUCTS], "seen_auth": set()}
                if who != 'nobody':
                    sess = {"access_token": "jwt-" + who, "refresh_token": "r", "token_type": "bearer", "expires_in": 3600, "expires_at": 4102444800,
                            "user": {"id": "11111111-1111-1111-1111-111111111111", "aud": "authenticated", "role": "authenticated"}}
                    await ctx.add_init_script(f"localStorage.setItem('sb-icefqxaccclwasnfzgnp-auth-token', {json.dumps(json.dumps(sess))})")
                async def rest(r, who=who, state=state):
                    url = r.request.url; auth = r.request.headers.get('authorization', ''); state['seen_auth'].add(auth)
                    admin = auth == 'Bearer jwt-admin'
                    def send(o, st=200): return r.fulfill(status=st, content_type='application/json', body=json.dumps(o), headers={'access-control-allow-origin': '*'})
                    if r.request.method == 'OPTIONS': return await r.fulfill(status=200, headers={'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*'})
                    if url.endswith('/rpc/pb_is_admin'): return await send(admin)
                    if '/rest/v1/purchases' in url: return await send(state['P'] if admin else [])
                    if '/rest/v1/products' in url: return await send(state['PR'] if admin else [])
                    body = json.loads(r.request.post_data or '{}')
                    if not admin: return await send({"ok": False, "reason": "admin"})
                    if url.endswith('/pb_admin_fresh_link'):
                        for x in state['P']:
                            if x['id'] == body['p_id']: x['downloads'] = 0
                        return await send({"ok": True, "token": "c" * 64, "id": body['p_id']})
                    if url.endswith('/pb_admin_set_refunded'):
                        for x in state['P']:
                            if x['id'] == body['p_id']: x['refunded_at'] = '2026-12-21T12:00:00Z' if body['p_refunded'] else None
                        return await send({"ok": True})
                    if url.endswith('/pb_admin_grant'):
                        state['P'].insert(0, dict(state['P'][-1], id=99, buyer_email=body['p_email'] or None, note=body['p_note'] or None, created_at='2026-12-21T11:59:00Z'))
                        state['grant'] = body; return await send({"ok": True, "token": "d" * 64})
                    if url.endswith('/pb_admin_set_product'):
                        for x in state['PR']:
                            if x['id'] == body['p_id']: x['active'] = body['p_active']
                        return await send({"ok": True})
                    return await send({}, 404)
                await ctx.route(SB + '/rest/v1/**', rest)
                await ctx.route(SB + '/auth/v1/**', lambda r: r.fulfill(status=200, content_type='application/json', body='{}', headers={'access-control-allow-origin': '*'}))
                pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                pg.on('dialog', lambda d: asyncio.ensure_future(d.accept()))
                await pg.goto(BASE + '/admin-shop.html')
                if who == 'nobody':
                    await pg.wait_for_selector('#gate .msg.warn'); ok('Please sign in first' in await pg.inner_text('#gate') and await pg.is_hidden('#app'), f'{w}: admin page signed out: sign-in message, nothing shown')
                    await ctx.close(); continue
                if who == 'other':
                    await pg.wait_for_selector('#gate .msg.warn'); ok('not the shop admin' in await pg.inner_text('#gate') and await pg.is_hidden('#app'), f'{w}: another account: refused, nothing shown')
                    await ctx.close(); continue
                await pg.wait_for_selector('#purchases table')
                txt = await pg.inner_text('#app')
                ok('parent.one@example.test' in txt and 'A$24.98' in txt and 'teacher@example.test' in txt, f'{w}: admin: purchases with emails; today A$24.97')
                ok('refunded' in txt.lower() and 'free' in txt.lower() and '(expired)' in txt and '10 / 10' in txt, f'{w}: admin: refunded, free, expired and used-up rows marked')
                ok(state['seen_auth'] == {'Bearer jwt-admin'}, f'{w}: every admin call carries her signed-in token')
                ok(not await pg.evaluate('document.documentElement.scrollWidth > innerWidth'), f'{w}: admin no sideways scroll')
                await pg.screenshot(path=f'{OUT}/04-admin-{w}.png', full_page=True)
                await pg.click('tr[data-id="1"] button[data-a="fresh"]'); await pg.wait_for_selector('tr[data-id="1"] .linkbox')
                ok((await pg.inner_text('tr[data-id="1"] .linkbox')).endswith('/buy/success.html?t=' + 'c' * 64), f'{w}: Fresh link shows the new saved link')
                await pg.click('tr[data-id="2"] button[data-a="refund"]'); await pg.wait_for_selector('tr[data-id="2"] button[data-a="unrefund"]')
                ok('Marked refunded' in await pg.inner_text('#flash'), f'{w}: Mark refunded (after a confirm)')
                await pg.select_option('#g-product', 'note-writer-1'); await pg.fill('#g-email', 'student@example.test'); await pg.fill('#g-note', 'my student')
                await pg.click('#grant button'); await pg.wait_for_selector('#g-out .linkbox')
                ok(state.get('grant') == {"p_product_id": "note-writer-1", "p_email": "student@example.test", "p_note": "my student"} and 'd' * 64 in await pg.inner_text('#g-out'), f'{w}: Give a free copy makes a link')
                await pg.click('[data-g="product"]'); ok('Note Writer Book 1: Around middle C' in await pg.inner_text('#totals') and 'studio licence' not in await pg.inner_text('#totals'), f'{w}: totals by product (the refunded studio sale left out)')
                await pg.click('[data-g="month"]'); ok(re.search(r'20\d\d-\d\d', await pg.inner_text('#totals')) is not None, f'{w}: totals by month')
                await pg.click('[data-m="live"]'); ok('No purchases yet' in await pg.inner_text('#purchases') and 'A$0.00' in await pg.inner_text('#tiles'), f'{w}: live only: nothing (test mode)')
                await pg.click('[data-m="all"]')
                await pg.click('tr[data-pid="note-writer-1-studio"] input[data-a="active"]'); await pg.wait_for_function("document.getElementById('flash').textContent.indexOf('Taken off sale') >= 0")
                ok([x['active'] for x in state['PR']] == [True, False] and 'Taken off sale' in await pg.inner_text('#flash'), f'{w}: a product switched off')
                await pg.click('[data-g="day"]')
                await pg.evaluate('window.scrollTo(0,0)'); await pg.screenshot(path=f'{OUT}/05-admin-after-{w}.png', full_page=True)
                ok(errs == [], f'{w}: admin console clean ({errs})')
                await ctx.close()
        await b.close()
    print(f'\n{passed} passed, {failed} failed')
    srv.shutdown()
    sys.exit(1 if failed else 0)

asyncio.run(main())
