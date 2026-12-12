#!/usr/bin/env python3
# Studio F9 (board item "Term invoice with two rates", after F8 eda614d): a student with two weekly lessons at two
# different rates gets ONE TERM INVOICE LINE PER LESSON SLOT, each slot's lessons x that slot's rate, so the term invoice
# agrees with the By month card (feeMonthRow). Everyone else's invoice is exactly as before.
#   - feeCalc: counts the term's lessons per slot (feeSlotDates: the same days, holidays, start date and fortnightly rule
#     as feeLessonDates); "split" only when the student has a 2nd weekly lesson AND its rate (fee2) differs from the 1st.
#     Lessons the teacher cancelled last term come off the slot whose weekday the cancelled lesson fell on (the log's date);
#     any other day comes off the 1st lesson. Hand-set counts per slot: invoices[term].lessonsSet1 / lessonsSet2
#     (lessonsSet, the one-number count, stays for everyone not split).
#   - The invoice (print / PDF), the text / email message, the Fees row (two lesson counts) and the CSV show the two lines.
#   - No database change (student.extra.invoices, as before). Nothing is sent by this change.
# python3 patch_f9.py [teacher-dashboard.html]   (each replacement must match exactly once)
import sys
p = sys.argv[1] if len(sys.argv) > 1 else 'teacher-dashboard.html'
s = open(p, encoding='utf-8').read()
def rep(old, new):
    global s
    n = s.count(old)
    if n != 1: sys.exit('expected 1, found %d: %r' % (n, old[:90]))
    s = s.replace(old, new)

# 1. feeCalc: per-slot lines when the two weekly lessons have different rates
rep('''  const fee = +s.fee || 0, lessonSub = fee * lessons, sub = Math.max(0, lessonSub + extraSum), gst = studio.gst ? sub * 0.1 : 0;
  return { term, inv, dates, credits, auto, lessons, fee, lessonSub, extras, sub, gst, total: sub + gst, first: dates[0] || term.start, lateStart: !!(s.startDate && s.startDate > term.start) };
}''',
'''  const fee = +s.fee || 0, extras_ = extras;
  // Studio F9: two weekly lessons at two rates -> one line per slot (as the By month card prices them)
  const twice = s.lessonsPerWeek == 2 && !!s.lessonDay2, fee2 = twice ? (s.fee2 === "" || s.fee2 == null ? fee : +s.fee2 || 0) : fee;
  if (twice && fee2 !== fee) {
    const [d1, d2] = feeSlotDates(s, term, studio.holidays);
    const cl = prev ? (logs || []).filter(l => String(l.studentId) === String(s.id) && l.type === "cancelled" && l.reason === "teacher" && l.date >= prev.start && l.date <= prev.end) : [];
    const on2 = (l) => { const dn = FEE_DAYS[new Date(String(l.date).slice(0, 10) + "T12:00:00").getDay()]; return dn === s.lessonDay2 && dn !== s.lessonDay; };
    const c2 = cl.filter(on2).length, c1 = cl.length - c2;
    const auto1 = Math.max(0, d1.length - c1), auto2 = Math.max(0, d2.length - c2);
    const n1 = inv.lessonsSet1 != null ? +inv.lessonsSet1 : auto1, n2 = inv.lessonsSet2 != null ? +inv.lessonsSet2 : auto2;
    const lines = [{ slot: 1, day: s.lessonDay || "", n: n1, auto: auto1, credits: c1, rate: fee, amount: n1 * fee, set: inv.lessonsSet1 != null },
                   { slot: 2, day: s.lessonDay2 || "", n: n2, auto: auto2, credits: c2, rate: fee2, amount: n2 * fee2, set: inv.lessonsSet2 != null }];
    const lessonSub = n1 * fee + n2 * fee2, sub = Math.max(0, lessonSub + extraSum), gst = studio.gst ? sub * 0.1 : 0;
    return { term, inv, dates, credits: c1 + c2, auto: auto1 + auto2, lessons: n1 + n2, fee, fee2, split: true, lines, lessonSub, extras: extras_, sub, gst, total: sub + gst, first: dates[0] || term.start, lateStart: !!(s.startDate && s.startDate > term.start) };
  }
  const lessonSub = fee * lessons, sub = Math.max(0, lessonSub + extraSum), gst = studio.gst ? sub * 0.1 : 0;
  return { term, inv, dates, credits, auto, lessons, fee, lessonSub, extras, sub, gst, total: sub + gst, first: dates[0] || term.start, lateStart: !!(s.startDate && s.startDate > term.start) };
}
// Studio F9: the term's lesson dates of each weekly slot apart ([slot 1, slot 2]); same rule as feeLessonDates
function feeSlotDates(s, term, holidays) {
  const d1 = [], d2 = [];
  if (!term || !term.start || !term.end) return [d1, d2];
  const from = s.startDate && s.startDate > term.start ? s.startDate : term.start;
  const fort = s.lessonsPerWeek === "fortnightly", twice = s.lessonsPerWeek == 2 && !!s.lessonDay2;
  const startMon = s.startDate ? feeMonday(new Date(s.startDate + "T12:00:00")) : null;
  for (let d = new Date(from + "T12:00:00"), n = 0; ymdLocal(d) <= term.end && n < 200; d.setDate(d.getDate() + 1), n++) {
    const ymd = ymdLocal(d), dn = FEE_DAYS[d.getDay()];
    if ((holidays || []).includes(ymd)) continue;
    const hit1 = s.lessonDay === dn, hit2 = twice && s.lessonDay2 === dn;
    if (!hit1 && !hit2) continue;
    if (fort && startMon && Math.round((feeMonday(d) - startMon) / 6048e5) % 2 !== 0) continue;
    if (hit1) d1.push(ymd); if (hit2) d2.push(ymd);
  }
  return [d1, d2];
}''')

