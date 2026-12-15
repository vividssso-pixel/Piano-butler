const B = require('@babel/standalone'), fs = require('fs');
// Studio F18: every text/babel block (F18 has its own block before the main one)
for (const f of process.argv.slice(2)) { const h = fs.readFileSync(f, 'utf8'); let a = 0, i = 0;
  while ((a = h.indexOf('<script type="text/babel">', a)) >= 0) { const b = h.indexOf('</script>', a); i++;
    try { B.transform(h.slice(a + 26, b), { presets: [['react', { runtime: 'classic' }]] }); console.log(f, 'block', i, 'JSX OK'); } catch (e) { console.log(f, 'block', i, 'ERROR', e.message.slice(0, 400)); }
    a = b; } }
