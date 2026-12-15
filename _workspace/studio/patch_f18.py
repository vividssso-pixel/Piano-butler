#!/usr/bin/env python3
"""Studio F18 (her 15 Dec 2026 11:01; Director's note 12:58): extra charges per student, families linked from the
student's page, GST per student shown at the top of the student's page.

A patch on F17's tested teacher-dashboard.html (md5 67b629b4...). Exact-once replacements; stops if any is missing.
No database change: everything lives in students.extra
  charges: [{ id, name, amount, gst (bool), every: "lesson" | "month" | "once", date (once), from (lesson / month), visit (bool) }]
  famId:   a group id shared by the brothers and sisters linked together
Old data stays readable: a student with no `charges` but F14's visit / visitFee shows (and is charged) a "Home visit"
line, every lesson, GST as before; an old typed `family` shared by two or more students still makes one family.

usage: python3 patch_f18.py <in.html> <out.html>
"""
import sys

src = open(sys.argv[1], encoding="utf-8").read()
R = []
F18 = """/* ===== Studio F18 (her 15 Dec 2026 11:01): extra charges, linked families, GST on the student page ===== */
/* Studio F18 (her 15 Dec 11:01): extra charges per student. students.extra.charges = [{ id, name, amount, gst, every, date,
   from, visit }]: every "lesson" (each lesson counted on the invoice, one-offs too, never a make-up, not in a can't-come
   week, not on a date left off), every "month" (once on each month's invoice that has a lesson; a term invoice: once per
   month its lessons touch) or "once" (on the invoice that holds its date). A minus amount is a discount. gst false = no
   GST on the line (the rest is taxed the student's way). The line ticked `visit` is F14's home visit: its weeks keep the
   Schedule's house and "at the studio / home visit this week / visit fee for this lesson"; its amount is visitFee.
   With no `charges` yet, F14's visit / visitFee reads as one such line, named "Home visit", GST as before. */
const chgId = () => "c" + Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
function chgList(s) {
  if (s && Array.isArray(s.charges)) return s.charges.filter(x => x && typeof x === "object");
  return s && s.visit ? [{ id: "hv", name: "Home visit", amount: +s.visitFee || 0, every: "lesson", gst: true, visit: true }] : [];
}
const chgVisitOf = (list) => (list || []).find(x => x && x.visit && x.every === "lesson") || null;
function chgNorm(extra) {
  if (!extra || !Array.isArray(extra.charges)) return {};
  const v = chgVisitOf(extra.charges);
  return { visit: v ? true : undefined, visitFee: v ? (+v.amount || 0) : extra.visitFee };
}
// what Save writes: the list, and the home visit line's amount as F14's visitFee (an old visitFee is kept when no line has it)
const chgPatch = (s, arr) => { const v = chgVisitOf(arr); return { charges: arr, visit: v ? true : undefined, visitFee: v ? (+v.amount || 0) : (s && s.visitFee) }; };
const chgOn = (x) => x && +x.amount && (x.every === "lesson" || x.every === "month" || (x.every === "once" && /^\\d{4}-\\d{2}-\\d{2}$/.test(String(x.date || ""))));
const chgName = (x) => String((x && x.name) || "").trim() || "Extra charge";
const chgFrom = (x, d) => !x.from || String(d) >= String(x.from);
const CHG_EVERY = [["lesson", "Every lesson"], ["month", "Every month"], ["once", "One-off"]];
const chgWhen = (x) => x.every === "once" ? "one-off, " + fmtShort(x.date) : (x.every === "month" ? "every month" : "every lesson") + (x.from ? " from " + fmtShort(x.from) : "");
// the lines for a list of the student's counted lesson dates; months: the months that hold a lesson
function chgLines(s, dates, inRange, visitDates) {
  const out = []; let free = 0;
  const push = (x, l) => { out.push({ ...l, auto: x.visit && x.every === "lesson" ? "visit" : "charge", chg: x.id }); if (x.gst === false) free += l.amount; };
  // the home visit: F14's own count (a week or a one-off marked "home visit" counts even for a student who is not a
  // visit student, at the old visit fee), named and taxed as the student's home visit line, from its date
  const vx = chgVisitOf(chgList(s)) || { id: "hv", name: "Home visit", gst: true }, vn = chgName(vx);
  feeVisitLines(visitDates.filter(v => chgFrom(vx, v.date))).forEach(l => push({ ...vx, visit: true, every: "lesson" }, vn === "Home visit" ? l : { ...l, label: l.label.replace(/^Home visits?/, vn) }));
  chgList(s).filter(chgOn).filter(x => !(x.visit && x.every === "lesson")).forEach(x => {
    const name = chgName(x), amt = +x.amount;
    if (x.every === "lesson") {
      const d = dates.filter(v => chgFrom(x, v)), n = d.length;
      if (n) push(x, { label: name + ": " + n + " x " + (amt < 0 ? "-" : "") + feeMoney(Math.abs(amt)), amount: feeCents(n * amt), n, fee: amt, dates: d });
    } else if (x.every === "month") {
      const ms = [...new Set(dates.concat([]).filter(v => chgFrom(x, v.slice(0, 7) + "-31")).map(v => v.slice(0, 7)))].sort(), n = ms.length;
      if (n) push(x, { label: name + (n > 1 ? ": " + n + " months x " + (amt < 0 ? "-" : "") + feeMoney(Math.abs(amt)) : ""), amount: feeCents(n * amt), n, fee: amt, dates: [] });
    } else if (inRange(x.date)) {
      push(x, { label: name + " (" + fmtShort(x.date) + ")", amount: feeCents(amt), n: 1, fee: amt, dates: [x.date] });
    }
  });
  return { lines: out, free: feeCents(free) };
}
// a month: the lessons on the invoice (F11's count, F16's dates left off out), not in a can't-come week
function chgMonthLines(s, ym, studio, overrides) {
  const off = feeOff(s, ym), d = [];
  [1, 2].forEach(slot => feeMonthSlotW(s, slot, ym, studio, overrides).forEach(x => { const w = sxW(s, x.wk, slot); if (!(w && w.st === "cant") && !off.includes(x.at)) d.push(x.at); }));
  sxAdds(s).filter(a => a.kind !== "makeup" && a.date.slice(0, 7) === ym && !off.includes(a.date)).forEach(a => d.push(a.date));
  // "every month": a month with a lesson, also when every date in it is left off
  const any = [1, 2].some(slot => feeMonthSlot(s, slot, ym, studio, overrides).length) || sxAdds(s).some(a => a.kind !== "makeup" && a.date.slice(0, 7) === ym);
  const r = chgLines(s, d.sort(), (x) => String(x).slice(0, 7) === ym, feeVisitMonth(s, ym, studio, overrides));
  if (any && !d.length) { const m = chgLines(s, [ym + "-01"], () => false, []); r.lines = r.lines.concat(m.lines.filter(l => chgList(s).some(x => x.id === l.chg && x.every === "month"))); r.free = feeCents(r.free + m.lines.filter(l => chgList(s).some(x => x.id === l.chg && x.every === "month" && x.gst === false)).reduce((a, l) => a + l.amount, 0)); }
  return r;
}
// a term: the term's lesson dates (as the term invoice counts them), not in a can't-come week
function chgTermLines(s, term, holidays) {
  const d = [], [d1, d2] = feeSlotDates(s, term, holidays);
  [[d1, 1], [d2, 2]].forEach(([ds, slot]) => ds.forEach(x => { const w = sxW(s, ymdLocal(feeMonday(new Date(x + "T12:00:00"))), slot); if (!(w && w.st === "cant")) d.push(x); }));
  return chgLines(s, d.sort(), (x) => !!(term && term.start && term.end && x >= term.start && x <= term.end), feeVisitTerm(s, term, holidays));
}
// one charge line, as words (the student's page and Edit)
function ChargesEditor({ value, onChange, gstMode }) {
  const list = value || [];
  const up = (i, p) => onChange(list.map((x, j) => j === i ? { ...x, ...p } : p.visit ? { ...x, visit: false } : x));
  const inp = { padding: "5px 8px", fontSize: 13, borderRadius: 8, border: "1px solid #dcdcea", background: "#fff", color: "#26296b", minWidth: 0 };
  return <div data-testid="chg-editor">
    {list.map((x, i) => (
      <div key={x.id || i} className="mb-2" data-testid="chg-edit-row" style={{ border: "1px solid #ecebf5", borderRadius: 10, padding: 8 }}>
        <div className="flex flex-wrap items-center gap-2">
          <input style={{ ...inp, flex: "2 1 130px" }} value={x.name || ""} maxLength={40} placeholder="Name, e.g. Home visit, Books" onChange={e => up(i, { name: e.target.value })} data-testid="chg-name" aria-label="Name"/>
          <input style={{ ...inp, flex: "1 1 70px", maxWidth: 110 }} type="number" step="0.5" inputMode="decimal" value={x.amount ?? ""} placeholder="$" onChange={e => up(i, { amount: e.target.value === "" ? "" : +e.target.value })} data-testid="chg-amount" aria-label="Amount ($; a minus is a discount)"/>
          <select style={{ ...inp, flex: "1 1 135px" }} value={x.every || "lesson"} onChange={e => up(i, { every: e.target.value, date: e.target.value === "once" ? (x.date || todayStr()) : x.date, visit: e.target.value === "lesson" ? x.visit : false })} data-testid="chg-every" aria-label="How it repeats">
            {CHG_EVERY.map(([k, t]) => <option key={k} value={k}>{t}</option>)}
          </select>
          {x.every === "once"
            ? <input style={{ ...inp, flex: "1 1 120px" }} type="date" value={x.date || ""} onChange={e => up(i, { date: e.target.value })} data-testid="chg-date" aria-label="Date"/>
            : <label className="text-xs" style={{ color: "#6d6f9c", display: "inline-flex", alignItems: "center", gap: 4 }}>from<input style={{ ...inp, width: 130 }} type="date" value={x.from || ""} onChange={e => up(i, { from: e.target.value || undefined })} data-testid="chg-from" aria-label="From (blank = always)"/></label>}
          <button type="button" className="text-xs underline" style={{ color: "#9a9cc0" }} onClick={() => onChange(list.filter((_, j) => j !== i))} data-testid="chg-remove" aria-label={"Remove " + chgName(x)}>remove</button>
        </div>
        <div className="flex flex-wrap items-center gap-x-4 gap-y-1 mt-1.5 text-xs" style={{ color: "#4a4d86" }}>
          <label style={{ display: "inline-flex", alignItems: "center", gap: 5 }}><input type="checkbox" checked={x.gst !== false} onChange={e => up(i, { gst: e.target.checked })} style={{ accentColor: "#26296b" }} data-testid="chg-gst"/>GST{gstMode === "none" ? " (this student has no GST)" : ""}</label>
          {x.every === "lesson" ? <label style={{ display: "inline-flex", alignItems: "center", gap: 5 }}><input type="checkbox" checked={!!x.visit} onChange={e => up(i, { visit: e.target.checked })} style={{ accentColor: "#26296b" }} data-testid="chg-visit"/><HOUSE size={10} color="#26296b"/>Home visit (a house on the Schedule)</label> : null}
        </div>
      </div>))}
    <button type="button" className="pb-act" style={{ padding: "3px 11px", fontSize: 12.5 }} onClick={() => onChange(list.concat([{ id: chgId(), name: "", amount: "", every: "lesson", gst: false, from: todayStr() }]))} data-testid="chg-add">+ Add a charge</button>
  </div>;
}
/* Studio F18 (her 15 Dec 11:01): the student's fees at a glance, near the top of the student's page: GST (F10's choice),
   the extra charges (edit in place) and the family (link brothers and sisters that are already students; unlink). */
function StudentFeesCard({ student, students, onPatch, chgEd, setChgEd, famPick, setFamPick }) {
  const list = chgList(student), fam = famMembers(students, student), inFam = fam.length > 1;
  const pill = { display: "inline-block", fontSize: 12, padding: "1px 8px", borderRadius: 99, background: "#f6f6fb", color: "#4a4d86", border: "1px solid #e4e4f0" };
  const link = (o) => {
    const id = student.famId || o.famId || ("f" + Date.now().toString(36) + Math.random().toString(36).slice(2, 5));
    const ids = new Set([student.id, o.id].concat(famMembers(students, student).map(x => x.id), famMembers(students, o).map(x => x.id)));
    students.filter(x => ids.has(x.id)).concat(ids.has(student.id) && !students.some(x => x.id === student.id) ? [student] : []).forEach(x => onPatch(x, { famId: id, family: undefined }));
    setFamPick(null);
  };
  const unlink = () => {
    const rest = fam.filter(x => x.id !== student.id);
    onPatch(student, { famId: undefined, family: undefined });
    if (rest.length === 1) onPatch(rest[0], { famId: undefined, family: undefined });   // one left alone is no family
  };
  const q = String(famPick || "").trim().toLowerCase();
  const picks = famPick == null ? [] : students.filter(x => !x.test && x.id !== student.id && !(inFam && fam.some(m => m.id === x.id)) && (!q || String(x.name || "").toLowerCase().includes(q))).sort((a, b) => String(a.name).localeCompare(String(b.name))).slice(0, 8);
  return (
    <div className="card p-4 mb-3 no-print" data-testid="detail-fees">
      <div className="flex flex-wrap items-center gap-2 mb-2">
        <SimpleHead title="Fees"/>
        <label className="text-sm" style={{ color: "#26296b", display: "inline-flex", alignItems: "center", gap: 6, fontWeight: 600 }}>GST
          <select className="input text-sm" style={{ width: "auto", padding: "4px 8px" }} value={feeGstMode(student)} onChange={e => onPatch(student, { gstMode: e.target.value })} data-testid="detail-gst">
            {FEE_GST_MODES.map(([k, t]) => <option key={k} value={k}>{t}</option>)}
          </select>
        </label>
        {+student.fee ? <span style={pill}>{feeMoney(+student.fee)} a lesson</span> : null}
      </div>
      <div data-testid="detail-charges">
        <p className="text-xs font-bold mb-1" style={{ color: "#6d6f9c", letterSpacing: ".04em", textTransform: "uppercase" }}>Extra charges</p>
        {chgEd ? <>
          <ChargesEditor value={chgEd} gstMode={feeGstMode(student)} onChange={setChgEd}/>
          <div className="flex gap-2 mt-2">
            <button className="pb-act primary" style={{ padding: "4px 14px", fontSize: 13 }} onClick={() => { const arr = chgEd.map(x => ({ ...x, name: String(x.name || "").trim(), amount: x.amount === "" ? 0 : +x.amount || 0 })); onPatch(student, b => chgPatch(b, arr)); setChgEd(null); }} data-testid="chg-save">Save</button>
            <button className="pb-act" style={{ padding: "4px 14px", fontSize: 13 }} onClick={() => setChgEd(null)} data-testid="chg-cancel">Cancel</button>
          </div>
        </> : <>
          {list.length ? list.map((x, i) => (
            <div key={x.id || i} className="flex flex-wrap items-center gap-x-2 text-sm" style={{ color: "#26296b", padding: "2px 0" }} data-testid="chg-row">
              {x.visit && x.every === "lesson" ? <HOUSE size={11} color="#26296b"/> : null}<span style={{ fontWeight: 600 }}>{chgName(x)}</span>
              <span>{+x.amount < 0 ? "-" : ""}{feeMoney(Math.abs(+x.amount || 0))}</span>
              <span className="text-xs" style={{ color: "#6d6f9c" }}>{chgWhen(x)}{x.gst === false ? " · no GST" : feeGstMode(student) !== "none" ? " · GST" : ""}</span>
            </div>)) : <p className="text-sm" style={{ color: "#9a9cc0" }}>None.</p>}
          <button className="pb-act mt-1" style={{ padding: "3px 11px", fontSize: 12.5 }} onClick={() => setChgEd(list.map(x => ({ ...x })))} data-testid="chg-open">{list.length ? "Edit charges" : "+ Add a charge"}</button>
        </>}
      </div>
      <div className="mt-3" data-testid="detail-family">
        <p className="text-xs font-bold mb-1" style={{ color: "#6d6f9c", letterSpacing: ".04em", textTransform: "uppercase" }}>Family</p>
        {inFam ? <div className="flex flex-wrap items-center gap-2 text-sm" style={{ color: "#26296b" }}>
          <span data-testid="fam-members">{famName(fam)} family: {fam.map(x => x.name).join(", ")}</span>
          <span className="text-xs" style={{ color: "#6d6f9c" }}>one invoice</span>
          <button className="text-xs underline" style={{ color: "#9a9cc0" }} onClick={unlink} data-testid="fam-unlink">Unlink {firstNameOf(student.name)}</button>
        </div> : <p className="text-sm" style={{ color: "#9a9cc0" }}>Not linked.</p>}
        {famPick == null ? <button className="pb-act mt-1" style={{ padding: "3px 11px", fontSize: 12.5 }} onClick={() => setFamPick("")} data-testid="fam-link">Link family</button> : (
          <div className="mt-1" data-testid="fam-picker">
            <input className="input text-sm" style={{ maxWidth: 260 }} autoFocus value={famPick} placeholder="Search a student by name" onChange={e => setFamPick(e.target.value)} data-testid="fam-search"/>
            <div className="flex flex-wrap gap-1.5 mt-1.5">
              {picks.map(x => <button key={x.id} className="pb-act" style={{ padding: "3px 10px", fontSize: 12.5 }} onClick={() => link(x)} data-testid="fam-pick">{x.name}{famMembers(students, x).length > 1 ? " (+ family)" : ""}</button>)}
              {!picks.length ? <span className="text-xs" style={{ color: "#9a9cc0" }}>No student found.</span> : null}
              <button className="text-xs underline" style={{ color: "#9a9cc0" }} onClick={() => setFamPick(null)} data-testid="fam-cancel">Cancel</button>
            </div>
          </div>)}
      </div>
    </div>
  );
}
"""