# 2. the text / email message: one line per slot
rep('''  const sum = c.lessons + " lesson" + (c.lessons === 1 ? "" : "s") + " x " + feeMoney(c.fee) + " = " + feeMoney(c.lessonSub)
    + c.extras''',
'''  const sum = (c.split ? c.lines.map(x => x.n + " lesson" + (x.n === 1 ? "" : "s") + " (" + x.day + ") x " + feeMoney(x.rate) + " = " + feeMoney(x.amount)).join("\\n")
      + (c.extras.length ? "" : studio.gst ? "\\nSubtotal " + feeMoney(c.sub) : "\\nTotal " + feeMoney(c.total))
    : c.lessons + " lesson" + (c.lessons === 1 ? "" : "s") + " x " + feeMoney(c.fee) + " = " + feeMoney(c.lessonSub))
    + c.extras''')

# 3. the printed invoice: one row per slot
rep('''  const rows = '<tr><td>Piano lessons, ' + e(feeTermLabel(key))''',
'''  const rows = c.split ? c.lines.map(x => '<tr><td>Piano lessons, ' + e(feeTermLabel(key)) + ' (' + e(fmtShort(c.term.start)) + ' to ' + e(fmtShort(c.term.end)) + ')<br><small>' + e(s.name) + ' · ' + (x.slot === 2 ? (s.lessonDuration2 || 45) : (s.lessonDuration || 45)) + ' min · ' + e(x.day) + (x.credits ? ' · ' + x.credits + ' lesson' + (x.credits === 1 ? '' : 's') + ' the teacher cancelled last term taken off' : '') + '</small></td><td class="r">' + x.n + '</td><td class="r">' + feeMoney(x.rate) + '</td><td class="r">' + feeMoney(x.amount) + '</td></tr>').join('')
      + c.extras.map(x => '<tr><td>' + e(x.label) + '</td><td></td><td></td><td class="r">' + (+x.amount < 0 ? '-' : '') + feeMoney(Math.abs(+x.amount)) + '</td></tr>').join('')
      + (studio.gst ? '<tr><td>GST (10%)</td><td></td><td></td><td class="r">' + feeMoney(c.gst) + '</td></tr>' : '')
      + '<tr class="tot"><td>Total' + (studio.gst ? ' (including GST)' : '') + '</td><td></td><td></td><td class="r">' + feeMoney(c.total) + '</td></tr>'
    : '<tr><td>Piano lessons, ' + e(feeTermLabel(key))''')

