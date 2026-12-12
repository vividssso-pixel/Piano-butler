// With no F11 data, the month and term sums are the same before and after the patch (12 months, 4 terms, a move and a skip).
const { open, chromium } = require('./harness.js'); const { db, studio } = require('./data.js');
(async () => { const b = await chromium.launch(); const res = {};
  for (const f of ['orig.html', 'new.html']) { const d = db(); d.students.forEach(r => { const e = JSON.parse(r.extra); delete e.notConfirmed; r.extra = JSON.stringify(e); });
    d.students.push({ ...d.students[0], id: 's8', name: 'Kai Sample', lesson_day: 'Tuesday', lesson_day2: 'Thursday', lesson_time2: '17:00', extra: JSON.stringify({ startDate: '2027-02-10', fee: 50, fee2: 35, lessonsPerWeek: 2 }) });
    d.students.push({ ...d.students[0], id: 's9', name: 'Fay Sample', lesson_day: 'Thursday', extra: JSON.stringify({ startDate: '2027-01-07', fee: 55, lessonsPerWeek: 'fortnightly' }) });
    const { p } = await open(b, f, { db: d, studio, w: 1280 });
    res[f] = await p.evaluate(() => { const st = { ...STUDIO_DEFAULT }, rows = window.__DB.students.map(rowToStudent), out = [];
      const ovr = { '2027-03-08/s1/1': { day: 'Tuesday', time: '10:00' }, '2027-05-10/s2/1': { skip: true }, 'from/2027-06-07/s4/1': { day: 'Thursday', time: '15:00', fromWeek: '2027-06-07' } };
      for (const s of rows) { for (let m = 1; m <= 12; m++) { const ym = '2027-' + String(m).padStart(2, '0'); const c = feeCalcMonth(s, ym, st, ovr); out.push([s.id, ym, c.lessons, c.total]); }
        for (const t of Object.keys(st.terms)) { const c = feeCalc(s, t, st, []); out.push([s.id, t, c.lessons, c.total]); } }
      return out; });
  }
  const a = JSON.stringify(res['orig.html']), c = JSON.stringify(res['new.html']);
  console.log(res['orig.html'].length, 'sums;', a === c ? 'IDENTICAL' : 'DIFFER');
  if (a !== c) res['orig.html'].forEach((x, i) => { if (JSON.stringify(x) !== JSON.stringify(res['new.html'][i])) console.log(x, res['new.html'][i]); });
  await b.close(); })();