# 1. read: when a student has a charges list, its "Home visit" line (if any) is the visit / visitFee F14's Schedule uses
R.append(("""    // Spread remaining extra fields (startDate already handled above)
    ...extra,
  };
};""", """    // Spread remaining extra fields (startDate already handled above)
    ...extra,
    ...chgNorm(extra),   // Studio F18
  };
};"""))

# 2. Edit student: the Home visits box, the visit fee and the typed Family field -> Extra charges + a family note
R.append(("""            {/* Studio F14: home visits (her 12 Dec 21:37) */}
            <label className="flex items-center gap-2 text-sm mb-2" style={{color:"#26296b"}}>
              <input type="checkbox" checked={!!f.visit} onChange={e => set("visit", e.target.checked || undefined)} style={{accentColor:"#26296b"}} data-testid="sm-visit"/>
              Home visits <span className="text-xs" style={{color:"#9a9cc0"}}>(you go to the student; a house on the Schedule)</span>
            </label>
            {f.visit ? <label className="text-xs text-slate-400 block mb-2">Visit fee per lesson ($; on top of the lesson rate)
              <input type="number" min="0" step="0.5" inputMode="decimal" className="input text-sm" style={{marginTop:4,display:"block",maxWidth:160}} value={f.visitFee ?? ""} placeholder="$"
                onChange={e=>set("visitFee", e.target.value === "" ? "" : +e.target.value)} data-testid="sm-visitfee"/>
            </label> : null}
            {/* Studio F15: family invoices (her 12 Dec 21:37) */}
            <label className="text-xs text-slate-400 block mb-2">Family <span style={{color:"#9a9cc0"}}>(brothers and sisters: give each the same family name and their invoices become one)</span>
              <input className="input text-sm" style={{marginTop:4,display:"block",maxWidth:220}} value={f.family || ""} placeholder="e.g. Park" maxLength={40}
                onChange={e=>set("family", e.target.value)} data-testid="sm-family"/>
            </label>""", """            {/* Studio F18 (her 15 Dec 11:01): extra charges, each with its own name, amount, GST tick and how it repeats */}
            <div className="mb-2" data-testid="sm-charges">
              <p className="text-xs text-slate-400 mb-1">Extra charges <span style={{color:"#9a9cc0"}}>(home visit, books, …: on this student's invoices)</span></p>
              <ChargesEditor value={chgList(f)} gstMode={feeGstMode(f)} onChange={arr => setF(p => ({ ...p, ...chgPatch(p, arr) }))}/>
            </div>
            <p className="text-xs mb-2" style={{color:"#9a9cc0"}} data-testid="sm-family-note">Brothers and sisters: link them with “Link family” on the student's page; their invoices become one.</p>"""))

