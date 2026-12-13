const B = require('@babel/standalone'), fs = require('fs');
for (const f of process.argv.slice(2)) { const h = fs.readFileSync(f, 'utf8'); const a = h.indexOf('<script type="text/babel">'), b = h.indexOf('</script>', a);
  try { B.transform(h.slice(a + 26, b), { presets: [['react', { runtime: 'classic' }]] }); console.log(f, 'JSX OK'); } catch (e) { console.log(f, 'ERROR', e.message.slice(0, 400)); } }
