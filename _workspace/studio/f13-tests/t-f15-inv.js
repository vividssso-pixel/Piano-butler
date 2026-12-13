// Every single student's printed invoice and message, F14 file against F15 file (month and term; a two-rate student; GST incl/add)
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js');
function data() { const d = db(); const ex = (id, f) => { const r = d.students.find(x => x.id === id); const e = JSON.parse(r.extra); f(e); r.extra = JSON.stringify(e); };
  ex('s1', e => { e.visit = true; e.visitFee = 20; e.payBy = 'cash'; e.payer = 'Dana P'; }); ex('s2', e => { e.gstMode = 'incl'; });
  const r = d.students.find(x => x.id === 's7'); r.lesson_day2 = 'Thursday'; r.lesson_time2 = '16:00'; ex('s7', e => { e.lessonsPerWeek = 2; e.fee2 = 30; e.invoices = { '2027-03': { extras: [{ label: 'Book', amount: 12 }] } }; }); return d; }
(async () => { const b = await chromium.launch(); const res = {};
  for (const f of ['base.html', 'new.html']) { const { p } = await open(b, f, { db: data(), studio }); const o = [];
    await p.evaluate(() => { window.__w = []; window.open = () => { const doc = { html: '', write(h) { this.html += h; }, close() {} }; window.__w.push(doc); return { document: doc }; }; });
    await p.evaluate(() => { const st = { ...STUDIO_DEFAULT, business: 'S', bsb: '1', account: '2', bankName: 'B' }, list = window.__DB.students.map(rowToStudent), t = Object.keys(st.terms).sort()[0];
      list.forEach(s => { [feeCalcMonth(s, '2027-03', st, {}), feeCalc(s, t, st, [])].forEach((c, i) => { const k = i ? t : '2027-03'; feeOpenInvoice(s, c, k, st, 'N1');
        ['invoice', 'reminder', 'pause', 'receipt'].forEach(m => window.__w.push({ html: feeMsg(m, s, c, k, st, 'N1', 'L') })); }); }); });
    res[f] = await p.evaluate(() => window.__w.map(x => x.html)); console.log(f, res[f].length, 'documents'); }
  const a = res['base.html'], n = res['new.html']; let d = 0; a.forEach((x, i) => { if (x !== n[i]) { d++; console.log('DIFF', i); } });
  console.log(d ? 'INVOICES DIFFER ' + d : 'ALL ' + a.length + ' INVOICES AND MESSAGES IDENTICAL'); await b.close(); })();
