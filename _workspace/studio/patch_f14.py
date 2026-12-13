#!/usr/bin/env python3
"""Studio F14: money, part 1, home visits (her 12 Dec 21:37 "칸을 넣어줘"; Director's queue bundle 4, first half).
Exact-once replacements on teacher-dashboard.html as it is after F13 (apply_f13.sh; md5 1f0d960a...).
No database change: everything is in students.extra.
  visit: true        this student's lessons are home visits
  visitFee: number   the visit fee for each home-visit lesson, on top of the lesson rate
  sched.w["<weekKey>/<slot>"].visit      "yes" | "no"  that week only: a home visit / at the studio
  sched.w["<weekKey>/<slot>"].visitFee   number        that lesson's visit fee (blank = the student's)
  sched.add[i].visit                     "yes" | "no"  a one-off or make-up at home / at the studio
Fees: a visit fee is charged for every lesson on the invoice that is a home visit (never in a can't-come week, her 13 Dec; the lesson itself stays on the invoice),
never for a make-up (not on the invoice) or a closed day. It is its own line ("Home visits: 4 x $20.00"), before any line
she added by hand, inside the subtotal, so GST follows the student's GST setting. Term invoices count it on the term's
lesson dates. Usage: python3 patch_f14.py <in.html> <out.html>"""
import sys
src = open(sys.argv[1], encoding='utf-8').read()
R = []
def rep(old, new, tag): R.append((old, new, tag))

# 1. the student's form: Home visits + visit fee (after GST)
rep("""                {FEE_GST_MODES.map(([k, t]) => <option key={k} value={k}>{t}</option>)}
              </select>
            </label>
""", """                {FEE_GST_MODES.map(([k, t]) => <option key={k} value={k}>{t}</option>)}
              </select>
            </label>
            {/* Studio F14: home visits (her 12 Dec 21:37) */}
            <label className="flex items-center gap-2 text-sm mb-2" style={{color:"#26296b"}}>
              <input type="checkbox" checked={!!f.visit} onChange={e => set("visit", e.target.checked || undefined)} style={{accentColor:"#26296b"}} data-testid="sm-visit"/>
              Home visits <span className="text-xs" style={{color:"#9a9cc0"}}>(you go to the student; a house on the Schedule)</span>
            </label>
            {f.visit ? <label className="text-xs text-slate-400 block mb-2">Visit fee per lesson ($; on top of the lesson rate)
              <input type="number" min="0" step="0.5" inputMode="decimal" className="input text-sm" style={{marginTop:4,display:"block",maxWidth:160}} value={f.visitFee ?? ""} placeholder="$"
                onChange={e=>set("visitFee", e.target.value === "" ? "" : +e.target.value)} data-testid="sm-visitfee"/>
            </label> : null}
""", 'form')

# 2. the student page: a Home visit tag beside the lesson time
rep("""              {student.notConfirmed ? <SxTag notConf small/> : null}
              <button onClick={() => onEdit(student)}""", """              {student.notConfirmed ? <SxTag notConf small/> : null}
              {student.visit ? <SxVisit small fee={+student.visitFee || 0}/> : null}
              <button onClick={() => onEdit(student)}""", 'page')