# 3. the money: extra charges as invoice lines (month and term), a family's members by its group id
R.append(("""/* Studio F15: family invoices. Children with the same Family name (case and spaces ignored), two or more, not paused, not test. */
const famKey = (s) => String((s && s.family) || "").trim().replace(/\\s+/g, " ").toLowerCase();""",
"""/* Studio F15: family invoices. Children with the same Family name (case and spaces ignored), two or more, not paused, not test.
   Studio F18: the family is the group linked on the student's page (famId); an old typed Family name still groups. */
const famKey = (s) => s && s.famId ? "id:" + s.famId : String((s && s.family) || "").trim().replace(/\\s+/g, " ").toLowerCase();
const famName = (list) => {
  const t = list.map(s => String(s.family || "").trim().replace(/\\s+/g, " ")).find(Boolean);
  if (t && !list.some(s => s.famId)) return t;
  const last = list.map(s => String(s.name || "").trim().split(/\\s+/)).map(p => p.length > 1 ? p[p.length - 1] : "");
  return last[0] && last.every(x => x.toLowerCase() === last[0].toLowerCase()) ? last[0] : feeAnd(list.map(s => firstNameOf(s.name)));
};
const famMembers = (students, s) => { const k = famKey(s); return k ? (students || []).filter(x => !x.test && famKey(x) === k) : []; };"""))

