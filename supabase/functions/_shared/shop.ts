// Piano Butler shop, v1 (Stripe TEST MODE). Studio room, 21 Dec 2026. Plan: claude/plan-payments-2026-12-21.md.
// All the logic of the three buyer-facing Edge Functions lives here, with its outside world passed in (`Deps`), so it is
// tested with a fake Stripe and the real SQL (PGlite) in _workspace/payments-1221/t-functions.mjs.
// No key is in this file: STRIPE_SECRET_KEY, STRIPE_WEBHOOK_SECRET, SITE_URL are Supabase secrets she sets herself;
// SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are given to every Edge Function by Supabase.

export type Env = {
  STRIPE_SECRET_KEY?: string;
  STRIPE_WEBHOOK_SECRET?: string;
  SITE_URL?: string;          // https://thepianobutler.com
  PB_ALLOW_LIVE?: string;     // must be exactly "yes" before a live key or a live event is accepted (not in v1)
};
export type Deps = {
  env: Env;
  fetch: typeof fetch;                                        // used for Stripe only
  rpc: (fn: string, args: Record<string, unknown>) => Promise<any>;   // Supabase RPC as the service role
  signUrl: (path: string, downloadName: string) => Promise<string | null>; // 5-minute signed link from the private bucket
  now: () => number;                                          // ms
  log?: (...a: unknown[]) => void;
};

const STRIPE = 'https://api.stripe.com/v1';
const STRIPE_VERSION = '2024-06-20';
export const SESSION_RE = /^cs_(test|live)_[A-Za-z0-9]{8,200}$/;
const TOKEN_RE = /^[a-f0-9]{48,128}$/;
const BACK_RE = /^(analysis\/)?[a-z0-9-]{1,90}\.html$/;   // a page in buy/, or a piece page

function siteUrl(env: Env) { return (env.SITE_URL || 'https://thepianobutler.com').replace(/\/+$/, ''); }

export function cors(req: Request, env: Env): Record<string, string> {
  const site = siteUrl(env);
  const origin = req.headers.get('origin') || '';
  const allowed = origin === site || origin === site.replace('://', '://www.');
  return {
    'access-control-allow-origin': allowed ? origin : site,
    'access-control-allow-methods': 'POST, OPTIONS',
    'access-control-allow-headers': 'authorization, apikey, content-type, x-client-info',
    'vary': 'origin',
  };
}
function json(body: unknown, status: number, headers: Record<string, string>) {
  return new Response(JSON.stringify(body), { status, headers: { ...headers, 'content-type': 'application/json' } });
}
export function liveBlocked(env: Env): boolean {
  const k = env.STRIPE_SECRET_KEY || '';
  return /^(sk|rk)_live_/.test(k) && env.PB_ALLOW_LIVE !== 'yes';
}
async function stripe(d: Deps, method: 'GET' | 'POST', path: string, form?: URLSearchParams) {
  const r = await d.fetch(STRIPE + path, {
    method,
    headers: {
      authorization: 'Bearer ' + d.env.STRIPE_SECRET_KEY,
      'stripe-version': STRIPE_VERSION,
      ...(form ? { 'content-type': 'application/x-www-form-urlencoded' } : {}),
    },
    body: form ? form.toString() : undefined,
  });
  let body: any = null;
  try { body = await r.json(); } catch { body = null; }
  return { status: r.status, body };
}
async function readJson(req: Request): Promise<any> {
  try { const t = await req.text(); return t.length > 4000 ? null : JSON.parse(t); } catch { return null; }
}

