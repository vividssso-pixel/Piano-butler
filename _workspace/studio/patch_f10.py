#!/usr/bin/env python3
# Studio F10 (Director's note 12 Dec 2026 21:55; her 21:35-21:37, 21:36 "지금은 월별로 보여줘", 21:53 "텀 말고 월별로 … 4주 5주씩"):
# invoices BY MONTH, GST per student, Sent marked by hand. Applies on top of F9 (patch_f9.py) on eda614d's file.
#   1. The invoice cards follow the month chosen in the By month card (the default view): "$ rate a lesson x N lessons",
#      N = the student's lessons in that month by feeMonthRow (only days inside her terms; public holidays and closed days
#      out; weeks skipped on the Schedule out; two slots at two rates one line each). Card total, invoice (print / PDF),
#      text, number (YY-MM-NN, e.g. 27-02-01; term numbers 27T1-01 stay valid) and Sent / Paid are per student per month,
#      stored as student.extra.invoices["YYYY-MM"] beside the term keys "YYYY-Tn". No database change.
#   2. A switch "By month | By term"; the term view (Term buttons, term total, CSV) is unchanged behind it. The month has
#      its own total line (total, paid, sent not paid, not sent yet; ex GST and GST) and CSV.
#   3. GST per student (student.extra.gstMode): "none" (default) | "incl" (GST included in the fee: GST = amount / 11) |
#      "add" (10% added on top). Students without a choice get none, so nothing is added silently. The studio-wide box
#      becomes the default for NEW students only (STUDIO_DEFAULT.gst false).
#   4. Opening Invoice, Text, Email or Copy text no longer marks Sent (it only fixes the invoice number). "Mark sent" and
#      "Undo sent" / "Undo paid" buttons; undo clears the date.
# python3 patch_f10.py [teacher-dashboard.html]   (each replacement must match the expected number of times)
import sys
p = sys.argv[1] if len(sys.argv) > 1 else 'teacher-dashboard.html'
s = open(p, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: sys.exit('expected %d, found %d: %r' % (n, c, old[:100]))
    s = s.replace(old, new)

# ── 0. the note at the top of the Fees code, the studio default
rep('''     the teacher's account metadata `studio`: business, abn, gst, bank details, terms, holidays.''',
'''     the teacher's account metadata `studio`: business, abn, gst, bank details, terms, holidays.
   Studio F10 (12 Dec 2026): invoices by MONTH as the default (invoices["YYYY-MM"], numbers YY-MM-NN), the term view kept
   behind a switch; GST per student (extra.gstMode none | incl | add; studio.gst is only the default for new students);
   Sent is marked by hand.''')
rep('''  business: "Clara Music", abn: "", gst: true, bankName: "", bsb: "", account: "",''',
    '''  business: "Clara Music", abn: "", gst: false, bankName: "", bsb: "", account: "",''')

# ── 1. labels and GST helpers
rep('''const feeTermLabel = (k) => { const m = /^(\\d{4})-T(\\d)$/.exec(k); return m ? "Term " + m[2] + ", " + m[1] : k; };''',
'''const feeTermLabel = (k) => { const m = /^(\\d{4})-T(\\d)$/.exec(k); if (m) return "Term " + m[2] + ", " + m[1];
  return feeIsMonth(k) ? new Date(k + "-01T12:00:00").toLocaleDateString("en-AU", { month: "long", year: "numeric" }) : k; };
// Studio F10: a month key ("2027-02") beside the term keys ("2027-T1")
const feeIsMonth = (k) => /^\\d{4}-\\d{2}$/.test(String(k || ""));
const feeMonthEnd = (ym) => { const d = new Date(ym + "-01T12:00:00"); d.setMonth(d.getMonth() + 1); d.setDate(0); return ymdLocal(d); };
// Studio F10: GST per student. none (default) | incl (the fee includes GST: GST = amount / 11) | add (10% on top)
const FEE_GST_MODES = [["none", "No GST"], ["incl", "GST included in the fee"], ["add", "GST added on top (10%)"]];
const feeGstMode = (s) => s && (s.gstMode === "incl" || s.gstMode === "add") ? s.gstMode : "none";
const feeCents = (n) => Math.round((+n || 0) * 100) / 100;
const feeWithGst = (s, sub) => {
  const m = feeGstMode(s), gst = m === "add" ? feeCents(sub * 0.1) : m === "incl" ? feeCents(sub / 11) : 0;
  return { gstMode: m, gst, total: m === "add" ? feeCents(sub + gst) : sub, exGst: m === "incl" ? feeCents(sub - gst) : sub };
};
const feeGstNote = (c) => c.gstMode === "add" ? "+ GST " + feeMoney(c.gst) : c.gstMode === "incl" ? "includes GST " + feeMoney(c.gst) : "";''')

# ── 2. feeCalc (term): GST per student
rep('''    const lessonSub = n1 * fee + n2 * fee2, sub = Math.max(0, lessonSub + extraSum), gst = studio.gst ? sub * 0.1 : 0;
    return { term, inv, dates, credits: c1 + c2, auto: auto1 + auto2, lessons: n1 + n2, fee, fee2, split: true, lines, lessonSub, extras: extras_, sub, gst, total: sub + gst, first''',
'''    const lessonSub = n1 * fee + n2 * fee2, sub = Math.max(0, lessonSub + extraSum);
    return { kind: "term", term, inv, dates, credits: c1 + c2, auto: auto1 + auto2, lessons: n1 + n2, fee, fee2, split: true, lines, lessonSub, extras: extras_, sub, ...feeWithGst(s, sub), first''')
rep('''  const lessonSub = fee * lessons, sub = Math.max(0, lessonSub + extraSum), gst = studio.gst ? sub * 0.1 : 0;
  return { term, inv, dates, credits, auto, lessons, fee, lessonSub, extras, sub, gst, total: sub + gst, first''',
'''  const lessonSub = fee * lessons, sub = Math.max(0, lessonSub + extraSum);
  return { kind: "term", term, inv, dates, credits, auto, lessons, fee, lessonSub, extras, sub, ...feeWithGst(s, sub), first''')

# ── 3. feeCalcMonth: one month's invoice, the same shape as feeCalc
rep('''// Studio F9: the term's lesson dates of each weekly slot apart''',
'''// Studio F10: one month's invoice for one student. The lessons are feeMonthRow's (the By month card's own count), so the
// card, the invoice and the By month table always agree; a count set by hand is kept per month (lessonsSet, or
// lessonsSet1 / lessonsSet2 for two slots at two rates). Teacher-cancelled lessons are left out on the Schedule (a skipped
// week), so a month has no "taken off last term" credits.
function feeCalcMonth(s, ym, studio, overrides) {
  const inv = (s.invoices || {})[ym] || {}, start = ym + "-01", end = feeMonthEnd(ym);
  const r = feeMonthRow(s, ym, studio, overrides), dates = r.d1.concat(r.d2).sort();
  const extras = (inv.extras || []).filter(x => x && x.label && +x.amount), extraSum = extras.reduce((a, x) => a + (+x.amount), 0);
  const fee = r.r1, fee2 = r.r2, twice = s.lessonsPerWeek == 2 && !!s.lessonDay2;
  const base = { kind: "month", term: { start, end }, inv, dates, credits: 0, extras, fee, first: dates[0] || start,
    lateStart: !!(s.startDate && s.startDate > start && s.startDate <= end) };
  if (twice && fee2 !== fee) {
    const auto1 = r.d1.length, auto2 = r.d2.length;
    const n1 = inv.lessonsSet1 != null ? +inv.lessonsSet1 : auto1, n2 = inv.lessonsSet2 != null ? +inv.lessonsSet2 : auto2;
    const lines = [{ slot: 1, day: s.lessonDay || "", n: n1, auto: auto1, credits: 0, rate: fee, amount: n1 * fee, set: inv.lessonsSet1 != null, dates: r.d1 },
                   { slot: 2, day: s.lessonDay2 || "", n: n2, auto: auto2, credits: 0, rate: fee2, amount: n2 * fee2, set: inv.lessonsSet2 != null, dates: r.d2 }];
    const lessonSub = n1 * fee + n2 * fee2, sub = Math.max(0, lessonSub + extraSum);
    return { ...base, auto: auto1 + auto2, lessons: n1 + n2, fee2, split: true, lines, lessonSub, sub, ...feeWithGst(s, sub) };
  }
  const auto = r.lessons, lessons = inv.lessonsSet != null ? +inv.lessonsSet : auto;
  const lessonSub = fee * lessons, sub = Math.max(0, lessonSub + extraSum);
  return { ...base, auto, lessons, lessonSub, sub, ...feeWithGst(s, sub) };
}
const feeDefaultYm = (studio) => {
  const t1 = (Object.values(studio.terms || {}).map(t => t.start).sort()[0] || todayStr()).slice(0, 7), nowYm = todayStr().slice(0, 7);
  return nowYm > t1 ? nowYm : t1;
};
// Studio F9: the term's lesson dates of each weekly slot apart''')

# ── 4. invoice numbers by month: YY-MM-NN
rep('''  return key.slice(2, 4) + "T" + key.slice(-1) + "-" + String(max + 1).padStart(2, "0");''',
'''  if (feeIsMonth(key)) return key.slice(2, 4) + "-" + key.slice(5, 7) + "-" + String(max + 1).padStart(2, "0");
  return key.slice(2, 4) + "T" + key.slice(-1) + "-" + String(max + 1).padStart(2, "0");''')

# ── 5. the message: GST per student; a month says only the month
rep('''      + (c.extras.length ? "" : studio.gst ? "\\nSubtotal " + feeMoney(c.sub) : "\\nTotal " + feeMoney(c.total))''',
'''      + (c.extras.length ? "" : c.gstMode === "add" ? "\\nSubtotal " + feeMoney(c.sub) : "\\nTotal " + feeMoney(c.total))''')
rep('''    + (c.extras.length ? "\\nSubtotal " + feeMoney(c.sub) : "") + (studio.gst ? " + GST " + feeMoney(c.gst) + " = " + feeMoney(c.total) : "");''',
'''    + (c.extras.length ? (c.gstMode === "add" ? "\\nSubtotal " : "\\nTotal ") + feeMoney(c.sub) : "") + (c.gstMode === "add" ? " + GST " + feeMoney(c.gst) + " = " + feeMoney(c.total) : "")
    + (c.gstMode === "incl" ? " (includes GST " + feeMoney(c.gst) + ")" : "");''')
rep('''  return hi + " here is " + first + "'s piano lesson invoice for " + feeTermLabel(key) + " (" + fmtShort(c.term.start) + " to " + fmtShort(c.term.end) + ").\\n"''',
'''  return hi + " here is " + first + "'s piano lesson invoice for " + feeTermLabel(key) + (c.kind === "month" ? ".\\n" : " (" + fmtShort(c.term.start) + " to " + fmtShort(c.term.end) + ").\\n")''')

# ── 6. the printed invoice: GST per student, month wording
rep('''      + (studio.gst ? '<tr><td>GST (10%)</td><td></td><td></td><td class="r">' + feeMoney(c.gst) + '</td></tr>' : '')
      + '<tr class="tot"><td>Total' + (studio.gst ? ' (including GST)' : '') + '</td><td></td><td></td><td class="r">' + feeMoney(c.total) + '</td></tr>\'''',
'''      + gstRows''')
rep('''    + (studio.gst ? '<tr><td>GST (10%)</td><td></td><td></td><td class="r">' + feeMoney(c.gst) + '</td></tr>' : '')
    + '<tr class="tot"><td>Total' + (studio.gst ? ' (including GST)' : '') + '</td><td></td><td></td><td class="r">' + feeMoney(c.total) + '</td></tr>';''',
'''    + gstRows;''')
rep('''  const rows = c.split ? c.lines.map(x => '<tr><td>Piano lessons, ' + e(feeTermLabel(key)) + ' (' + e(fmtShort(c.term.start)) + ' to ' + e(fmtShort(c.term.end)) + ')<br><small>' ''',
'''  const span = c.kind === "month" ? '' : ' (' + e(fmtShort(c.term.start)) + ' to ' + e(fmtShort(c.term.end)) + ')';
  const gstRows = (c.gstMode === "add" ? '<tr><td>Subtotal</td><td></td><td></td><td class="r">' + feeMoney(c.sub) + '</td></tr><tr><td>GST (10%)</td><td></td><td></td><td class="r">' + feeMoney(c.gst) + '</td></tr>' : '')
    + '<tr class="tot"><td>Total' + (c.gstMode === "add" ? ' (including GST)' : '') + '</td><td></td><td></td><td class="r">' + feeMoney(c.total) + '</td></tr>'
    + (c.gstMode === "incl" ? '<tr><td colspan="3"><small>Includes GST</small></td><td class="r"><small>' + feeMoney(c.gst) + '</small></td></tr>' : '');
  const rows = c.split ? c.lines.map(x => '<tr><td>Piano lessons, ' + e(feeTermLabel(key)) + span + '<br><small>' ''')
rep('''    : '<tr><td>Piano lessons, ' + e(feeTermLabel(key)) + ' (' + e(fmtShort(c.term.start)) + ' to ' + e(fmtShort(c.term.end)) + ')<br><small>' ''',
'''    : '<tr><td>Piano lessons, ' + e(feeTermLabel(key)) + span + '<br><small>' ''')
rep('''(x.credits ? ' · ' + x.credits + ' lesson' + (x.credits === 1 ? '' : 's') + ' the teacher cancelled last term taken off' : '') + '</small></td><td class="r">' + x.n''',
    '''(x.credits ? ' · ' + x.credits + ' lesson' + (x.credits === 1 ? '' : 's') + ' the teacher cancelled last term taken off' : '') + (x.dates && x.dates.length ? ' · ' + x.dates.map(d => e(fmtShort(d))).join(', ') : '') + '</small></td><td class="r">' + x.n''')
rep('''(c.credits ? ' · ' + c.credits + ' lesson' + (c.credits === 1 ? '' : 's') + ' the teacher cancelled last term taken off' : '') + '</small></td><td class="r">' + c.lessons''',
    '''(c.credits ? ' · ' + c.credits + ' lesson' + (c.credits === 1 ? '' : 's') + ' the teacher cancelled last term taken off' : '') + (c.kind === "month" && c.dates.length ? ' · ' + c.dates.map(d => e(fmtShort(d))).join(', ') : '') + '</small></td><td class="r">' + c.lessons''')
rep('''    + '<div class="r"><b>' + (studio.gst ? 'TAX INVOICE' : 'INVOICE') + '</b>''',
    '''    + '<div class="r"><b>' + (c.gstMode !== "none" ? 'TAX INVOICE' : 'INVOICE') + '</b>''')
rep('''    + '<p class="pol">Studio policy: fees are paid once a term, in full, before the term’s first lesson.''',
    '''    + '<p class="pol">Studio policy: fees are paid once a ' + (c.kind === "month" ? 'month' : 'term') + ', in full, before the ' + (c.kind === "month" ? 'month' : 'term') + '’s first lesson.''')
rep('''A lesson the teacher cancels comes off the next term’s invoice.''',
    '''A lesson the teacher cancels ' + (c.kind === "month" ? 'is not charged' : 'comes off the next term’s invoice') + '.''')


# ── 7. Studio details: the GST box is the default for new students
rep('''<input type="checkbox" checked={!!d.gst} onChange={e=>set("gst", e.target.checked)} style={{accentColor:"#26296b"}} data-testid="sd-gst"/> Add 10% GST to fees</label>''',
    '''<input type="checkbox" checked={!!d.gst} onChange={e=>set("gst", e.target.checked)} style={{accentColor:"#26296b"}} data-testid="sd-gst"/> New students: GST added on top (10%)<span className="text-xs" style={{color:"#9a9cc0",display:"block",width:"100%"}}>Each student's GST is set in Edit student.</span></label>''')

# ── 8. Edit student: the GST choice; a new student starts from the studio's default
rep('''                  <option value="">Not set yet</option><option value="transfer">Bank transfer</option><option value="cash">Cash</option>
                </select>
              </label>
            </div>''',
'''                  <option value="">Not set yet</option><option value="transfer">Bank transfer</option><option value="cash">Cash</option>
                </select>
              </label>
            </div>
            {/* Studio F10: GST per student (none unless chosen) */}
            <label className="text-xs text-slate-400 block mb-2">GST
              <select className="input text-sm" style={{marginTop:4}} value={feeGstMode(f)} onChange={e=>set("gstMode", e.target.value)} data-testid="sm-gst">
                {FEE_GST_MODES.map(([k, t]) => <option key={k} value={k}>{t}</option>)}
              </select>
            </label>''')
rep('''  const [examOn, setExamOn] = useState(() => !!(initial?.examDate || initial?.examType));   // "Preparing for an exam?"''',
'''  const [examOn, setExamOn] = useState(() => !!(initial?.examDate || initial?.examType));   // "Preparing for an exam?"
  // Studio F10: a NEW student takes the studio's GST default (Studio details); an existing one keeps its own (none if never set)
  useEffect(() => {
    if (initial) return;
    _supabase.auth.getUser().then(({ data }) => { const m = data && data.user && data.user.user_metadata && data.user.user_metadata.studio;
      if (m && m.gst) setF(p => p.gstMode ? p : { ...p, gstMode: "add" }); }, () => {});
  }, []);''')

# ── 9. By month card: the month's invoices (hand-set counts, extras, GST) and ex GST / GST / total
rep('''function FeesByMonth({ students, studio, overrides }) {
  const t1 = (Object.values(studio.terms || {}).map(t => t.start).sort()[0] || todayStr()).slice(0, 7);
  const nowYm = todayStr().slice(0, 7);
  const [ym, setYm] = useState(nowYm > t1 ? nowYm : t1);''',
'''function FeesByMonth({ students, studio, overrides, ym, setYm }) {
  const t1 = (Object.values(studio.terms || {}).map(t => t.start).sort()[0] || todayStr()).slice(0, 7);''')
rep('''  const active = real.filter(s => !s.paused && s.lessonDay).map(s => ({ s, r: feeMonthRow(s, ym, studio, overrides) }))''',
    '''  const active = real.filter(s => !s.paused && s.lessonDay).map(s => ({ s, r: feeMonthRow(s, ym, studio, overrides), c: feeCalcMonth(s, ym, studio, overrides) }))''')
rep('''  const tot = (f) => active.filter(f).reduce((a, x) => a + x.r.amount, 0);''',
    '''  const tot = (f, k) => feeCents(active.filter(f).reduce((a, x) => a + x.c[k || "total"], 0));''')
rep('''        <span>All <b data-testid="month-all">{feeMoney(tot(() => true))}</b></span>
        <span style={{color:"#6d6f9c"}}>{active.reduce((a, x) => a + x.r.lessons, 0)} lessons</span>''',
'''        <span>All <b data-testid="month-all">{feeMoney(tot(() => true))}</b></span>
        <span style={{color:"#6d6f9c"}}>{active.reduce((a, x) => a + x.c.lessons, 0)} lessons</span>
        <span style={{color:"#6d6f9c",flexBasis:"100%"}} data-testid="month-gst">Ex GST {feeMoney(tot(() => true, "exGst"))} · GST {feeMoney(tot(() => true, "gst"))} · Total {feeMoney(tot(() => true))}</span>''')
rep('''                <td style={num} data-testid="month-lessons">{x.r.d2.length ? x.r.d1.length + " + " + x.r.d2.length : x.r.lessons}</td>''',
    '''                <td style={num} data-testid="month-lessons">{x.c.split ? x.c.lines[0].n + " + " + x.c.lines[1].n : x.c.inv.lessonsSet == null && x.r.d2.length ? x.r.d1.length + " + " + x.r.d2.length : x.c.lessons}</td>''')
rep('''                <td style={{...num,fontWeight:700}} data-testid="month-amount">{feeMoney(x.r.amount)}</td>''',
    '''                <td style={{...num,fontWeight:700}} data-testid="month-amount">{feeMoney(x.c.total)}{x.c.gstMode !== "none" ? <div style={{fontSize:11,fontWeight:400,color:"#8a8cb0"}}>{feeGstNote(x.c)}</div> : null}</td>''')
rep('''each student's weekly lessons in this month inside your terms (public holidays out, weeks skipped on the Schedule out) × their rate. Nothing is sent.''',
    '''each student's weekly lessons in this month inside your terms (public holidays out, weeks skipped on the Schedule out) × their rate, with their GST and any extra lines. Nothing is sent.''')

# ── 10. FeesView: month by default, the switch, the month's cards
rep('''  const [key, setKey] = useState(null);
  const [open, setOpen] = useState(null);''',
'''  const [key, setKey] = useState(null);
  const [mode, setMode] = useState("month");   // Studio F10: invoices by month unless she switches to By term
  const [ym, setYm] = useState(null);
  const [open, setOpen] = useState(null);''')
rep('''  const cur = key || keys.find(k => studio.terms[k].end >= todayStr()) || keys[keys.length - 1];''',
'''  const curTerm = key || keys.find(k => studio.terms[k].end >= todayStr()) || keys[keys.length - 1];
  const curYm = ym || feeDefaultYm(studio), byMonth = mode === "month";
  const cur = byMonth ? curYm : curTerm;   // the invoices' key: "YYYY-MM" or "YYYY-Tn"''')
rep('''  const rows = list.map(s => ({ s, c: feeCalc(s, cur, studio, logs) }));''',
    '''  const rows = list.map(s => ({ s, c: byMonth ? feeCalcMonth(s, cur, studio, overrides) : feeCalc(s, cur, studio, logs) }));''')
rep('''  const sum = (f) => real.filter(f).reduce((a, r) => a + r.c.total, 0);''',
    '''  const sum = (f, k) => feeCents(real.filter(f).reduce((a, r) => a + r.c[k || "total"], 0));''')
rep('''    const head = ["Invoice", "Student", "Parent", "Term", "Lessons",''', '''    const head = ["Invoice", "Student", "Parent", byMonth ? "Month" : "Term", "Lessons",''')
rep('''"Extras", "Subtotal", "GST", "Total", "Sent", "Paid", "Paid by"];''', '''"Extras", "Subtotal", "GST", "GST type", "Total", "Sent", "Paid", "Paid by"];''')
rep('''c.sub.toFixed(2), c.gst.toFixed(2), c.total.toFixed(2), c.inv.sentAt''', '''c.sub.toFixed(2), c.gst.toFixed(2), c.gstMode === "add" ? "added" : c.gstMode === "incl" ? "included" : "none", c.total.toFixed(2), c.inv.sentAt''')
rep('''      <FeesByMonth students={students} studio={studio} overrides={overrides}/>
      <div className="flex flex-wrap items-center justify-between gap-3 mb-4">
        <div className="flex flex-wrap gap-2" role="tablist" aria-label="Term">
          {keys.map(k => <button key={k} className="pb-act" aria-pressed={k === cur} style={k === cur ? {background:"#26296b",color:"#fff",borderColor:"#26296b"} : null} onClick={() => setKey(k)} data-testid={"term-" + k}>{feeTermLabel(k)}</button>)}
        </div>
        <span className="text-xs" style={{color:"#6d6f9c"}}>{fmtShort(studio.terms[cur].start)} to {fmtShort(studio.terms[cur].end)}</span>
      </div>
      <div className="card p-4 mb-5 flex flex-wrap gap-x-8 gap-y-2 text-sm" style={{color:"#26296b"}} data-testid="fees-totals">
        <span>Term total <b>{feeMoney(sum(() => true))}</b></span>''',
'''      <FeesByMonth students={students} studio={studio} overrides={overrides} ym={curYm} setYm={setYm}/>
      <div className="flex flex-wrap items-center gap-3 mb-3">
        <b style={{color:"#26296b"}}>Invoices</b>
        <div className="flex" role="tablist" aria-label="Invoices by month or by term" style={{border:"1.5px solid rgba(38,41,107,.14)",borderRadius:999,padding:2}} data-testid="fees-mode">
          {[["month", "By month"], ["term", "By term"]].map(([m, t]) => <button key={m} role="tab" aria-selected={mode === m} className="pb-act" style={mode === m ? {background:"#26296b",color:"#fff",borderColor:"#26296b"} : {borderColor:"transparent"}} onClick={() => setMode(m)} data-testid={"fees-mode-" + m}>{t}</button>)}
        </div>
      </div>
      {byMonth ? (
      <div className="flex flex-wrap items-center justify-between gap-3 mb-4" data-testid="fees-month-head">
        <span className="text-sm" style={{color:"#26296b"}}><b>{feeTermLabel(cur)}</b> <span className="text-xs" style={{color:"#6d6f9c"}}>· the month chosen in By month above</span></span>
      </div>
      ) : (
      <div className="flex flex-wrap items-center justify-between gap-3 mb-4">
        <div className="flex flex-wrap gap-2" role="tablist" aria-label="Term">
          {keys.map(k => <button key={k} className="pb-act" aria-pressed={k === curTerm} style={k === curTerm ? {background:"#26296b",color:"#fff",borderColor:"#26296b"} : null} onClick={() => setKey(k)} data-testid={"term-" + k}>{feeTermLabel(k)}</button>)}
        </div>
        <span className="text-xs" style={{color:"#6d6f9c"}}>{fmtShort(studio.terms[curTerm].start)} to {fmtShort(studio.terms[curTerm].end)}</span>
      </div>
      )}
      <div className="card p-4 mb-5 flex flex-wrap gap-x-8 gap-y-2 text-sm" style={{color:"#26296b"}} data-testid="fees-totals">
        <span>{byMonth ? "Month total" : "Term total"} <b data-testid="fees-total">{feeMoney(sum(() => true))}</b></span>''')
rep('''        <span>Not sent yet <b>{real.filter(r => !r.c.inv.sentAt && !r.c.inv.paidAt).length}</b></span>
        <button className="text-xs underline" style={{color:"#6d6f9c",marginLeft:"auto"}} onClick={exportCsv} data-testid="fees-csv">Download this term as a spreadsheet (CSV)</button>''',
'''        <span>Not sent yet <b>{real.filter(r => !r.c.inv.sentAt && !r.c.inv.paidAt && r.c.lessons > 0).length}</b></span>
        <span style={{color:"#6d6f9c"}} data-testid="fees-gst">Ex GST {feeMoney(sum(() => true, "exGst"))} · GST {feeMoney(sum(() => true, "gst"))}</span>
        <button className="text-xs underline" style={{color:"#6d6f9c",marginLeft:"auto"}} onClick={exportCsv} data-testid="fees-csv">Download this {byMonth ? "month" : "term"} as a spreadsheet (CSV)</button>''')

# the card: Sent by hand; number fixed on first use; GST per student; month wording
rep('''        const markSent = () => { if (!sent) patchInv(s, { no, sentAt: today, total: c.total }); };''',
'''        const fixNo = () => { if (!inv.no) patchInv(s, { no }); };   // Studio F10: opening or copying fixes the number, never "Sent"
        const markSent = () => patchInv(s, { no, sentAt: today, total: c.total });
        const per = byMonth ? "this month" : "this term", gstWord = c.gstMode === "add" ? " + GST" : c.gstMode === "incl" ? " (incl. GST)" : "";''')
rep('''              <span style={{marginLeft:"auto",fontWeight:800,color:"#26296b"}} data-testid="fee-total">{ready ? feeMoney(c.total) : "—"}</span>''',
'''              <span style={{marginLeft:"auto",fontWeight:800,color:"#26296b",textAlign:"right"}} data-testid="fee-total">{ready ? feeMoney(c.total) : "—"}</span>
              {ready && c.gstMode !== "none" ? <span className="text-xs" style={{flexBasis:"100%",textAlign:"right",color:"#6d6f9c"}} data-testid="fee-gst">{feeGstNote(c)}</span> : null}''')
rep('''aria-label={"Lessons this term on " + c.lines[0].day + " for " + s.name}''', '''aria-label={"Lessons " + per + " on " + c.lines[0].day + " for " + s.name}''')
rep('''aria-label={"Lessons this term on " + c.lines[1].day + " for " + s.name}''', '''aria-label={"Lessons " + per + " on " + c.lines[1].day + " for " + s.name}''')
rep('''              <span>lessons ({c.lines[1].day}){studio.gst ? " + GST" : ""}</span>''', '''              <span>lessons ({c.lines[1].day}){gstWord}</span>''')
rep('''              <span>lessons{studio.gst ? " + GST" : ""}</span>''', '''              <span>lessons{gstWord}</span>''')
rep('''aria-label={"Lessons this term for " + s.name}''', '''aria-label={"Lessons " + per + " for " + s.name}''')
rep('''{c.credits ? " · " + c.credits + " you cancelled last term taken off" : ""}{inv.lessonsSet != null ? " · set by hand (the count was " + c.auto + ")" : ""}''',
    '''{c.credits ? " · " + c.credits + " you cancelled last term taken off" : ""}{byMonth && c.dates.length ? " · " + c.dates.map(d => fmtShort(d)).join(", ") : ""}{inv.lessonsSet != null ? " · set by hand (the count was " + c.auto + ")" : ""}''')
rep('''                {s.mobile ? <a className="pb-act primary" href={feeSms(s, text)} onClick={markSent} data-testid="fee-text">Text invoice</a> : null}
                {s.email ? <a className="pb-act" href={feeMail(s, "Piano lessons, " + feeTermLabel(cur) + ": invoice " + no, text)} onClick={markSent} data-testid="fee-email">Email invoice</a> : null}
                <button className="pb-act" onClick={() => { markSent(); feeOpenInvoice(s, { ...c, inv: { ...inv, sentAt: inv.sentAt || today } }, cur, studio, no); }} data-testid="fee-print">Invoice (print / PDF)</button>
                <button className="pb-act quiet" onClick={() => copy("i" + s.id, text)} data-testid="fee-copy">{copied === "i" + s.id ? "Copied" : "Copy text"}</button>''',
'''                {s.mobile ? <a className="pb-act primary" href={feeSms(s, text)} onClick={fixNo} data-testid="fee-text">Text invoice</a> : null}
                {s.email ? <a className="pb-act" href={feeMail(s, "Piano lessons, " + feeTermLabel(cur) + ": invoice " + no, text)} onClick={fixNo} data-testid="fee-email">Email invoice</a> : null}
                <button className="pb-act" onClick={() => { fixNo(); feeOpenInvoice(s, c, cur, studio, no); }} data-testid="fee-print">Invoice (print / PDF)</button>
                <button className="pb-act quiet" onClick={() => { fixNo(); copy("i" + s.id, text); }} data-testid="fee-copy">{copied === "i" + s.id ? "Copied" : "Copy text"}</button>
                {!sent && !paid ? <button className="pb-act" onClick={markSent} data-testid="fee-mark-sent">Mark sent</button> : null}
                {sent && !paid ? <button className="pb-act quiet" onClick={() => patchInv(s, { sentAt: null, total: null })} data-testid="fee-unsent">Undo sent</button> : null}''')
rep('''                  <button className="pb-act quiet" onClick={() => patchInv(s, { paidAt: null, paidBy: null })} data-testid="fee-unpaid">Undo paid</button>''',
    '''                  <button className="pb-act quiet" onClick={() => patchInv(s, { paidAt: null, paidBy: null })} data-testid="fee-unpaid">Undo paid</button>
                  <button className="pb-act quiet" onClick={() => patchInv(s, { paidAt: null, paidBy: null, sentAt: null, total: null })} data-testid="fee-unpaid-unsent">Undo paid and sent</button>''')
rep('''                  <span className="text-xs" style={{color:"#9a9cc0"}}>{studio.gst ? "before GST; " : ""}a minus is a discount</span>''',
    '''                  <span className="text-xs" style={{color:"#9a9cc0"}}>{c.gstMode === "add" ? "before GST; " : ""}a minus is a discount</span>''')
rep('''<span className="text-xs" style={{color:"#6d6f9c"}}>Extra line on this term’s invoice:</span>''', '''<span className="text-xs" style={{color:"#6d6f9c"}}>Extra line on {byMonth ? "this month’s" : "this term’s"} invoice:</span>''')
rep('''      <p className="text-xs mt-4" style={{color:"#9a9cc0"}}>The lesson count is this student’s lesson day inside the term, without the days listed under Studio details. Change a count by hand when it should differ.</p>''',
'''      <p className="text-xs mt-4" style={{color:"#9a9cc0"}}>{byMonth ? "The lesson count is this student’s lesson days in the month that fall inside your terms, without the days listed under Studio details and the weeks skipped on the Schedule. “Sent” is marked only by Mark sent." : "The lesson count is this student’s lesson day inside the term, without the days listed under Studio details."} Change a count by hand when it should differ.</p>''')

rep('''the 2nd rate is set in the student's form{c.lateStart ? " · from " + fmtShort(s.startDate) : ""}''',
    '''the 2nd rate is set in the student's form{byMonth ? " · " + c.lines.map(x => x.day.slice(0, 3) + " " + (x.dates || []).map(d => fmtShort(d)).join(", ")).join("; ") : ""}{c.lateStart ? " · from " + fmtShort(s.startDate) : ""}''')

open(p, 'w', encoding='utf-8').write(s)
print('patched', p)