# 4. the CSV: "4 + 4" lessons and "75.00 / 50.00" per lesson for a split student
rep('''feeTermLabel(cur), c.lessons, c.fee.toFixed(2),''',
    '''feeTermLabel(cur), c.split ? c.lines.map(x => x.n).join(" + ") : c.lessons, c.split ? c.lines.map(x => x.rate.toFixed(2)).join(" / ") : c.fee.toFixed(2),''')

# 5. the Fees row: a second count (and its rate) for the 2nd weekly lesson
rep('''              <input key={"l" + c.lessons} type="number" min="0" step="1" defaultValue={c.lessons} aria-label={"Lessons this term for " + s.name} className="input" style={{width:64,padding:"5px 8px"}} data-testid="fee-lessons"
                onBlur={e => { const v = e.target.value === "" ? null : +e.target.value; if (v !== c.lessons) patchInv(s, { lessonsSet: v === c.auto ? null : v }); }}/>
              <span>lessons{studio.gst ? " + GST" : ""}</span>
              <span className="text-xs" style={{color:"#9a9cc0"}}>
                {s.lessonDay}{s.lessonsPerWeek === "fortnightly" ? ", fortnightly" : ""}''',
'''              {c.split ? <>
              <input key={"l1" + c.lines[0].n} type="number" min="0" step="1" defaultValue={c.lines[0].n} aria-label={"Lessons this term on " + c.lines[0].day + " for " + s.name} className="input" style={{width:64,padding:"5px 8px"}} data-testid="fee-lessons"
                onBlur={e => { const v = e.target.value === "" ? null : +e.target.value; if (v !== c.lines[0].n) patchInv(s, { lessonsSet1: v === c.lines[0].auto ? null : v }); }}/>
              <span>lessons ({c.lines[0].day})</span>
              <span style={{flexBasis:"100%",height:0}}/>
              <span data-testid="fee-rate2">{feeMoney(c.lines[1].rate)} a lesson ×</span>
              <input key={"l2" + c.lines[1].n} type="number" min="0" step="1" defaultValue={c.lines[1].n} aria-label={"Lessons this term on " + c.lines[1].day + " for " + s.name} className="input" style={{width:64,padding:"5px 8px"}} data-testid="fee-lessons2"
                onBlur={e => { const v = e.target.value === "" ? null : +e.target.value; if (v !== c.lines[1].n) patchInv(s, { lessonsSet2: v === c.lines[1].auto ? null : v }); }}/>
              <span>lessons ({c.lines[1].day}){studio.gst ? " + GST" : ""}</span>
              <span className="text-xs" style={{color:"#9a9cc0"}} data-testid="fee-split-note">
                the 2nd rate is set in the student's form{c.lateStart ? " · from " + fmtShort(s.startDate) : ""}{c.credits ? " · " + c.credits + " you cancelled last term taken off" : ""}{c.lines.some(x => x.set) ? " · set by hand (the count was " + c.lines.map(x => x.auto).join(" + ") + ")" : ""}
              </span>
              </> : <>
              <input key={"l" + c.lessons} type="number" min="0" step="1" defaultValue={c.lessons} aria-label={"Lessons this term for " + s.name} className="input" style={{width:64,padding:"5px 8px"}} data-testid="fee-lessons"
                onBlur={e => { const v = e.target.value === "" ? null : +e.target.value; if (v !== c.lessons) patchInv(s, { lessonsSet: v === c.auto ? null : v }); }}/>
              <span>lessons{studio.gst ? " + GST" : ""}</span>
              <span className="text-xs" style={{color:"#9a9cc0"}}>
                {s.lessonDay}{s.lessonsPerWeek === "fortnightly" ? ", fortnightly" : ""}''')
rep('''{inv.lessonsSet != null ? " · set by hand (the count was " + c.auto + ")" : ""}
              </span>''',
    '''{inv.lessonsSet != null ? " · set by hand (the count was " + c.auto + ")" : ""}
              </span>
              </>}''')

open(p, 'w', encoding='utf-8').write(s)
print('patched', p)