// ── create-checkout: { product_id, back? } → { ok, url } (Stripe's own payment page) ──────────────────────────
export async function handleCreateCheckout(req: Request, d: Deps): Promise<Response> {
  const h = cors(req, d.env);
  if (req.method === 'OPTIONS') return new Response('ok', { headers: h });
  if (req.method !== 'POST') return json({ ok: false, reason: 'method' }, 405, h);
  if (!d.env.STRIPE_SECRET_KEY) return json({ ok: false, reason: 'not_set_up' }, 503, h);
  if (liveBlocked(d.env)) return json({ ok: false, reason: 'live_blocked' }, 503, h);
  const b = await readJson(req);
  const pid = b && typeof b.product_id === 'string' ? b.product_id : '';
  const back = b && typeof b.back === 'string' && BACK_RE.test(b.back) ? b.back : 'index.html';
  const list = await d.rpc('pb_products_public', {});
  const p = Array.isArray(list) ? list.find((x: any) => x.id === pid) : null;
  if (!p) return json({ ok: false, reason: 'product' }, 404, h);
  const site = siteUrl(d.env);
  const f = new URLSearchParams();
  f.set('mode', 'payment');
  f.set('success_url', `${site}/buy/success.html?session_id={CHECKOUT_SESSION_ID}`);
  f.set('cancel_url', `${site}/${back.startsWith('analysis/') ? back : 'buy/' + back}?cancelled=1`);
  f.set('line_items[0][quantity]', '1');
  f.set('line_items[0][price_data][currency]', p.currency);
  f.set('line_items[0][price_data][unit_amount]', String(p.price_cents));
  f.set('line_items[0][price_data][product_data][name]', p.title);
  f.set('metadata[product_id]', p.id);
  f.set('payment_intent_data[metadata][product_id]', p.id);
  f.set('customer_creation', 'if_required');
  f.set('payment_method_types[0]', 'card');   // cards only, Apple Pay and Google Pay with them; no Zip, Klarna or WeChat Pay (her 1 Jan 2027)
  f.set('allow_promotion_codes', 'true');   // Stripe's own coupons: she makes the codes in Stripe (her 30 Dec 2026)
  const s = await stripe(d, 'POST', '/checkout/sessions', f);
  if (s.status !== 200 || !s.body || typeof s.body.url !== 'string') {
    d.log?.('create-checkout: stripe', s.status, s.body && s.body.error && s.body.error.type);
    return json({ ok: false, reason: 'stripe' }, 502, h);
  }
  return json({ ok: true, url: s.body.url }, 200, h);
}

// Records a Checkout Session if (and only if) Stripe says it is complete and paid. Used by both functions below.
// A coupon that takes the price to A$0 leaves nothing to pay: Stripe then says no_payment_required, with no PaymentIntent.
export function sessionPaid(s: any): boolean {
  return !!s && s.object === 'checkout.session' && s.status === 'complete'
    && (s.payment_status === 'paid' || (s.payment_status === 'no_payment_required' && s.mode === 'payment' && s.amount_total === 0))
    && s.metadata && typeof s.metadata.product_id === 'string';
}
async function record(d: Deps, s: any, source: 'checkout' | 'webhook') {
  return d.rpc('pb_record_purchase', {
    p_session_id: s.id,
    p_product_id: s.metadata.product_id,
    p_email: (s.customer_details && s.customer_details.email) || s.customer_email || null,
    p_amount_cents: typeof s.amount_total === 'number' ? s.amount_total : 0,
    p_currency: s.currency || 'aud',
    p_livemode: !!s.livemode,
    p_payment_intent: typeof s.payment_intent === 'string' ? s.payment_intent : (s.payment_intent && s.payment_intent.id) || null,
    p_source: source,
  });
}
async function claimToLink(d: Deps, args: { p_token: string | null; p_session_id: string | null }) {
  const c = await d.rpc('pb_claim_download', args);
  if (!c || !c.ok) return { ok: false, reason: (c && c.reason) || 'not_found', title: c && c.title,
    downloads: c && c.downloads, max_downloads: c && c.max_downloads, expires_at: c && c.expires_at };
  // one file, several (a set), or none (a piece: a page it opens). Before migration Q the answer held one file_path.
  const files = Array.isArray(c.files) ? c.files : c.file_path ? [{ title: c.title, path: c.file_path, name: c.download_name }] : [];
  const links: { title: string; url: string }[] = [];
  for (const f of files) {
    const url = await d.signUrl(f.path, f.name);
    if (!url) return { ok: false, reason: 'file' };
    links.push({ title: f.title, url });
  }
  const opens = Array.isArray(c.opens) ? c.opens : [];
  if (!links.length && !opens.length) return { ok: false, reason: 'file' };
  return { ok: true, url: links.length ? links[0].url : null, files: links, opens, title: c.title, token: c.token, test: c.test,
    downloads: c.downloads, max_downloads: c.max_downloads, expires_at: c.expires_at };
}

