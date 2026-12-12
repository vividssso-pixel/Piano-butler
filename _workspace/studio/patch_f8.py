#!/usr/bin/env python3
# Studio F8 (her 12 Dec 14:23-14:30, Director's note 14:32): per-student rates for each weekly slot, how a family pays,
# a student with no lesson time yet, and a MONTH view of fees ("한 달 기준으로 ... 1월 말, 2월 이렇게").
#   - student.extra (no database change): fee (slot 1 rate, as before), fee2 (slot 2 rate; blank = same as slot 1),
#     payBy "transfer" | "cash" | "" (not set yet), noSlot true (no weekly lesson yet: the schedule shows nothing).
#   - Student form: "Rate per lesson" beside each slot, "Pays by", and "No lesson time yet" in the first day list.
#   - Fees & notices: a "By month" card first. Lessons in the month counted from each slot's weekday inside her terms,
#     public holidays and fortnightly weeks out (as the term invoice counts them), minus the weeks the Schedule has a slot
#     skipped; a slot moved inside its week counts on the day it moved to. x the slot's rate. Read only: nothing is sent.
# python3 patch_f8.py [teacher-dashboard.html]   (each replacement must match exactly once)
import sys
p = sys.argv[1] if len(sys.argv) > 1 else 'teacher-dashboard.html'
s = open(p, encoding='utf-8').read()
def rep(old, new):
    global s
    n = s.count(old)
    if n != 1: sys.exit('expected 1, found %d: %r' % (n, old[:90]))
    s = s.replace(old, new)

# 1. a student with no lesson time yet (extra.noSlot) loads with no lesson day, so no schedule slot is drawn
rep('''    lessonDay: r.lesson_day || "Monday",
    lessonTime: r.lesson_time || "16:00",''',
    '''    lessonDay: extra.noSlot ? "" : (r.lesson_day || "Monday"),
    lessonTime: r.lesson_time || "16:00",''')
rep('''  const extraObj = { ...rest };
  if (startDate) extraObj.startDate = startDate;''',
    '''  const extraObj = { ...rest };
  if (lessonDay) delete extraObj.noSlot; else extraObj.noSlot = true;   // Studio F8: no lesson time yet (the column keeps its default)
  if (startDate) extraObj.startDate = startDate;''')

# 2. the student form: no-time option, rates, pays by
rep('''              <select className="input text-sm" style={{flex:2}} value={f.lessonDay} onChange={e=>set("lessonDay",e.target.value)}>
                {DAYS.map(d=><option key={d}>{d}</option>)}
              </select>
              <input type="time" className="input text-sm" style={{flex:1}} value={f.lessonTime} onChange={e=>set("lessonTime",e.target.value)}/>
            </div>''',
    '''              <select className="input text-sm" style={{flex:2}} value={f.lessonDay || ""} onChange={e=>set("lessonDay",e.target.value)} data-testid="sm-day1">
                <option value="">— No lesson time yet —</option>
                {DAYS.map(d=><option key={d}>{d}</option>)}
              </select>
              <input type="time" className="input text-sm" style={{flex:1}} value={f.lessonTime} disabled={!f.lessonDay} onChange={e=>set("lessonTime",e.target.value)}/>
            </div>
            {/* Studio F8: what each lesson costs and how the family pays */}
            <div className="flex gap-2 items-center mb-2" data-testid="sm-rates">
              <label className="text-xs text-slate-400" style={{flex:2}}>{f.lessonsPerWeek === 2 ? "Rate, 1st lesson ($)" : "Rate per lesson ($)"}
                <input type="number" min="0" step="0.1" inputMode="decimal" className="input text-sm" style={{marginTop:4}} value={f.fee ?? ""} placeholder="$"
                  onChange={e=>set("fee", e.target.value === "" ? "" : +e.target.value)} data-testid="sm-fee"/>
              </label>
              <label className="text-xs text-slate-400" style={{flex:2}}>Pays by
                <select className="input text-sm" style={{marginTop:4}} value={f.payBy || ""} onChange={e=>set("payBy", e.target.value)} data-testid="sm-payby">
                  <option value="">Not set yet</option><option value="transfer">Bank transfer</option><option value="cash">Cash</option>
                </select>
              </label>
            </div>''')