R.append(("""  Object.keys(by).forEach(k => { if (by[k].length > 1) out.push({ fam: k, name: String(by[k][0].s.family).trim().replace(/\\s+/g, " "), kids: by[k] }); });""",
"""  Object.keys(by).forEach(k => { if (by[k].length > 1) out.push({ fam: k, name: famName(by[k].map(r => r.s)), kids: by[k] }); });"""))

# 4. month invoice: the charges replace F14's visit lines (the home visit line is still F14's own count)
R.append(("""  const own = feeOwnLines(inv, feeGstMode(s)), free = own.filter(x => x.gst === false).reduce((a, x) => a + x.amount, 0);   // Studio F16
  const extras = feeVisitLines(feeVisitMonth(s, ym, studio, overrides)).concat(own), extraSum = extras.reduce((a, x) => a + (+x.amount), 0);""",
"""  const ch = chgMonthLines(s, ym, studio, overrides);   // Studio F18: the student's extra charges (the home visit among them)
  const own = feeOwnLines(inv, feeGstMode(s)), free = feeCents(own.filter(x => x.gst === false).reduce((a, x) => a + x.amount, 0) + ch.free);   // Studio F16
  const extras = ch.lines.concat(own), extraSum = extras.reduce((a, x) => a + (+x.amount), 0);"""))

