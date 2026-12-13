const { openPage, pw } = require('./open.js');
(async () => { const b = await pw.chromium.launch();
 for (const [dir, tag] of [['/home/claude/mw/p0','before'],['/home/claude/mw/p1','after']]) for (const w of [390, 1280]) {
  const { ctx, p, errs } = await openPage(b, dir, w, 900, { url: 'practise.html', sel: 'img[src*=metronome]', dsf: 2 });
  const el = await p.$('img[src*=metronome]'); const item = await el.evaluateHandle(e => e.closest('.item') || e.parentElement.parentElement);
  const info = await p.evaluate(e => ({ nat: [e.naturalWidth, e.naturalHeight], shown: [e.getBoundingClientRect().width, e.getBoundingClientRect().height].map(Math.round), sideways: document.documentElement.scrollWidth - innerWidth }), el);
  await item.asElement().screenshot({ path: `pics/card-${tag}-${w}.png` }); console.log(tag, w, JSON.stringify(info), errs); await ctx.close(); }
 await b.close(); })();
