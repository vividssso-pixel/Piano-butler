// Phase R: lesson.html lists the server's real lesson dates (moves, one-offs) and asks about exactly those. Made-up data.
//   node t-r.js <lesson html> <width>
const { chromium } = require('playwright'); const path = require('path');
const FILE = path.resolve(process.argv[2]), W = +(process.argv[3] || 390);
const TOK = 'a'.repeat(40);
let pass = 0, fail = 0; const ok = (c, m) => { if (c) { pass++; console.log('PASS', m); } else { fail++; console.log('FAIL', m); } };
const sydDay = (k) => new Intl.DateTimeFormat('en-CA', { timeZone: 'Australia/Sydney' }).format(new Date(Date.now() + k * 864e5));
async function open(b, info) {
  const ctx = await b.newContext({ viewport: { width: W, height: 900 }, locale: 'en-AU', timezoneId: 'Australia/Sydney' });
  const p = await ctx.newPage(); const errs = [], calls = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.route('**/*', async r => {
    const u = r.request().url();
    if (u.startsWith('http://pb.test/lesson.html')) return r.fulfill({ path: FILE, contentType: 'text/html' });
    const m = /\/rest\/v1\/rpc\/(\w+)/.exec(u);
    if (m) {
      const body = JSON.parse(r.request().postData() || '{}'); calls.push({ fn: m[1], body });
      if (m[1] === 'pb_lesson_info') return r.fulfill({ json: info });
      if (m[1] === 'pb_lesson_request') return r.fulfill({ json: { ok: true, in_time: true, hours_before: 100 } });
      if (m[1] === 'pb_avail_get') return r.fulfill({ json: { ok: true, from: 'none', avail: null } });
      if (m[1] === 'pb_offer_get') return r.fulfill({ json: { ok: true, offers: [] } });
      return r.fulfill({ status: 404, json: {} });
    }
    return r.fulfill({ status: 204, body: '' });
  });
  await p.goto('http://pb.test/lesson.html#k=' + TOK); await p.waitForTimeout(700);
  return { ctx, p, errs, calls };
}
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const d1 = sydDay(4), d2 = sydDay(11), d3 = sydDay(13);
  const base = { name: 'Isla', lessons: [{ day: 'Wednesday', time: '09:30' }], minutes: 30, notice_hours: 48, server_time: new Date().toISOString(), no_slot: false };
  let o = await open(b, { ...base, sessions: [{ date: d1, time: '09:30', slot: 1 }, { date: d2, time: '08:30', slot: 1 }, { date: d3, time: '18:10', slot: 0 }, { date: 'bad' }, null] });
  const rows = await o.p.$$eval('#lessons .les', x => x.map(e => e.textContent.replace(/\s+/g, ' ')));
  const lab = (ymd) => { const d = new Date(ymd + 'T12:00:00'); return d.getDate() + '' + ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][d.getMonth()]; };
  ok(rows.length === 3, 'with sessions: exactly the three real lessons (bad entries skipped) ' + JSON.stringify(rows));
  ok(rows[1] && rows[1].includes(lab(d2)) && /8:30 am/.test(rows[1]) && rows[2] && /6:10 pm/.test(rows[2]), 'the moved lesson at 8:30 am and the one-off at 6:10 pm, in date order');
  ok(o.errs.length === 0, 'no page errors ' + o.errs.join('|'));
  await o.p.screenshot({ path: 'r-lesson-' + W + '.png', fullPage: true });
  // ask about the moved lesson: the request carries its real date and time
  await o.p.locator('#lessons .les').nth(1).click(); await o.p.waitForTimeout(300);
  const kind = o.p.locator('[data-kind="move"], button:has-text("Change the time")').first();
  if (await kind.count()) { await kind.click(); await o.p.waitForTimeout(200); }
  const send = o.p.locator('#send, button:has-text("Send")').first();
  if (await send.count()) { await send.click(); await o.p.waitForTimeout(500); }
  const rq = o.calls.find(c => c.fn === 'pb_lesson_request');
  const when = rq ? new Intl.DateTimeFormat('en-CA', { timeZone: 'Australia/Sydney', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hour12: false }).format(new Date(rq.body.p_lesson_at)) : '';
  ok(rq && when.startsWith(d2) && /08:30/.test(when), 'a request for the moved lesson is for ' + d2 + ' 08:30 (' + when + ')');
  await o.ctx.close();
  // before phase R (no sessions): the usual Wednesdays, as before
  o = await open(b, base);
  const rows2 = await o.p.$$eval('#lessons .les', x => x.map(e => e.textContent));
  ok(rows2.length === 4 && rows2.every(t => /Wed/.test(t)), 'no sessions (before phase R): the next four Wednesdays as before');
  await o.ctx.close();
  // no sessions ahead (all empty): the page says so and does not fall back to Wednesdays
  o = await open(b, { ...base, sessions: [] });
  ok(await o.p.$$eval('#lessons .les', x => x.length) === 0, 'an empty list stays empty (no guessed Wednesdays)');
  await o.ctx.close();
  console.log(`\n${pass} passed, ${fail} failed`); await b.close();
})();