// ── verify-session: { session_id } (the success page) or { token } (a saved / fresh link) → a 5-minute file link ──
export async function handleVerifySession(req: Request, d: Deps): Promise<Response> {
  const h = cors(req, d.env);
  if (req.method === 'OPTIONS') return new Response('ok', { headers: h });
  if (req.method !== 'POST') return json({ ok: false, reason: 'method' }, 405, h);
  const b = await readJson(req);
  const token = b && typeof b.token === 'string' ? b.token : '';
  const sid = b && typeof b.session_id === 'string' ? b.session_id : '';
  if (token) {
    if (!TOKEN_RE.test(token)) return json({ ok: false, reason: 'not_found' }, 404, h);
    const out = await claimToLink(d, { p_token: token, p_session_id: null });
    return json(out, out.ok ? 200 : 403, h);
  }
  if (!SESSION_RE.test(sid)) return json({ ok: false, reason: 'session' }, 400, h);
  if (!d.env.STRIPE_SECRET_KEY) return json({ ok: false, reason: 'not_set_up' }, 503, h);
  if (liveBlocked(d.env) || (sid.startsWith('cs_live_') && d.env.PB_ALLOW_LIVE !== 'yes')) {
    return json({ ok: false, reason: 'live_blocked' }, 503, h);
  }
  const s = await stripe(d, 'GET', '/checkout/sessions/' + encodeURIComponent(sid));
  if (s.status === 404) return json({ ok: false, reason: 'session' }, 404, h);
  if (s.status !== 200 || !s.body) return json({ ok: false, reason: 'stripe' }, 502, h);
  if (!sessionPaid(s.body)) return json({ ok: false, reason: 'unpaid' }, 402, h);
  const rec = await record(d, s.body, 'checkout');
  if (!rec || !rec.ok) return json({ ok: false, reason: (rec && rec.reason) || 'record' }, 500, h);
  const out = await claimToLink(d, { p_token: null, p_session_id: sid });
  return json(out, out.ok ? 200 : 403, h);
}

