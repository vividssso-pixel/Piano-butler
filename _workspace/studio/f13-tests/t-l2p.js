// Studio L2: lesson.html, "From when?" + no guarantee, the teacher's offer with Yes / No. Stubbed Supabase, made-up data.
// node t-l2p.js <lesson html> <width>
const { chromium } = require('playwright'); const path = require('path');
const FILE = path.resolve(process.argv[2]), W = +(process.argv[3] || 390), TOK = 'a'.repeat(40);
let fail = 0; const ok = (c, m) => { if (!c) fail++; console.log((c ? 'OK   ' : 'FAIL ') + m); };
async function open(b, { offers = 'one', terms = true, answer, noSlot = false } = {}) {
  const ctx = await b.newContext({ viewport: { width: W, height: 900 }, locale: 'en-AU', timezoneId: 'Australia/Sydney' });
  const p = await ctx.newPage(); const errs = [], calls = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.route('**/*', async r => {
    const u = r.request().url();
    if (u.startsWith('http://pb.test/lesson.html')) return r.fulfill({ path: FILE, contentType: 'text/html' });
    const m = /\/rest\/v1\/rpc\/(\w+)/.exec(u);
    if (m) { const body = JSON.parse(r.request().postData() || '{}'); calls.push({ fn: m[1], body });
      if (m[1] === 'pb_lesson_info') return r.fulfill({ json: { name: 'Mia', no_slot: noSlot, lessons: noSlot ? [] : [{ day: 'Monday', time: '16:00' }], minutes: 30, server_time: new Date().toISOString(),
        off: terms ? { terms: [{ start: '2027-01-28', end: '2027-04-09', name: 'Term 1, 2027' }, { start: '2027-04-27', end: '2027-07-02', name: 'Term 2, 2027' }], days: [], closed: [] } : undefined } });
      if (m[1] === 'pb_avail_get') return r.fulfill({ json: { ok: true, from: 'family', avail: { cells: ['Tuesday 16:00'], pref: [], note: '', from: '' } } });
      if (m[1] === 'pb_save_avail') return r.fulfill({ json: { ok: true, at: new Date().toISOString(), avail: body.p_avail } });
      if (m[1] === 'pb_offer_get') { if (offers === 'missing') return r.fulfill({ status: 404, json: { code: 'PGRST202' } });
        return r.fulfill({ json: { ok: true, offers: offers === 'one' ? [{ id: 7, day: 'Tuesday', time: '16:00', minutes: 30, from: '2027-04-27', note: 'Tuesday is free from Term 2.', status: 'sent' }] : [] } }); }
      if (m[1] === 'pb_offer_answer') return r.fulfill({ json: answer || { ok: true, status: body.p_yes ? 'yes' : 'no' } });
      return r.fulfill({ status: 404, json: {} }); }
    return r.fulfill({ status: 204, body: '' });
  });
  await p.goto('http://pb.test/lesson.html#k=' + TOK); await p.waitForTimeout(800);
  return { ctx, p, errs, calls };
}
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  let o = await open(b);
  ok(await o.p.isVisible('[data-offer="7"]'), 'the offer is at the top');
  ok((await o.p.textContent('[data-offer="7"] h3')) === 'Tuesdays 4 pm · 30 min, from Tue 27 Apr 2027', 'offer: day, time, length, from');
  await o.p.locator('#offers').screenshot({ path: `l2p-offer-${W}.png` });
  await o.p.click('[data-offer="7"] .yes'); await o.p.waitForTimeout(300);
  ok(o.calls.some(c => c.fn === 'pb_offer_answer' && c.body.p_id === 7 && c.body.p_yes === true), 'Yes sends pb_offer_answer(7, true)');
  ok((await o.p.textContent('[data-offer="7"]')).includes('Confirmed. Thank you!') && await o.p.locator('[data-offer="7"] .yes').count() === 0, 'after Yes: Confirmed, no buttons');
  // times: from when
  ok((await o.p.textContent('#tnog')).includes('not guaranteed'), 'times: "not guaranteed" line');
  const chips = await o.p.$$eval('#tfrom button', x => x.map(e => e.textContent));
  ok(chips.length === 2 && chips[1] === 'Term 2, 2027 · Tue 27 Apr', 'times: coming terms as quick choices (' + chips.join(' | ') + ')');
  await o.p.click('#tfrom button >> nth=1'); ok(await o.p.inputValue('#tfromd') === '2027-04-27', 'a term choice fills the date');
  await o.p.click('#tsave'); await o.p.waitForTimeout(300);
  const sv = o.calls.find(c => c.fn === 'pb_save_avail');
  ok(sv && sv.body.p_avail.from === '2027-04-27' && sv.body.p_avail.cells[0] === 'Tuesday 16:00', 'save sends from');
  ok((await o.p.textContent('#tsaved')).includes('I will offer it here'), 'saved line: I will offer it here');
  await o.p.locator('#times').screenshot({ path: `l2p-times-${W}.png` });
  const sw = await o.p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  ok(sw <= 0 && o.errs.length === 0, 'no sideways scroll, no errors ' + o.errs.join('|'));
  await o.ctx.close();
  o = await open(b); await o.p.click('[data-offer="7"] .no'); await o.p.waitForTimeout(300);
  ok((await o.p.textContent('[data-offer="7"]')).includes('You said no'), 'No: "You said no. I will look for another time."');
  await o.ctx.close();
  o = await open(b, { offers: 'missing', terms: false });
  ok(await o.p.isHidden('#offers') && o.errs.length === 0, 'no migration L: no offer box, no errors');
  ok(await o.p.locator('#tfrom button').count() === 0 && await o.p.isVisible('#tfromd'), 'no terms (no phase K): a date box only');
  await o.ctx.close();
  // Studio M3: no lesson time yet
  o = await open(b, { noSlot: true });
  ok((await o.p.textContent('h1')).startsWith('Lesson times for') && await o.p.isHidden('#pickBox') && await o.p.isHidden('#polOld') && await o.p.isHidden('#tlink'), 'no time yet: "Lesson times for", no lessons, no policy');
  ok(await o.p.isVisible('#times') && await o.p.isVisible('[data-offer="7"]'), 'no time yet: the times and the offer');
  ok((await o.p.textContent('#hsub')).includes('no regular lesson time'), 'no time yet: the welcome line');
  ok((await o.p.textContent('[data-offer="7"]')).includes('Your Yes books this time') && !(await o.p.textContent('#times .sub')).includes('different regular'), 'no time yet: offer and times worded for a family with no time');
  await o.p.screenshot({ path: `l2p-noslot-${W}.png`, fullPage: true });
  ok(o.errs.length === 0 && !o.calls.some(c => c.fn === 'pb_lesson_request'), 'no time yet: no errors, no lesson request possible');
  await o.ctx.close();
  console.log(fail ? 'FAILED ' + fail : 'ALL OK'); await b.close();
})();
