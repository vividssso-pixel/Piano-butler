const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const out = {};
  for (const v of ['orig', 'new']) {
    const pg = await b.newPage(); const errs = []; pg.on('pageerror', e => errs.push(String(e)));
    await pg.goto('file://' + __dirname + '/' + v + '-test.html');
    out[v] = await pg.evaluate(() => {
      const st = { ...STUDIO_DEFAULT, bsb: "1", account: "2" }, r = {};
      const logsT2 = [{ studentId: "a", type: "cancelled", reason: "teacher", date: "2027-02-04" }, { studentId: "a", type: "cancelled", reason: "teacher", date: "2027-02-08" }, { studentId: "a", type: "cancelled", reason: "teacher", date: "2027-02-11" },
                      { studentId: "b", type: "cancelled", reason: "teacher", date: "2027-02-05" }, { studentId: "c", type: "cancelled", reason: "teacher", date: "2027-02-03" }];
      for (const s of STUDENTS) for (const k of ["2027-T1", "2027-T2"]) {
        const c = feeCalc(s, k, st, logsT2);
        r[s.id + k] = { lessons: c.lessons, sub: c.lessonSub, total: c.total, credits: c.credits, split: !!c.split, lines: c.lines && c.lines.map(x => [x.day, x.n, x.rate, x.amount, x.credits]),
          msg: feeMsg("invoice", s, c, k, st, "27T1-01", "").split("\n").slice(1, 5).join(" | ") };
      }
      // hand-set counts
      const a2 = { ...STUDENTS[0], invoices: { "2027-T1": { lessonsSet1: 8, lessonsSet2: 10 } } }; const ca = feeCalc(a2, "2027-T1", st, []);
      r.handset = [ca.lessons, ca.lessonSub, ca.lines && ca.lines.map(x => x.set)];
      // month view for comparison (sum of Feb + Mar + Jan + Apr inside T1)
      r.months = ["2027-01", "2027-02", "2027-03", "2027-04"].map(m => feeMonthRow(STUDENTS[0], m, st, {}).amount);
      return r;
    });
    out[v].errs = errs; await pg.close();
  }
  console.log(JSON.stringify(out, null, 1));
  await b.close();
})();