// ── stripe-webhook: checkout.session.completed (and async_payment_succeeded), signature checked ─────────────
const enc = new TextEncoder();
function hex(buf: ArrayBuffer) { return [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join(''); }
function safeEqual(a: string, b: string) {
  if (a.length !== b.length) return false;
  let x = 0; for (let i = 0; i < a.length; i++) x |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return x === 0;
}
export async function stripeSignature(secret: string, timestamp: string, payload: string): Promise<string> {
  const key = await crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return hex(await crypto.subtle.sign('HMAC', key, enc.encode(`${timestamp}.${payload}`)));
}
export async function verifyStripeSignature(secret: string, header: string | null, payload: string, nowMs: number,
  toleranceSec = 300): Promise<boolean> {
  if (!secret || !header) return false;
  const parts = header.split(',').map(p => p.trim().split('='));
  const t = parts.find(p => p[0] === 't')?.[1];
  const v1 = parts.filter(p => p[0] === 'v1').map(p => p[1]);
  if (!t || !/^\d{1,12}$/.test(t) || !v1.length) return false;
  if (Math.abs(nowMs / 1000 - Number(t)) > toleranceSec) return false;
  const want = await stripeSignature(secret, t, payload);
  return v1.some(s => typeof s === 'string' && safeEqual(s, want));
}
export async function handleWebhook(req: Request, d: Deps): Promise<Response> {
  const h = { 'content-type': 'application/json' };
  if (req.method !== 'POST') return new Response('{"ok":false}', { status: 405, headers: h });
  const payload = await req.text();
  if (payload.length > 512 * 1024) return new Response('{"ok":false}', { status: 413, headers: h });
  const good = await verifyStripeSignature(d.env.STRIPE_WEBHOOK_SECRET || '', req.headers.get('stripe-signature'), payload, d.now());
  if (!good) return new Response('{"ok":false,"reason":"signature"}', { status: 400, headers: h });
  let ev: any; try { ev = JSON.parse(payload); } catch { return new Response('{"ok":false}', { status: 400, headers: h }); }
  if (ev.livemode && d.env.PB_ALLOW_LIVE !== 'yes') {
    return new Response('{"ok":true,"ignored":"live"}', { status: 200, headers: h });
  }
  if (ev.type !== 'checkout.session.completed' && ev.type !== 'checkout.session.async_payment_succeeded') {
    return new Response('{"ok":true,"ignored":"type"}', { status: 200, headers: h });
  }
  const s = ev.data && ev.data.object;
  if (!sessionPaid(s)) return new Response('{"ok":true,"ignored":"unpaid"}', { status: 200, headers: h });
  const rec = await record(d, s, 'webhook');
  if (!rec || !rec.ok) {
    d.log?.('webhook: record', rec && rec.reason);
    // a session for a product we do not know is not retried; anything else is (Stripe retries on 5xx)
    return new Response(JSON.stringify({ ok: false, reason: rec && rec.reason }), { status: rec && rec.reason === 'product' ? 200 : 500, headers: h });
  }
  return new Response(JSON.stringify({ ok: true, created: rec.created }), { status: 200, headers: h });
}

// ── the real outside world, for Deno on Supabase (not used by the tests) ────────────────────────────────────
export function denoDeps(getEnv: (k: string) => string | undefined): Deps {
  const SB = (getEnv('SUPABASE_URL') || '').replace(/\/+$/, '');
  const SERVICE = getEnv('SUPABASE_SERVICE_ROLE_KEY') || '';
  const sbHeaders = { apikey: SERVICE, authorization: 'Bearer ' + SERVICE, 'content-type': 'application/json' };
  return {
    env: {
      STRIPE_SECRET_KEY: getEnv('STRIPE_SECRET_KEY'),
      STRIPE_WEBHOOK_SECRET: getEnv('STRIPE_WEBHOOK_SECRET'),
      SITE_URL: getEnv('SITE_URL'),
      PB_ALLOW_LIVE: getEnv('PB_ALLOW_LIVE'),
    },
    fetch: (u, i) => fetch(u, i),
    rpc: async (fn, args) => {
      const r = await fetch(`${SB}/rest/v1/rpc/${fn}`, { method: 'POST', headers: sbHeaders, body: JSON.stringify(args) });
      if (!r.ok) { console.error('rpc', fn, r.status); return null; }
      return r.json();
    },
    signUrl: async (path, name) => {
      const r = await fetch(`${SB}/storage/v1/object/sign/pb-products/${path.split('/').map(encodeURIComponent).join('/')}`,
        { method: 'POST', headers: sbHeaders, body: JSON.stringify({ expiresIn: 300 }) });
      if (!r.ok) { console.error('sign', r.status); return null; }
      const j = await r.json();
      const rel = j.signedURL || j.signedUrl;
      if (!rel) return null;
      return `${SB}/storage/v1${rel}${rel.includes('?') ? '&' : '?'}download=${encodeURIComponent(name)}`;
    },
    now: () => Date.now(),
    log: (...a) => console.error(...a),
  };
}
