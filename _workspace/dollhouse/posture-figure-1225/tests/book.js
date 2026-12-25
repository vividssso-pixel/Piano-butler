// the chapter's own books in the app (teacher's): Lesson Book, Workbook, Teacher copy, and the lesson on screen
const pw = require('playwright'); const { mk } = require('../lad.js');
(async () => { const b = await pw.chromium.launch(); let bad = 0;
  for (const [name, url, w] of [['lesson', '/drills.html?book=lesson&ch=posture-hands', 1100], ['work', '/drills.html?book=work&ch=posture-hands', 1100], ['teacher', '/drills.html?book=teacher&ch=posture-hands', 1100], ['learn', '/drills.html?drill=posture-hands&tab=learn&teacher=1', 390], ['mk', '/drills.html?tool=mk-pianist&teacher=1', 390], ['align', '/drills.html?tool=arm-alignment&teacher=1', 390], ['friends', '/drills.html?tool=finger-friends&teacher=1', 390], ['check', '/drills.html?tool=posture-check&teacher=1', 390], ['lesson-ko', '/drills.html?book=lesson&ch=posture-hands&lang=ko', 1100]]) {
    const { ctx, p, errs } = await mk(b, w); await p.goto('http://pb.test' + url); await p.waitForTimeout(5500);
    const info = await p.evaluate(() => ({ h: document.documentElement.scrollHeight, art: [...document.querySelectorAll('[data-art]')].map(x => x.getAttribute('data-art') + (x.querySelector('svg pattern[id$="pa"], svg [data-f]') || /pbfc/.test(x.innerHTML) ? '' : '(old)')).join(' '), live: document.querySelectorAll('svg pattern[id$="pa"]').length, side: document.documentElement.scrollWidth - innerWidth }));
    console.log(name.padEnd(10), JSON.stringify(info).slice(0, 700), errs.slice(0, 2).join(' | ')); if (errs.length) bad++;
    await p.screenshot({ path: `pen/book-${name}.png`, fullPage: true }); await ctx.close(); }
  await b.close(); console.log(bad ? 'ERRORS ' + bad : 'no errors'); })();