# 5. term invoice
R.append(("""  const extras = feeVisitLines(feeVisitTerm(s, term, studio.holidays)).concat((inv.extras || []).filter(x => x && x.label && +x.amount)), extraSum = extras.reduce((a, x) => a + (+x.amount), 0);""",
"""  const chT = chgTermLines(s, term, studio.holidays);   // Studio F18
  const extras = chT.lines.concat((inv.extras || []).filter(x => x && x.label && +x.amount)), extraSum = extras.reduce((a, x) => a + (+x.amount), 0);"""))
R.append(("""    return { kind: "term", term, inv, dates, credits: c1 + c2, auto: auto1 + auto2, lessons: n1 + n2, fee, fee2, split: true, lines, lessonSub, extras: extras_, sub, ...feeWithGst(s, sub),""",
"""    return { kind: "term", term, inv, dates, credits: c1 + c2, auto: auto1 + auto2, lessons: n1 + n2, fee, fee2, split: true, lines, lessonSub, extras: extras_, sub, ...feeWithGstFree(s, sub, chT.free),"""))
R.append(("""  return { kind: "term", term, inv, dates, credits, auto, lessons, fee, lessonSub, extras, sub, ...feeWithGst(s, sub),""",
"""  return { kind: "term", term, inv, dates, credits, auto, lessons, fee, lessonSub, extras, sub, ...feeWithGstFree(s, sub, chT.free),"""))