# 3. helpers, after SxTag
rep("""// what a menu or popover change does to the data. mode: week | from | all.""", """/* Studio F14: home visits. A lesson is a home visit when its week says so ("yes" / "no"), else when the student's are; never in a can't-come week (her 13 Dec: no visit fee when the child cannot come). */
const fvOn = (s, w) => w && w.st === "cant" ? false : w && w.visit === "yes" ? true : w && w.visit === "no" ? false : !!(s && s.visit);
const fvFee = (s, w) => w && w.visitFee !== undefined && w.visitFee !== null && w.visitFee !== "" ? (+w.visitFee || 0) : (+(s && s.visitFee) || 0);
const fvAddOn = (s, a) => a && a.visit === "yes" ? true : a && a.visit === "no" ? false : !!(s && s.visit);
// the invoice lines for a list of [{ date, fee }] home visits: one line per fee, fee 0 left out
function feeVisitLines(list) {
  const by = {};
  list.filter(v => v.fee > 0).forEach(v => { (by[v.fee] = by[v.fee] || []).push(v.date); });
  return Object.keys(by).map(Number).sort((a, b) => b - a).map(fee => {
    const n = by[fee].length;
    return { label: "Home visit" + (n === 1 ? "" : "s") + ": " + n + " x " + feeMoney(fee), amount: feeCents(n * fee), auto: "visit", n, fee, dates: by[fee].sort() };
  });
}
const HOUSE = ({ size, color }) => <svg viewBox="0 0 12 12" width={size || 10} height={size || 10} aria-hidden="true" style={{display:"inline-block",verticalAlign:"-1px",flexShrink:0}}><path d="M1.5 6 L6 2 L10.5 6 M3 5 V10 H9 V5" fill="none" stroke={color || "currentColor"} strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round"/><path d="M5.1 10 V7.6 H6.9 V10" fill="none" stroke={color || "currentColor"} strokeWidth="1.2"/></svg>;
const SxVisit = ({ small, fee }) => <span data-testid="sx-visit" style={{ display: "inline-flex", alignItems: "center", gap: 3, fontSize: small ? 10 : 11, fontWeight: 800, padding: small ? "0 6px" : "1px 7px", borderRadius: 99, whiteSpace: "nowrap", lineHeight: 1.45, marginRight: 4, background: "#fffefa", color: "#26296b", border: "1.5px solid #26296b" }}><HOUSE size={small ? 9 : 10}/>Home visit{fee ? " · " + feeMoney(fee) : ""}</span>;
// what a menu or popover change does to the data. mode: week | from | all.""", 'helpers')

# 4. the week's lessons carry visit / visitFee
rep("""        st, notConf: !!s.notConfirmed, durSet: !!(w && +w.dur), wk: weekKey });""",
    """        st, notConf: !!s.notConfirmed, durSet: !!(w && +w.dur), wk: weekKey, visit: fvOn(s, w), visitFee: fvFee(s, w), visitSet: !!(w && (w.visit || (w.visitFee !== undefined && w.visitFee !== null && w.visitFee !== ""))) });""", 'week1')
rep("""        fortnightly: false, fortActive: true, st: kind, notConf: !!s.notConfirmed, addId: a.id, item: a, wk: weekKey });""",
    """        fortnightly: false, fortActive: true, st: kind, notConf: !!s.notConfirmed, addId: a.id, item: a, wk: weekKey, visit: fvAddOn(s, a), visitFee: +s.visitFee || 0 });""", 'week2')

# 5. the lesson menu: the tag, a line about the fee, and the buttons
rep("""            <SxTag st={item.st} notConf={item.notConf}/>
            {note ?""", """            <SxTag st={item.st} notConf={item.notConf}/>
            {item.visit ? <SxVisit fee={item.st === "makeup" || item.st === "holiday" ? 0 : item.visitFee}/> : null}
            {note ?""", 'menu-tag')
rep("""  const openForm = (k) => { setForm(k); setFd(k === "makeup" ? { date: next7, time: item.time, dur: item.dur } : { date: item.date, time: item.time, dur: item.dur }); };""",
    """  const openForm = (k) => { setForm(k); setFd(k === "makeup" ? { date: next7, time: item.time, dur: item.dur } : k === "visitfee" ? { fee: (sxW(s, wk, slot) || {}).visitFee ?? "" } : { date: item.date, time: item.time, dur: item.dur }); };
  // Studio F14: this lesson at home or at the studio; back to the student's usual when it matches
  const setVisitW = (on) => patch(b => sxSetW(b, wk, slot, on ? { visit: on === !!s.visit ? null : "yes" } : { visit: s.visit ? "no" : null, visitFee: null }));
  const setVisitAdd = (on) => patch(b => sxEditItem(b, item.addId, { visit: on === !!s.visit ? undefined : (on ? "yes" : "no") }));""", 'menu-fns')
