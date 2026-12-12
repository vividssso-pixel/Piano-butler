// F9 -> F10, term view: with no GST anywhere the term invoices are the same (sample students)
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const o = {};
  for (const v of ['orig', 'new']) { const pg = await b.newPage(); const errs=[]; pg.on('pageerror', e => errs.push(String(e)));
    await pg.goto('file://' + __dirname + '/' + v + '-test.html');
    o[v] = await pg.evaluate(() => { const st = { ...STUDIO_DEFAULT, gst: false, bsb: "1", account: "2" }, r = {};
      const logs = [{ studentId: "a", type: "cancelled", reason: "teacher", date: "2027-02-04" }, { studentId: "c", type: "cancelled", reason: "teacher", date: "2027-02-03" }];
      for (const s0 of STUDENTS) { const s = { ...s0, gstMode: undefined }; for (const k of ["2027-T1", "2027-T2", "2027-T3"]) { const c = feeCalc(s, k, st, logs);
        r[s.id + k] = [c.lessons, c.lessonSub, c.sub, c.gst, c.total, feeMsg("invoice", s, c, k, st, "27T1-01", ""), feeMsg("reminder", s, c, k, st, "27T1-01", "")]; } }
      r.no = feeNextNo(STUDENTS, "2027-T1"); return r; }); o[v+'E']=errs; await pg.close(); }
  let diff = 0; for (const k in o.orig) if (JSON.stringify(o.orig[k]) !== JSON.stringify(o.new[k])) { diff++; console.log('DIFF', k, JSON.stringify(o.orig[k]), JSON.stringify(o.new[k])); }
  console.log('keys', Object.keys(o.orig).length, 'diff', diff, o.origE, o.newE); await b.close(); })();
