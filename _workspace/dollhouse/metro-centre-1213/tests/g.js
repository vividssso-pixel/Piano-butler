const { openPage, geom, pw } = require('./open.js');
(async () => { const dir = process.argv[2];
 for (const bn of ['chromium','webkit']) { const b = await pw[bn].launch();
  for (const w of [320,360,390,412,1280]) { const { ctx, p, errs } = await openPage(b, dir, w, 900, {touch: w<500, mobile: w<500}); console.log(bn, w, JSON.stringify(await geom(p)), errs.slice(0,2).join(' | ')); await ctx.close(); }
  await b.close(); } })();