rep("""        {form ? (
          <div style={{marginTop:10}} data-testid="slot-menu-form">
            <p style={{margin:"0 0 6px",fontSize:13,fontWeight:800,color:"#26296b"}}>{form === "makeup" ? "Make-up lesson" : "Change date or time"}</p>""",
    """        {form === "visitfee" ? (
          <div style={{marginTop:10}} data-testid="slot-menu-form">
            <p style={{margin:"0 0 6px",fontSize:13,fontWeight:800,color:"#26296b"}}>Visit fee for this lesson</p>
            <label className="text-xs" style={{color:"#6d6f9c",display:"block"}}>$ (blank = {firstNameOf(name)}’s usual {feeMoney(+s.visitFee || 0)})
              <input type="number" min="0" step="0.5" inputMode="decimal" className="input" style={{padding:"6px 8px",fontSize:13,marginTop:3,width:110,display:"block"}} value={fd.fee ?? ""} onChange={e => setFd({ fee: e.target.value })} data-testid="sm-f-visitfee"/></label>
            <div style={{display:"flex",gap:6,marginTop:10}}>
              <button className="pb-act primary" data-testid="sm-form-save" onClick={() => patch(b => sxSetW(b, wk, slot, { visit: s.visit ? null : "yes", visitFee: fd.fee === "" || fd.fee == null ? null : +fd.fee }))}>Save</button>
              <button className="pb-act quiet" onClick={() => setForm(null)}>Back</button>
            </div>
          </div>
        ) : form ? (
          <div style={{marginTop:10}} data-testid="slot-menu-form">
            <p style={{margin:"0 0 6px",fontSize:13,fontWeight:800,color:"#26296b"}}>{form === "makeup" ? "Make-up lesson" : "Change date or time"}</p>""", 'menu-form')
rep("""              {item.st !== "holiday" && <button style={btn} data-testid="sm-makeup" onClick={() => openForm("makeup")}>Make-up lesson…<span style={sub}>Pick a date and time; not on the invoice</span></button>}
            </> : <>""", """              {item.st !== "holiday" && <button style={btn} data-testid="sm-makeup" onClick={() => openForm("makeup")}>Make-up lesson…<span style={sub}>Pick a date and time; not on the invoice</span></button>}
              {item.st !== "holiday" && item.st !== "cant" && (item.visit
                ? <button style={btn} data-testid="sm-visit-off" onClick={() => setVisitW(false)}>At the studio this week<span style={sub}>No visit fee for this lesson</span></button>
                : <button style={btn} data-testid="sm-visit-on" onClick={() => setVisitW(true)}>Home visit this week<span style={sub}>{+s.visitFee ? "Adds the visit fee, " + feeMoney(+s.visitFee) : "Set the visit fee in Edit student, or here"}</span></button>)}
              {item.st !== "holiday" && item.st !== "cant" && item.visit && <button style={btn} data-testid="sm-visitfee" onClick={() => openForm("visitfee")}>Visit fee for this lesson…<span style={sub}>{feeMoney(item.visitFee)}{(sxW(s, wk, slot) || {}).visitFee != null && (sxW(s, wk, slot) || {}).visitFee !== "" ? " (set for this lesson)" : " (the usual)"}</span></button>}
            </> : <>""", 'menu-btn1')
rep("""              <button style={btn} data-testid="sm-remove" onClick={() => patch(b => sxDropItem(b, item.addId))}>Remove this {item.kind === "makeup" ? "make-up" : "one-off lesson"}</button>""",
    """              <button style={btn} data-testid="sm-remove" onClick={() => patch(b => sxDropItem(b, item.addId))}>Remove this {item.kind === "makeup" ? "make-up" : "one-off lesson"}</button>
              {item.visit ? <button style={btn} data-testid="sm-visit-off" onClick={() => setVisitAdd(false)}>At the studio<span style={sub}>{item.kind === "makeup" ? "A make-up has no visit fee either way" : "No visit fee for this lesson"}</span></button>
                : <button style={btn} data-testid="sm-visit-on" onClick={() => setVisitAdd(true)}>Home visit<span style={sub}>{item.kind === "makeup" ? "A make-up has no visit fee" : "Adds the visit fee, " + feeMoney(+s.visitFee || 0)}</span></button>}""", 'menu-btn2')