rep('''                  <input type="time" className="input text-sm" style={{flex:1}} value={f.lessonTime2||""} onChange={e=>set("lessonTime2",e.target.value)}/>
                </div>''',
    '''                  <input type="time" className="input text-sm" style={{flex:1}} value={f.lessonTime2||""} onChange={e=>set("lessonTime2",e.target.value)}/>
                </div>
                <label className="text-xs text-slate-400 block">Rate, 2nd lesson ($; blank = the same as the 1st)
                  <input type="number" min="0" step="0.1" inputMode="decimal" className="input text-sm" style={{marginTop:4,display:"block",maxWidth:160}} value={f.fee2 ?? ""} placeholder="$"
                    onChange={e=>set("fee2", e.target.value === "" ? "" : +e.target.value)} data-testid="sm-fee2"/>
                </label>''')

# 3. "not set yet" also in the Fees row's contact select
rep('''<select className="input" style={{padding:"6px 10px",fontSize:13}} value={s.payBy || "transfer"} onChange={e => onPatch(s, { payBy: e.target.value })} aria-label="Pays by" data-testid="fc-payby">
                  <option value="transfer">Pays by bank transfer</option><option value="cash">Pays in cash</option>''',
    '''<select className="input" style={{padding:"6px 10px",fontSize:13}} value={s.payBy || ""} onChange={e => onPatch(s, { payBy: e.target.value })} aria-label="Pays by" data-testid="fc-payby">
                  <option value="">Pays by: not set yet</option><option value="transfer">Pays by bank transfer</option><option value="cash">Pays in cash</option>''')

