// Studio L1: lesson.html shows her CURRENT policy (2 days' notice) by default; ?policy=new or NEW_POLICY_FROM shows 2027's.
// node t-l1.js <lesson html> <width>     Made-up data, stubbed Supabase, Sydney clock.
const { chromium } = require('playwright'); const path = require('path');
const FILE = path.resolve(process.argv[2]), W = +(process.argv[3] || 390), TOK = 'a'.repeat(40);
let fail = 0; const ok = (c, m) => { if (!c) fail++; console.log((c ? 'OK   ' : 'FAIL ') + m); };
const DN = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
// a weekday 1 day ahead (under 48 h) and the lesson at 23:30 so it is still ahead today; the list's first is then under 2 days
const tom = DN[(new Date(new Date().toLocaleString('en-US', { timeZone: 'Australia/Sydney' })).getDay() + 1) % 7];
async function open(b, q = '') {
  const ctx = await b.newContext({ viewport: { width: W, height: 900 }, locale: 'en-AU', timezoneId: 'Australia/Sydney' });
  const p = await ctx.newPage(); const errs = [], calls = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.route('**/*', async r => {
    const u = r.request().url();
    if (u.startsWith('http://pb.test/lesson.html')) return r.fulfill({ path: FILE, contentType: 'text/html' });
    const m = /\/rest\/v1\/rpc\/(\w+)/.exec(u);
    if (m) { const body = JSON.parse(r.request().postData() || '{}'); calls.push({ fn: m[1], body });
      if (m[1] === 'pb_lesson_info') return r.fulfill({ json: { name: 'Mia', lessons: [{ day: tom, time: '23:30' }], minutes: 30, server_time: new Date().toISOString() } });
      if (m[1] === 'pb_lesson_request') { const h = (new Date(body.p_lesson_at) - Date.now()) / 36e5; return r.fulfill({ json: { ok: true, in_time: h >= 48, hours_before: Math.round(h * 10) / 10 } }); }
      return r.fulfill({ status: 404, json: {} }); }
    return r.fulfill({ status: 204, body: '' });
  });
  await p.goto('http://pb.test/lesson.html' + q + '#k=' + TOK); await p.waitForTimeout(700);
  return { ctx, p, errs, calls };
}
const txt = (p, s) => p.textContent(s);
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  let o = await open(b);
  ok(await o.p.isVisible('#polOld') && await o.p.isHidden('#polNew'), 'current policy box shown, 2027 box hidden');
  ok((await txt(o.p, '#polOld')).includes('2 days’ notice (48 hours)'), 'policy says 2 days’ notice');
  const tags = await o.p.$$eval('#lessons .les .tag', x => x.map(e => e.textContent));
  ok(tags[0] === 'Under 2 days' && tags.slice(1).every(t => t === '2 days’ notice'), 'first lesson Under 2 days, the rest 2 days’ notice (' + tags.join(' | ') + ')');
  // late lesson: change the time
  await o.p.click('#lessons .les >> nth=0'); ok(await o.p.isVisible('#o-move'), 'three choices: online, change the time, miss');
  await o.p.click('#o-move'); ok((await txt(o.p, '#answer')).includes('less than 2 days away') && (await txt(o.p, '#answer')).includes('full lesson fee'), 'late change: full fee, no make-up, said before sending');
  ok((await txt(o.p, '#send')) === 'Send anyway', 'late change: button says Send anyway');
  await o.p.click('#send'); await o.p.waitForTimeout(300);
  ok(o.calls.some(c => c.fn === 'pb_lesson_request' && c.body.p_kind === 'move'), 'sent as kind move');
  ok((await txt(o.p, '#done')).includes('Less than 2 days’ notice. Full fee, no make-up.'), 'record: the server said under 2 days');
  await o.p.screenshot({ path: `l1-late-${W}.png`, fullPage: true });
  // in time: the second lesson, change the time
  await o.p.click('#again'); await o.p.click('#lessons .les >> nth=1'); await o.p.click('#o-move');
  ok((await txt(o.p, '#answer')).includes('That’s in time') && (await txt(o.p, '#noteLabel')) === 'Times that suit you', 'in time change: answer and "Times that suit you" note');
  await o.p.fill('#note', 'Tuesday after 4'); await o.p.click('#send'); await o.p.waitForTimeout(300);
  ok((await txt(o.p, '#done')).includes('In time (2 days’ notice or more).'), 'record: in time');
  await o.p.click('#again'); await o.p.click('#lessons .les >> nth=1'); await o.p.click('#o-miss');
  ok((await txt(o.p, '#answer')).includes('I will offer another time or an online lesson'), 'in time miss: another time or online offered');
  await o.p.locator('#pickBox').screenshot({ path: `l1-list-${W}.png` });
  const sw = await o.p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  ok(sw <= 0 && o.errs.length === 0, 'no sideways scroll, no errors ' + o.errs.join('|'));
  await o.ctx.close();
  // the 2027 policy, as it will look
  o = await open(b, '?policy=new');
  ok(await o.p.isHidden('#polOld') && await o.p.isVisible('#polNew'), '?policy=new: 2027 box');
  await o.p.click('#lessons .les >> nth=1'); ok(await o.p.isHidden('#o-move'), '?policy=new: no Change the time');
  const t2 = await o.p.$$eval('#lessons .les .t span', x => x.map(e => e.textContent));
  ok(t2[1].startsWith('Online possible: ask by'), '?policy=new: online by 2 hours');
  ok(o.errs.length === 0, '?policy=new: no errors');
  await o.ctx.close();
  // the switch date in the past turns the 2027 policy on by itself
  const fs = require('fs'); const tmp = FILE.replace(/\.html$/, '-sw.html');
  fs.writeFileSync(tmp, fs.readFileSync(FILE, 'utf8').replace("var NEW_POLICY_FROM = '';", "var NEW_POLICY_FROM = '2026-01-01';"));
  const F0 = FILE; module.exports = 0;
  o = await (async () => { const ctx = await b.newContext({ viewport: { width: W, height: 900 }, timezoneId: 'Australia/Sydney' }); const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.route('**/*', r => { const u = r.request().url(); if (u.startsWith('http://pb.test/')) return r.fulfill({ path: tmp, contentType: 'text/html' });
      if (/pb_lesson_info/.test(u)) return r.fulfill({ json: { name: 'Mia', lessons: [{ day: tom, time: '23:30' }], minutes: 30, server_time: new Date().toISOString() } }); return r.fulfill({ status: 404, json: {} }); });
    await p.goto('http://pb.test/lesson.html#k=' + TOK); await p.waitForTimeout(700); return { ctx, p, errs }; })();
  ok(await o.p.isVisible('#polNew') && await o.p.isHidden('#polOld'), 'NEW_POLICY_FROM in the past: 2027 policy by itself');
  await o.ctx.close(); fs.unlinkSync(tmp);
  console.log(fail ? 'FAILED ' + fail : 'ALL OK'); await b.close();
})();