# 6. fees by month: each lesson's week is kept so its visit can be read
rep("""function feeMonthSlot(s, slot, ym, studio, overrides) {
  const day = slot === 2 ? s.lessonDay2 : s.lessonDay;""", """function feeMonthSlot(s, slot, ym, studio, overrides) { return feeMonthSlotW(s, slot, ym, studio, overrides).map(x => x.at); }
// Studio F14: the same dates with their week (Monday key), for the visit fee
function feeMonthSlotW(s, slot, ym, studio, overrides) {
  const day = slot === 2 ? s.lessonDay2 : s.lessonDay;""", 'slotw1')
rep("""    if (at.slice(0, 7) === ym) out.push(at);
  }
  return out.sort();
}""", """    if (at.slice(0, 7) === ym) out.push({ at, wk });
  }
  return out.sort((a, b) => a.at.localeCompare(b.at));
}
// Studio F14: the month's home visits [{ date, fee }]: every lesson on the month's invoice that is a home visit (one-offs too, never a make-up)
function feeVisitMonth(s, ym, studio, overrides) {
  const out = [];
  [1, 2].forEach(slot => feeMonthSlotW(s, slot, ym, studio, overrides).forEach(x => { const w = sxW(s, x.wk, slot); if (fvOn(s, w)) out.push({ date: x.at, fee: fvFee(s, w) }); }));
  sxAdds(s).filter(a => a.kind !== "makeup" && a.date.slice(0, 7) === ym).forEach(a => { if (fvAddOn(s, a)) out.push({ date: a.date, fee: +s.visitFee || 0 }); });
  return out;
}
// Studio F14: a term's home visits, on the term's lesson dates (as the term invoice counts them)
function feeVisitTerm(s, term, holidays) {
  const out = [], [d1, d2] = feeSlotDates(s, term, holidays);
  [[d1, 1], [d2, 2]].forEach(([ds, slot]) => ds.forEach(d => { const w = sxW(s, ymdLocal(feeMonday(new Date(d + "T12:00:00"))), slot); if (fvOn(s, w)) out.push({ date: d, fee: fvFee(s, w) }); }));
  return out;
}""", 'slotw2')

# 7. term invoice: visit lines first, then her own lines
rep("""  const extras = (inv.extras || []).filter(x => x && x.label && +x.amount), extraSum = extras.reduce((a, x) => a + (+x.amount), 0);
  const fee = +s.fee || 0, extras_ = extras;""", """  const extras = feeVisitLines(feeVisitTerm(s, term, studio.holidays)).concat((inv.extras || []).filter(x => x && x.label && +x.amount)), extraSum = extras.reduce((a, x) => a + (+x.amount), 0);
  const fee = +s.fee || 0, extras_ = extras;""", 'term')
# 8. month invoice
rep("""  const extras = (inv.extras || []).filter(x => x && x.label && +x.amount), extraSum = extras.reduce((a, x) => a + (+x.amount), 0);
  const fee = r.r1, fee2 = r.r2, twice = s.lessonsPerWeek == 2 && !!s.lessonDay2;""", """  const extras = feeVisitLines(feeVisitMonth(s, ym, studio, overrides)).concat((inv.extras || []).filter(x => x && x.label && +x.amount)), extraSum = extras.reduce((a, x) => a + (+x.amount), 0);
  const fee = r.r1, fee2 = r.r2, twice = s.lessonsPerWeek == 2 && !!s.lessonDay2;""", 'month')