# 6. the fee card: a charge line like the visit line (no remove: changed on the student's page)
R.append(("""            {c.extras.map((x, i) => x.auto === "visit" ? (
              <div key={"v" + i} className="flex flex-wrap items-center gap-2 text-sm mt-1" style={{color:"#4a4d86"}} data-testid="fee-visit">
                <HOUSE size={11} color="#26296b"/><span>{x.label}</span><b>+{feeMoney(x.amount)}</b>
                <span className="text-xs" style={{color:"#9a9cc0"}}>{byMonth ? x.dates.map(d => fmtShort(d)).join(", ") + " · " : ""}from the Schedule; the fee is in Edit student</span>
              </div>""", """            {c.extras.map((x, i) => x.auto ? (
              <div key={"v" + i} className="flex flex-wrap items-center gap-2 text-sm mt-1" style={{color:"#4a4d86"}} data-testid={x.auto === "visit" ? "fee-visit" : "fee-charge"}>
                {x.auto === "visit" ? <HOUSE size={11} color="#26296b"/> : null}<span>{x.label}</span><b>{+x.amount < 0 ? "-" : "+"}{feeMoney(Math.abs(+x.amount))}</b>
                <span className="text-xs" style={{color:"#9a9cc0"}}>{byMonth && x.dates && x.dates.length ? x.dates.map(d => fmtShort(d)).join(", ") + " · " : ""}{x.auto === "visit" ? "from the Schedule; " : ""}an extra charge on the student's page</span>
              </div>"""))