# 4. the month calculation and its card
rep('''function feeCalc(s, key, studio, logs) {''',
    '''/* Studio F8: fees by month. A slot's lesson dates in one month: its weekday inside one of her terms, public holidays and
   fortnightly off-weeks out (as feeLessonDates), from the start date; then the Schedule's overrides for that week: a skip
   takes the lesson out, a move puts it on the day it moved to (counted if that day is still in the month). */
const feeOverride = (overrides, sid, slot, wk) => {
  const o = overrides || {}, exact = o[wk + "/" + sid + "/" + slot];
  if (exact) return exact;
  const from = Object.entries(o).filter(([k]) => k.startsWith("from/") && k.endsWith("/" + sid + "/" + slot))
    .map(([k, v]) => ({ ...v, fromWeek: k.split("/")[1] })).filter(v => v.fromWeek <= wk).sort((a, b) => b.fromWeek.localeCompare(a.fromWeek));
  return from[0] || null;
};
function feeMonthSlot(s, slot, ym, studio, overrides) {
  const day = slot === 2 ? s.lessonDay2 : s.lessonDay;
  if (!day || (slot === 2 && !(s.lessonsPerWeek == 2))) return [];
  const terms = Object.values(studio.terms || {}), hol = studio.holidays || [];
  const inTerm = (ymd) => terms.some(t => t && t.start && t.end && ymd >= t.start && ymd <= t.end);
  const fort = slot === 1 && s.lessonsPerWeek === "fortnightly", startMon = s.startDate ? feeMonday(new Date(s.startDate + "T12:00:00")) : null;
  const first = new Date(ym + "-01T12:00:00"), out = [];
  // every week that touches the month (Monday keys), so a lesson moved into the month from its edge week is seen too
  for (let mon = feeMonday(first), n = 0; n < 7; mon.setDate(mon.getDate() + 7), n++) {
    const wk = ymdLocal(mon);
    const reg = new Date(mon); reg.setDate(mon.getDate() + ((FEE_DAYS.indexOf(day) + 6) % 7));
    const regYmd = ymdLocal(reg);
    if (s.startDate && regYmd < s.startDate) continue;
    if (!inTerm(regYmd) || hol.includes(regYmd)) continue;
    if (fort && startMon && Math.round((feeMonday(reg) - startMon) / 6048e5) % 2 !== 0) continue;
    const ov = feeOverride(overrides, s.id, slot, wk);
    if (ov && ov.skip) continue;
    let at = regYmd;
    if (ov && ov.day && FEE_DAYS.includes(ov.day)) { const m = new Date(mon); m.setDate(mon.getDate() + ((FEE_DAYS.indexOf(ov.day) + 6) % 7)); at = ymdLocal(m); }
    if (at.slice(0, 7) === ym) out.push(at);
  }
  return out.sort();
}
function feeMonthRow(s, ym, studio, overrides) {
  const d1 = feeMonthSlot(s, 1, ym, studio, overrides), d2 = feeMonthSlot(s, 2, ym, studio, overrides);
  const r1 = +s.fee || 0, r2 = s.fee2 === "" || s.fee2 == null ? r1 : +s.fee2 || 0;
  return { d1, d2, lessons: d1.length + d2.length, r1, r2, amount: d1.length * r1 + d2.length * r2 };
}
const feeMonthLabel = (ym, studio) => {
  const d = new Date(ym + "-01T12:00:00"), name = d.toLocaleDateString("en-AU", { month: "long", year: "numeric" });
  const late = Object.values(studio.terms || {}).some(t => t && t.start && t.start.slice(0, 7) === ym && t.start.slice(8) > "15");
  return (late ? "Late " : "") + name;
};
function FeesByMonth({ students, studio, overrides }) {
  const t1 = (Object.values(studio.terms || {}).map(t => t.start).sort()[0] || todayStr()).slice(0, 7);
  const nowYm = todayStr().slice(0, 7);
  const [ym, setYm] = useState(nowYm > t1 ? nowYm : t1);
  const next = (m) => { const d = new Date(m + "-01T12:00:00"); d.setMonth(d.getMonth() + 1); return ymdLocal(d).slice(0, 7); };
  const quick = [t1, next(t1)];
  const real = students.filter(s => !s.test);
  const active = real.filter(s => !s.paused && s.lessonDay).map(s => ({ s, r: feeMonthRow(s, ym, studio, overrides) }))
    .sort((a, b) => a.s.name.localeCompare(b.s.name));
  const other = real.filter(s => s.paused || !s.lessonDay).sort((a, b) => a.name.localeCompare(b.name));
  const tot = (f) => active.filter(f).reduce((a, x) => a + x.r.amount, 0);
  const payName = (p) => p === "cash" ? "Cash" : p === "transfer" ? "Bank" : "—";
  const rate = (x) => x.r.d2.length || (x.s.lessonsPerWeek == 2 && x.s.lessonDay2) ? <>{feeMoney(x.r.r1)} /<br/>{feeMoney(x.r.r2)}</> : feeMoney(x.r.r1);
  const th = { textAlign: "left", fontSize: 10, letterSpacing: ".06em", textTransform: "uppercase", color: "#6d6f9c", padding: "6px 4px", borderBottom: "1.5px solid #26296b" };
  const td = { padding: "6px 4px", borderBottom: "1px solid #eeece4", fontSize: 13, color: "#26296b", verticalAlign: "top" };
  const num = { ...td, textAlign: "right", whiteSpace: "nowrap" };
  return (
    <div className="card p-4 mb-5" data-testid="fees-month">
      <div className="flex flex-wrap items-center gap-2 mb-3">
        <b style={{color:"#26296b",marginRight:6}}>By month</b>
        {quick.map(m => <button key={m} className="pb-act" aria-pressed={m === ym} style={m === ym ? {background:"#26296b",color:"#fff",borderColor:"#26296b"} : null} onClick={() => setYm(m)} data-testid={"month-" + m}>{feeMonthLabel(m, studio)}</button>)}
        <input type="month" className="input" style={{width:"auto",padding:"5px 8px",fontSize:13}} value={ym} onChange={e => e.target.value && setYm(e.target.value)} aria-label="Any month" data-testid="month-pick"/>
      </div>
      <p className="text-xs mb-2" style={{color:"#6d6f9c"}}>{feeMonthLabel(ym, studio)}: each student's weekly lessons in this month inside your terms (public holidays out, weeks skipped on the Schedule out) × their rate. Nothing is sent.</p>
      <div className="flex flex-wrap gap-x-6 gap-y-1 text-sm mb-3" style={{color:"#26296b"}} data-testid="month-totals">
        <span>Bank transfer <b data-testid="month-bank">{feeMoney(tot(x => x.s.payBy === "transfer"))}</b></span>
        <span>Cash <b data-testid="month-cash">{feeMoney(tot(x => x.s.payBy === "cash"))}</b></span>
        {active.some(x => x.s.payBy !== "transfer" && x.s.payBy !== "cash" && x.r.amount) ? <span>Not set <b data-testid="month-unset">{feeMoney(tot(x => x.s.payBy !== "transfer" && x.s.payBy !== "cash"))}</b></span> : null}
        <span>All <b data-testid="month-all">{feeMoney(tot(() => true))}</b></span>
        <span style={{color:"#6d6f9c"}}>{active.reduce((a, x) => a + x.r.lessons, 0)} lessons</span>
      </div>
      <div style={{overflowX:"auto"}}>
        <table style={{width:"100%",borderCollapse:"collapse"}} data-testid="month-table">
          <thead><tr><th style={th}>Student</th><th style={{...th,textAlign:"right"}}>Lessons</th><th style={{...th,textAlign:"right"}}>Rate</th><th style={{...th,textAlign:"right"}}>Amount</th><th style={th}>Pays</th></tr></thead>
          <tbody>
            {active.map(x => (
              <tr key={x.s.id} data-testid="month-row" data-student={x.s.id}>
                <td style={td}>{x.s.name}<div style={{fontSize:11,color:"#8a8cb0"}}>{x.s.lessonDay}{x.r.d2.length || x.s.lessonsPerWeek == 2 && x.s.lessonDay2 ? " + " + x.s.lessonDay2 : ""}{x.s.lessonsPerWeek === "fortnightly" ? ", fortnightly" : ""}</div></td>
                <td style={num} data-testid="month-lessons">{x.r.d2.length ? x.r.d1.length + " + " + x.r.d2.length : x.r.lessons}</td>
                <td style={num}>{x.r.r1 || x.r.r2 ? rate(x) : <span style={{color:"#b8421f"}}>not set</span>}</td>
                <td style={{...num,fontWeight:700}} data-testid="month-amount">{feeMoney(x.r.amount)}</td>
                <td style={td}>{payName(x.s.payBy)}</td>
              </tr>
            ))}
            {other.map(s => (
              <tr key={s.id} data-testid="month-row-zero" style={{opacity:.65}}>
                <td style={td}>{s.name}<div style={{fontSize:11,color:"#8a8cb0"}}>{s.paused ? "Paused" : "No lesson time yet"}</div></td>
                <td style={num}>0</td><td style={num}>{s.fee ? feeMoney(s.fee) : ""}</td><td style={num}>{feeMoney(0)}</td><td style={td}>{payName(s.payBy)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
function feeCalc(s, key, studio, logs) {''')

rep('''function FeesView({ students, logs, onPatch }) {''', '''function FeesView({ students, logs, onPatch, overrides }) {''')
rep('''    <div data-testid="fees">
''', '''    <div data-testid="fees">
      <FeesByMonth students={students} studio={studio} overrides={overrides}/>
''')
rep('''{tab==="fees" && <FeesView students={students} logs={logs} onPatch={patchStudent}/>}''',
    '''{tab==="fees" && <FeesView students={students} logs={logs} onPatch={patchStudent} overrides={overrides}/>}''')
open(p, 'w', encoding='utf-8').write(s); print('ok', p)