# 9. the fee card: a visit line cannot be removed there (it follows the Schedule); remove keeps her own lines' places
rep("""            {c.extras.map((x, i) => (
              <div key={i} className="flex items-center gap-2 text-sm mt-1" style={{color:"#4a4d86"}} data-testid="fee-extra">
                <span>{x.label}</span><b>{+x.amount < 0 ? "-" : "+"}{feeMoney(Math.abs(+x.amount))}</b>
                <button className="text-xs underline" style={{color:"#9a9cc0"}} onClick={() => patchInv(s, { extras: (inv.extras || []).filter((_, j) => j !== i) })} aria-label={"Remove " + x.label}>remove</button>
              </div>
            ))}""", """            {c.extras.map((x, i) => x.auto === "visit" ? (
              <div key={"v" + i} className="flex flex-wrap items-center gap-2 text-sm mt-1" style={{color:"#4a4d86"}} data-testid="fee-visit">
                <HOUSE size={11} color="#26296b"/><span>{x.label}</span><b>+{feeMoney(x.amount)}</b>
                <span className="text-xs" style={{color:"#9a9cc0"}}>{byMonth ? x.dates.map(d => fmtShort(d)).join(", ") + " · " : ""}from the Schedule; the fee is in Edit student</span>
              </div>
            ) : (
              <div key={i} className="flex items-center gap-2 text-sm mt-1" style={{color:"#4a4d86"}} data-testid="fee-extra">
                <span>{x.label}</span><b>{+x.amount < 0 ? "-" : "+"}{feeMoney(Math.abs(+x.amount))}</b>
                <button className="text-xs underline" style={{color:"#9a9cc0"}} onClick={() => { const nv = c.extras.filter(y => y.auto === "visit").length; patchInv(s, { extras: (inv.extras || []).filter(y => y && y.label && +y.amount).filter((_, j) => j !== i - nv) }); }} aria-label={"Remove " + x.label}>remove</button>
              </div>
            ))}""", 'card')

# 10. By month: the student's row says how many home visits
rep("""{x.s.lessonsPerWeek === "fortnightly" ? ", fortnightly" : ""}{x.s.notConfirmed ? " · Not confirmed" : ""}</div></td>""",
    """{x.s.lessonsPerWeek === "fortnightly" ? ", fortnightly" : ""}{x.s.notConfirmed ? " · Not confirmed" : ""}{x.c.extras.some(e => e.auto === "visit") ? <span data-testid="month-visits"> · <HOUSE size={9}/> {x.c.extras.filter(e => e.auto === "visit").reduce((a, e) => a + e.n, 0)} home visit{x.c.extras.filter(e => e.auto === "visit").reduce((a, e) => a + e.n, 0) === 1 ? "" : "s"} {feeMoney(x.c.extras.filter(e => e.auto === "visit").reduce((a, e) => a + e.amount, 0))}</span> : null}</div></td>""", 'bymonth')

# 11. Today: the tag on the lesson row
rep("""                  {(slot.st || slot.notConf) ? <div style={{margin:"3px 0 1px"}}><SxTag st={slot.st} notConf={slot.notConf} small/></div> : null}""",
    """                  {(slot.st || slot.notConf || slot.visit) ? <div style={{margin:"3px 0 1px"}}><SxTag st={slot.st} notConf={slot.notConf} small/>{slot.visit ? <SxVisit small/> : null}</div> : null}""", 'today')

# 12. Schedule: a small house before the name
rep("""                        {todayStatus === "logged" ? "✓ " : ""}{s.name}{s.paused ? " (paused)" : ""}""",
    """                        {todayStatus === "logged" ? "✓ " : ""}{slot.visit ? <span data-testid="slot-visit" title="Home visit" style={{marginRight:2}}><HOUSE size={9}/></span> : null}{s.name}{s.paused ? " (paused)" : ""}""", 'sched')

for old, new, tag in R:
    n = src.count(old)
    if n != 1: sys.exit('patch %s: found %d times' % (tag, n))
    src = src.replace(old, new)
open(sys.argv[2], 'w', encoding='utf-8').write(src)
print('ok', len(R), 'replacements')