R.append(("""const nv = c.extras.filter(y => y.auto === "visit").length;""", """const nv = c.extras.filter(y => y.auto).length;"""))

# 7. the student's page: GST, extra charges and the family, right under the top card
R.append(("""function StudentDetail({ student, logs, onLog, onEditLog, onDeleteLog, onMarkAttended, onBack, onEdit, onPause, onResume, onDelete, act, onStartLesson, lessonOn, onPatch }) {
  const [availEd, setAvailEd] = React.useState(false);   // Studio F12""",
"""function StudentDetail({ student, logs, onLog, onEditLog, onDeleteLog, onMarkAttended, onBack, onEdit, onPause, onResume, onDelete, act, onStartLesson, lessonOn, onPatch, students }) {
  const [availEd, setAvailEd] = React.useState(false);   // Studio F12
  const [chgEd, setChgEd] = React.useState(null);   // Studio F18: the charges being edited (null = closed)
  const [famPick, setFamPick] = React.useState(null);   // Studio F18: the search text while linking a family (null = closed)"""))
R.append(("""      {(() => { const soon = localDayStr(localDayPlus(7)); const mk = studentLogs.filter(l => noLesson(l) && l.makeupDate""",
"""      {onPatch ? <StudentFeesCard student={student} students={students || []} onPatch={onPatch} chgEd={chgEd} setChgEd={setChgEd} famPick={famPick} setFamPick={setFamPick}/> : null}
      {(() => { const soon = localDayStr(localDayPlus(7)); const mk = studentLogs.filter(l => noLesson(l) && l.makeupDate"""))
R.append(("""              student={liveStudent} logs={logs} onPatch={patchStudent}""", """              student={liveStudent} logs={logs} onPatch={patchStudent} students={students}"""))

# 8. the F18 helpers and components in a script block of their own, before the main one (the main block stays under
#    Babel's 500 KB note); they are read when called, so they may use the main block's names (feeMoney, HOUSE, ...)
R.append(("""<script type="text/babel">""", """<script type="text/babel">
"""+F18+"""</script>
<script type="text/babel">"""))

out = src
for i, (a, b) in enumerate(R, 1):
    n = out.count(a)
    if n != 1:
        sys.exit("patch_f18: replacement %d found %d times (expected 1): not patched" % (i, n))
    out = out.replace(a, b)
open(sys.argv[2], "w", encoding="utf-8").write(out)
print("patch_f18: %d replacements" % len(R))
