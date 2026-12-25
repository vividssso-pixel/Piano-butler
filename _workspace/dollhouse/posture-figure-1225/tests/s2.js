// stage 2: every posture drawing in the app. DIR=L57 W=390 [KO=1] node pen/s2.js
const pw = require('playwright'); const { mk } = require('../lad.js');
const W = +(process.env.W || 390), KO = !!process.env.KO, sfx = `${W}${KO ? '-ko' : ''}`;
(async () => { const b = await pw.chromium.launch(); let bad = 0; const note = (ok, m) => { if (!ok) { bad++; console.log('FAIL', m); } };
  const open = async (url) => { const o = await mk(b, W); await o.p.goto('http://pb.test' + url + (KO ? '&lang=ko' : '')); await o.p.waitForTimeout(4200);
    if (KO) { const kb = await o.p.$('button:has-text("한국어")'); if (kb) { await kb.click(); await o.p.waitForTimeout(1300); } } return o; };
  const base = async (o, name) => { const side = await o.p.evaluate(() => document.documentElement.scrollWidth - innerWidth); note(o.errs.length === 0, name + ' errors: ' + o.errs.slice(0, 2).join(' | ')); note(side <= 0, name + ' sideways ' + side); };
  { // the stool: side and front
    const o = await open('/drills.html?tool=sit-check&teacher=1'); await base(o, 'sit');
    await (await o.p.$('[data-pen-sit]')).screenshot({ path: `pen/s2-sit-side-${sfx}.png` });
    await o.p.click(`[data-pen-sit] button:has-text("${KO ? '앞에서' : 'Front view'}")`); await o.p.waitForTimeout(500);
    const rng = await o.p.$('[data-pen-sit] input[type=range]'); 
    for (const v of [5, 45, 95]) { await rng.evaluate((el, v) => { const set = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set; set.call(el, v); el.dispatchEvent(new Event('input', { bubbles: true })); }, v); await o.p.waitForTimeout(250); await (await o.p.$('[data-pen-sit] [role=img]')).screenshot({ path: `pen/s2-front-${v}-${sfx}.png` }); }
    await (await o.p.$('[data-pen-sit]')).screenshot({ path: `pen/s2-sit-front-${sfx}.png` });
    await base(o, 'front'); await o.ctx.close(); }
  { const o = await open('/drills.html?tool=arm-moves&teacher=1'); await base(o, 'warm');
    const n = await o.p.evaluate(() => document.querySelectorAll('[data-warm]').length); note(n === 6, 'six warm-ups: ' + n);
    for (const t of [0, 700, 1500]) { await o.p.waitForTimeout(t ? 800 : 0); await (await o.p.$('[data-warmups]')).screenshot({ path: `pen/s2-warm-${sfx}-${t}.png` }); }
    await base(o, 'warm after'); await o.ctx.close(); }
  { const o = await open('/drills.html?tool=finger-numbers&teacher=1'); await base(o, 'fing');
    const f = await o.p.$$('[data-finger-numbers] [data-f]'); note(f.length === 20, 'finger tap areas: ' + f.length);
    await o.p.click('[data-finger-numbers] [role=group]:first-of-type [data-f="4"]:not([fill="transparent"])', { force: true }).catch(e => note(false, 'tap finger: ' + e.message.slice(0, 80))); await o.p.waitForTimeout(300);
    const lit = await o.p.evaluate(() => [...document.querySelectorAll('[data-finger-numbers] [data-f][fill="#e4572e"]')].map(x => x.getAttribute('data-f') + '@' + x.closest('[role=group]').getAttribute('aria-label')).join(','));
    console.log('  lit after tapping the left hand finger 4:', lit); note(/^4@/.test(lit), 'lit finger');
    await (await o.p.$('[data-finger-numbers]')).screenshot({ path: `pen/s2-fing-${sfx}.png` }); await o.ctx.close(); }
  { const o = await open('/drills.html?tool=hand-shape&teacher=1'); await base(o, 'hand'); await (await o.p.$('[data-round-hand]')).screenshot({ path: `pen/s2-hand-${sfx}.png` }); await o.ctx.close(); }
  for (const lv of [1, 2, 3]) { const o = await open(`/drills.html?drill=posture-hands&tab=drill&level=${lv}`); await base(o, 'drill ' + lv);
    const art = await o.p.evaluate(() => [...document.querySelectorAll('[data-art]')].map(x => x.getAttribute('data-art') + ':' + (x.querySelector('svg pattern[id$="pa"]') ? 'new' : x.querySelector('[data-f]') ? 'hand' : 'old')).join(' '));
    console.log('  drill level', lv, art); note(/new|hand/.test(art) && !/old/.test(art), 'drill picture ' + lv);
    const card = await o.p.$('.pb-main .card') || await o.p.$('.card'); await card.screenshot({ path: `pen/s2-drill-${lv}-${sfx}.png` }); await o.ctx.close(); }
  await b.close(); console.log(bad ? 'FAILED ' + bad : 'ALL OK'); })();
