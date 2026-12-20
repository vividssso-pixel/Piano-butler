// The beat box against the score: no edge of it may cut a word, a finger number, a note or a bar line. node t-box.js <base url>
// Every beat of every line, on every score of the page, at three widths, with six fonts for the words (the reader's device picks the font).
const { chromium } = require('playwright');
(async () => {
  const br = await chromium.launch(); let bad = 0, n = 0;
  for (const w of [320, 390, 1280]) {
    const p = await br.newPage({ viewport: { width: w, height: 900 } }); await p.route(/googletagmanager/, r => r.abort());
    await p.goto(process.argv[2] + '/analysis/twinkle-twinkle-little-star.html'); await p.waitForTimeout(300);
    for (const ff of ['Inter', 'Arial', 'DejaVu Sans', 'Roboto', 'Noto Sans', 'serif']) for (let tab = 0; tab < 3; tab++) {
      await p.click('.ptab[data-p="' + tab + '"]');
      const r = await p.evaluate(ff => { const out = []; let n = 0; document.querySelectorAll('svg.eng text').forEach(t => t.setAttribute('font-family', ff));
        document.querySelectorAll('#wholeTop .fr,.piece .fr,.rhy .fr,#pscore .fr').forEach(f => { const li = +f.dataset.l, E = D.edges[li], top = f.querySelector('svg').getBoundingClientRect().top, g = [];
          f.querySelectorAll('svg text,svg path,svg rect,svg polygon').forEach(t => { const b = t.getBoundingClientRect(); if (b.width && b.height > 0 && b.width < f.offsetWidth * .5) g.push([t.textContent.trim() || (t.closest('.nh') ? 'note' : t.tagName), b.left, b.right, b.top, b.bottom]) });
          const e = document.createElement('div'); e.className = 'bbx'; f.appendChild(e);
          for (let q = 0; q < 8; q++) { e.className = 'bbx' + (q % 4 ? '' : ' one'); e.style.left = E[q][0] + '%'; e.style.width = E[q][1] - E[q][0] + '%'; const B = e.getBoundingClientRect(); n++;
            g.forEach(a => { const x0 = a[1] + .3, x1 = a[2] - .3; if ([B.left, B.right].some(x => x > x0 && x < x1)) out.push('line ' + (li + 1) + ' beat ' + (q + 1) + ' side cuts ' + a[0]);
              if (x0 > B.left && x1 < B.right && (a[3] < B.top - .3 || (a[0].length < 6 && a[4] > B.bottom + 1.5))) out.push('line ' + (li + 1) + ' beat ' + (q + 1) + ' top or foot cuts ' + a[0]) }) }
          e.remove() }); return { out, n } }, ff);
      n += r.n; bad += r.out.length; if (r.out.length) console.log(w, ff, [...new Set(r.out)].join(' | ')) }
    await p.close() }
  console.log(n + ' boxes, ' + (bad ? bad + ' CUTS' : 'no cut: ALL OK')); await br.close(); process.exit(bad ? 1 : 0)
})();
