#!/usr/bin/env python3
"""Studio F16: extra items and chosen dates on the MONTH invoice (her 13 Dec 2026 23:55, Director's note 23:57).

Replacements on teacher-dashboard.html as it is after F15 (apply_f15.sh; md5 fa2cbc4e...). No database change:
everything is kept in students.extra.invoices["YYYY-MM"]:
  extras: [{ label, unit, qty, amount, gst }]   her own items (old lines { label, amount } still read as before)
  off:    ["YYYY-MM-DD", ...]                    dates left off this month's invoice ("not charged"); the Schedule is not changed
The term view keeps its own extra lines as before.
usage: python3 patch_f16.py <in> <out>
"""
import sys

src = open(sys.argv[1], encoding='utf-8').read()
R = []
def rep(old, new, tag, count=1): R.append((old, new, tag, count))

# 1. helpers, before feeMonthRow ------------------------------------------------------------------------------------
rep("""function feeMonthRow(s, ym, studio, overrides) {
  // Studio F11: a one-off lesson counts at the 1st rate; a make-up does not count (it replaces a lesson)
  const d1 = feeMonthSlot(s, 1, ym, studio, overrides).concat(sxAdds(s).filter(a => a.kind !== "makeup" && a.date.slice(0, 7) === ym).map(a => a.date)).sort(), d2 = feeMonthSlot(s, 2, ym, studio, overrides);
  const r1 = +s.fee || 0, r2 = s.fee2 === "" || s.fee2 == null ? r1 : +s.fee2 || 0;
  return { d1, d2, lessons: d1.length + d2.length, r1, r2, amount: d1.length * r1 + d2.length * r2 };
}""", """/* Studio F16 (her 13 Dec 23:55): on a MONTH invoice she can leave dates off ("not charged": a billing choice only, the
   Schedule is not changed) and add her own items (a label, an amount each, a quantity, a GST tick). Kept per student per
   month in invoices["YYYY-MM"].off and .extras. Lines saved before F16 ({ label, amount }, no gst) count as before. */
const feeOff = (s, ym) => { const o = (((s && s.invoices) || {})[ym] || {}).off; return Array.isArray(o) ? o.filter(x => typeof x === "string" && x.slice(0, 7) === ym) : []; };
const FEE_PICKS = ["Travel fee", "Books", "Exam fee", "Other"];
// her own lines on a month invoice, as invoice lines (own = the index in invoices[ym].extras, for remove)
function feeOwnLines(inv, mode) {
  return (inv.extras || []).map((x, j) => ({ x, j })).filter(({ x }) => x && x.label && +x.amount).map(({ x, j }) => {
    const q = Math.max(1, Math.round(+x.qty || 1)), free = x.gst === false;
    return { label: x.label + (q > 1 ? ": " + q + " x " + (+x.unit < 0 ? "-" : "") + feeMoney(Math.abs(+x.unit)) : "") + (free && mode !== "none" ? " (no GST)" : ""),
      amount: +x.amount, own: j, base: x.label, qty: q, unit: q > 1 ? +x.unit : +x.amount, gst: free ? false : x.gst === true ? true : undefined };
  });
}
// GST when some of her own lines carry no GST: only the rest is taxed, the student's way (no free lines: exactly feeWithGst)
const feeWithGstFree = (s, sub, free) => {
  if (!free) return feeWithGst(s, sub);
  const m = feeGstMode(s), base = Math.max(0, Math.min(sub, sub - free));
  const gst = m === "add" ? feeCents(base * 0.1) : m === "incl" ? feeCents(base / 11) : 0;
  return { gstMode: m, gst, total: m === "add" ? feeCents(sub + gst) : sub, exGst: m === "incl" ? feeCents(sub - gst) : sub };
};
const feeOffLine = (c) => c.off && c.off.length ? "\\nNot charged: " + c.off.map(d => fmtShort(d)).join(", ") : "";
function feeMonthRow(s, ym, studio, overrides) {
  // Studio F11: a one-off lesson counts at the 1st rate; a make-up does not count (it replaces a lesson)
  const a1 = feeMonthSlot(s, 1, ym, studio, overrides).concat(sxAdds(s).filter(a => a.kind !== "makeup" && a.date.slice(0, 7) === ym).map(a => a.date)).sort(), a2 = feeMonthSlot(s, 2, ym, studio, overrides);
  // Studio F16: the dates she left off this month's invoice
  const off = feeOff(s, ym).filter(d => a1.includes(d) || a2.includes(d)).sort(), d1 = a1.filter(d => !off.includes(d)), d2 = a2.filter(d => !off.includes(d));
  const r1 = +s.fee || 0, r2 = s.fee2 === "" || s.fee2 == null ? r1 : +s.fee2 || 0;
  return { d1, d2, a1, a2, off, lessons: d1.length + d2.length, r1, r2, amount: d1.length * r1 + d2.length * r2 };
}""", 'feeMonthRow + helpers')

# 2. a date left off has no visit fee either
rep("""  sxAdds(s).filter(a => a.kind !== "makeup" && a.date.slice(0, 7) === ym).forEach(a => { if (fvAddOn(s, a)) out.push({ date: a.date, fee: +s.visitFee || 0 }); });
  return out;
}""", """  sxAdds(s).filter(a => a.kind !== "makeup" && a.date.slice(0, 7) === ym).forEach(a => { if (fvAddOn(s, a)) out.push({ date: a.date, fee: +s.visitFee || 0 }); });
  const off = feeOff(s, ym);   // Studio F16: a date left off the invoice has no visit fee either
  return off.length ? out.filter(v => !off.includes(v.date)) : out;
}""", 'feeVisitMonth')

# 3. feeCalcMonth: own lines, GST-free lines, the dates left off
rep("""  const r = feeMonthRow(s, ym, studio, overrides), dates = r.d1.concat(r.d2).sort();
  const extras = feeVisitLines(feeVisitMonth(s, ym, studio, overrides)).concat((inv.extras || []).filter(x => x && x.label && +x.amount)), extraSum = extras.reduce((a, x) => a + (+x.amount), 0);
  const fee = r.r1, fee2 = r.r2, twice = s.lessonsPerWeek == 2 && !!s.lessonDay2;
  const base = { kind: "month", term: { start, end }, inv, dates, credits: 0, extras, fee, first: dates[0] || start,
    lateStart: !!(s.startDate && s.startDate > start && s.startDate <= end) };""",
"""  const r = feeMonthRow(s, ym, studio, overrides), dates = r.d1.concat(r.d2).sort();
  const own = feeOwnLines(inv, feeGstMode(s)), free = own.filter(x => x.gst === false).reduce((a, x) => a + x.amount, 0);   // Studio F16
  const extras = feeVisitLines(feeVisitMonth(s, ym, studio, overrides)).concat(own), extraSum = extras.reduce((a, x) => a + (+x.amount), 0);
  const fee = r.r1, fee2 = r.r2, twice = s.lessonsPerWeek == 2 && !!s.lessonDay2;
  const base = { kind: "month", term: { start, end }, inv, dates, credits: 0, extras, fee, first: dates[0] || start,
    lateStart: !!(s.startDate && s.startDate > start && s.startDate <= end), a1: r.a1, a2: r.a2, offAll: r.off };""", 'feeCalcMonth head')
rep("""    const lines = [{ slot: 1, day: s.lessonDay || "", n: n1, auto: auto1, credits: 0, rate: fee, amount: n1 * fee, set: inv.lessonsSet1 != null, dates: r.d1 },
                   { slot: 2, day: s.lessonDay2 || "", n: n2, auto: auto2, credits: 0, rate: fee2, amount: n2 * fee2, set: inv.lessonsSet2 != null, dates: r.d2 }];
    const lessonSub = n1 * fee + n2 * fee2, sub = Math.max(0, lessonSub + extraSum);
    return { ...base, auto: auto1 + auto2, lessons: n1 + n2, fee2, split: true, lines, lessonSub, sub, ...feeWithGst(s, sub) };
  }
  const auto = r.lessons, lessons = inv.lessonsSet != null ? +inv.lessonsSet : auto;
  const lessonSub = fee * lessons, sub = Math.max(0, lessonSub + extraSum);
  return { ...base, auto, lessons, lessonSub, sub, ...feeWithGst(s, sub) };""",
"""    const o1 = inv.lessonsSet1 != null ? [] : r.off.filter(d => r.a1.includes(d)), o2 = inv.lessonsSet2 != null ? [] : r.off.filter(d => r.a2.includes(d));
    const lines = [{ slot: 1, day: s.lessonDay || "", n: n1, auto: auto1, credits: 0, rate: fee, amount: n1 * fee, set: inv.lessonsSet1 != null, dates: r.d1, off: o1 },
                   { slot: 2, day: s.lessonDay2 || "", n: n2, auto: auto2, credits: 0, rate: fee2, amount: n2 * fee2, set: inv.lessonsSet2 != null, dates: r.d2, off: o2 }];
    const lessonSub = n1 * fee + n2 * fee2, sub = Math.max(0, lessonSub + extraSum);
    return { ...base, auto: auto1 + auto2, lessons: n1 + n2, fee2, split: true, lines, lessonSub, sub, off: o1.concat(o2).sort(), ...feeWithGstFree(s, sub, free) };
  }
  const auto = r.lessons, lessons = inv.lessonsSet != null ? +inv.lessonsSet : auto;
  const lessonSub = fee * lessons, sub = Math.max(0, lessonSub + extraSum);
  // a count set by hand wins: then the dates left off are not named on the invoice
  return { ...base, auto, lessons, lessonSub, sub, off: inv.lessonsSet != null ? [] : r.off, ...feeWithGstFree(s, sub, free) };""", 'feeCalcMonth returns')

# 4. the message: the dates left off, one line
rep("""  const sum = (c.split ? c.lines.map(x => x.n + " lesson" + (x.n === 1 ? "" : "s") + " (" + x.day + ") x " + feeMoney(x.rate) + " = " + feeMoney(x.amount)).join("\\n")
      + (c.extras.length""", """  const sum = (c.split ? c.lines.map(x => x.n + " lesson" + (x.n === 1 ? "" : "s") + " (" + x.day + ") x " + feeMoney(x.rate) + " = " + feeMoney(x.amount)).join("\\n") + feeOffLine(c)
      + (c.extras.length""", 'feeMsg split')
rep("""    : c.lessons + " lesson" + (c.lessons === 1 ? "" : "s") + " x " + feeMoney(c.fee) + " = " + feeMoney(c.lessonSub))
    + c.extras.map(x => "\\n" + x.label""", """    : c.lessons + " lesson" + (c.lessons === 1 ? "" : "s") + " x " + feeMoney(c.fee) + " = " + feeMoney(c.lessonSub) + feeOffLine(c))
    + c.extras.map(x => "\\n" + x.label""", 'feeMsg single')
# the family's lines (message and card)
rep("""  : [c.lessons + " lesson" + (c.lessons === 1 ? "" : "s") + " x " + feeMoney(c.fee) + " = " + feeMoney(c.lessonSub)])
  .concat(c.extras.map(""", """  : [c.lessons + " lesson" + (c.lessons === 1 ? "" : "s") + " x " + feeMoney(c.fee) + " = " + feeMoney(c.lessonSub)])
  .concat(c.off && c.off.length ? ["Not charged: " + c.off.map(d => fmtShort(d)).join(", ")] : [])
  .concat(c.extras.map(""", 'feeKidLines')

# 5. the printed invoice: dates left off under the lesson line
rep("""(x.dates && x.dates.length ? ' · ' + x.dates.map(d => e(fmtShort(d))).join(', ') : '') + '</small>""",
    """(x.dates && x.dates.length ? ' · ' + x.dates.map(d => e(fmtShort(d))).join(', ') : '') + (x.off && x.off.length ? ' · not charged: ' + x.off.map(d => e(fmtShort(d))).join(', ') : '') + '</small>""", 'invoice split')
rep("""(c.kind === "month" && c.dates.length ? ' · ' + c.dates.map(d => e(fmtShort(d))).join(', ') : '') + '</small>""",
    """(c.kind === "month" && c.dates.length ? ' · ' + c.dates.map(d => e(fmtShort(d))).join(', ') : '') + (c.off && c.off.length ? ' · not charged: ' + c.off.map(d => e(fmtShort(d))).join(', ') : '') + '</small>""", 'invoice single')

# 6. By month table: "1 not charged"
rep("""{x.s.notConfirmed ? " · Not confirmed" : ""}{x.c.extras.some(e => e.auto === "visit")""",
    """{x.s.notConfirmed ? " · Not confirmed" : ""}{x.c.off && x.c.off.length ? <span data-testid="month-off"> · {x.c.off.length} not charged</span> : null}{x.c.extras.some(e => e.own != null) ? <span data-testid="month-items"> · items {feeMoney(x.c.extras.filter(e => e.own != null).reduce((a, e) => a + e.amount, 0))}</span> : null}{x.c.extras.some(e => e.auto === "visit")""", 'By month row')

# 7. CSV: a "Not charged" column at the end
rep("""const head = ["Invoice", "Student", "Parent", byMonth ? "Month" : "Term", "Lessons", "Fee per lesson", "Extras", "Subtotal", "GST", "GST type", "Total", "Sent", "Paid", "Paid by", "Family"];""",
    """const head = ["Invoice", "Student", "Parent", byMonth ? "Month" : "Term", "Lessons", "Fee per lesson", "Extras", "Subtotal", "GST", "GST type", "Total", "Sent", "Paid", "Paid by", "Family"].concat(byMonth ? ["Not charged"] : []);""", 'csv head')
rep("""famOf[s.id] ? famOf[s.id].name : ""].map(q).join(","));""",
    """famOf[s.id] ? famOf[s.id].name : ""].concat(byMonth ? [(c.off || []).join(" ")] : []).map(q).join(","));""", 'csv row')

# 8. FeesView: add an item (one student's month invoice), leave a date off / put it back
rep("""  // one student's invoice card (inFam: inside a family, so its own send and paid buttons are on the family card)""",
    """  // Studio F16: her own item on a student's month invoice; a date left off or put back
  const addItem = (s, line) => onPatch(s, (base) => { const iv = ((base.invoices || {})[cur]) || {}; return { invoices: { ...(base.invoices || {}), [cur]: { ...iv, extras: (iv.extras || []).concat([line]) } } }; });
  const removeItem = (s, j) => onPatch(s, (base) => { const iv = ((base.invoices || {})[cur]) || {}; return { invoices: { ...(base.invoices || {}), [cur]: { ...iv, extras: (iv.extras || []).filter((_, k) => k !== j) } } }; });
  const toggleOff = (s, d) => onPatch(s, (base) => { const iv = ((base.invoices || {})[cur]) || {}, o = Array.isArray(iv.off) ? iv.off : [];
    return { invoices: { ...(base.invoices || {}), [cur]: { ...iv, off: o.includes(d) ? o.filter(x => x !== d) : o.concat([d]).sort() } } }; });
  // one student's invoice card (inFam: inside a family, so its own send and paid buttons are on the family card)""", 'FeesView handlers')

# 9. the card: dates as chips (month), own items with remove by their index, "+ Add an item" (month)
rep("""the 2nd rate is set in the student's form{byMonth ? " · " + c.lines.map(x => x.day.slice(0, 3) + " " + (x.dates || []).map(d => fmtShort(d)).join(", ")).join("; ") : ""}""",
    """the 2nd rate is set in the student's form""", 'split note dates out')
rep("""{byMonth && c.dates.length ? " · " + c.dates.map(d => fmtShort(d)).join(", ") : ""}{inv.lessonsSet != null ? " · set by hand (the count was " + c.auto + ")" : ""}""",
    """{inv.lessonsSet != null ? " · set by hand (the count was " + c.auto + ")" : ""}""", 'single note dates out')
rep("""            {c.extras.map((x, i) => x.auto === "visit" ? (""",
    """            {byMonth ? <FeeDateChips s={s} c={c} onToggle={d => toggleOff(s, d)}/> : null}
            {c.extras.map((x, i) => x.auto === "visit" ? (""", 'chips')
rep("""                <button className="text-xs underline" style={{color:"#9a9cc0"}} onClick={() => { const nv = c.extras.filter(y => y.auto === "visit").length; patchInv(s, { extras: (inv.extras || []).filter(y => y && y.label && +y.amount).filter((_, j) => j !== i - nv) }); }} aria-label={"Remove " + x.label}>remove</button>
              </div>
            ))}""", """                <button className="text-xs underline" style={{color:"#9a9cc0"}} onClick={() => { if (x.own != null) { removeItem(s, x.own); return; } const nv = c.extras.filter(y => y.auto === "visit").length; patchInv(s, { extras: (inv.extras || []).filter(y => y && y.label && +y.amount).filter((_, j) => j !== i - nv) }); }} aria-label={"Remove " + x.label}>remove</button>
              </div>
            ))}
            {byMonth ? <FeeAddItem kids={[{ s, c }]} month={feeTermLabel(cur)} onAdd={addItem}/> : null}""", 'own lines + add item')
# the old extra-line form in Contact stays for By term only
rep("""                <form className="flex flex-wrap items-center gap-2" style={{gridColumn:"1 / -1"}} data-testid="fee-extra-form\"""",
    """                {!byMonth ? <form className="flex flex-wrap items-center gap-2" style={{gridColumn:"1 / -1"}} data-testid="fee-extra-form\"""", 'old form term only (open)')
rep("""                  <span className="text-xs" style={{color:"#9a9cc0"}}>{c.gstMode === "add" ? "before GST; " : ""}a minus is a discount</span>
                </form>""", """                  <span className="text-xs" style={{color:"#9a9cc0"}}>{c.gstMode === "add" ? "before GST; " : ""}a minus is a discount</span>
                </form> : null}""", 'old form term only (close)')

# 10. the family card: "+ Add an item" for one of the children (month)
rep("""        <FeeFamilyCard g={g} cur={cur} byMonth={byMonth} studio={studio} students={students} onPatch={onPatch} copy={copy} copied={copied} bankMissing={bankMissing}""",
    """        <FeeFamilyCard g={g} cur={cur} byMonth={byMonth} studio={studio} students={students} onPatch={onPatch} copy={copy} copied={copied} bankMissing={bankMissing} addItem={addItem}""", 'family props')
rep("""function FeeFamilyCard({ g, cur, byMonth, studio, students, onPatch, copy, copied, kidsOpen, onToggleKids, bankMissing }) {""",
    """function FeeFamilyCard({ g, cur, byMonth, studio, students, onPatch, copy, copied, kidsOpen, onToggleKids, bankMissing, addItem }) {""", 'family signature')
rep("""        {ready ? <div className="flex flex-wrap items-baseline gap-x-2 text-sm" style={{color:"#26296b",borderTop:"1.5px solid #26296b",paddingTop:4}}><b>Family total</b><span className="text-xs" style={{color:"#9a9cc0"}}>no sibling discount</span><b style={{marginLeft:"auto"}} data-testid="fam-sum">{feeMoney(f.total)}</b></div> : null}
      </div>""", """        {ready ? <div className="flex flex-wrap items-baseline gap-x-2 text-sm" style={{color:"#26296b",borderTop:"1.5px solid #26296b",paddingTop:4}}><b>Family total</b><span className="text-xs" style={{color:"#9a9cc0"}}>no sibling discount</span><b style={{marginLeft:"auto"}} data-testid="fam-sum">{feeMoney(f.total)}</b></div> : null}
      </div>
      {byMonth && addItem ? <FeeAddItem kids={g.kids} month={feeTermLabel(cur)} onAdd={addItem} fam/> : null}""", 'family add item')

# 11. the two components, before FeeFamilyCard
rep("""// the family's card on the Fees tab: one invoice, one number, one set of marks (written to each child's own invoice)""",
    """// Studio F16: the month's lesson dates as chips; a tap leaves a date off this invoice ("not charged") or puts it back
function FeeDateChips({ s, c, onToggle }) {
  const off = c.offAll || [], hand = c.split ? c.lines.some(x => x.set) : c.inv.lessonsSet != null;
  const rows = [[s.lessonDay || "Lessons", c.a1 || []]].concat(c.split || (c.a2 || []).length ? [[s.lessonDay2 || "2nd lesson", c.a2 || []]] : []).filter(r => r[1].length);
  if (!rows.length) return null;
  return (
    <div className="mt-2" data-testid="fee-dates">
      {rows.map(([day, list], k) => (
        <div key={k} className="flex flex-wrap items-center gap-1.5 text-sm" style={{color:"#4a4d86",marginTop:k ? 4 : 0}}>
          {rows.length > 1 ? <span className="text-xs" style={{color:"#6d6f9c",marginRight:2}}>{day} ·</span> : null}
          {list.map((d, i) => { const o = off.includes(d); return (
            <button key={d + i} type="button" onClick={() => onToggle(d)} aria-pressed={o} data-testid="fee-date" data-date={d} data-off={o ? "1" : "0"}
              aria-label={fmtShort(d) + (o ? ": not charged. Tap to charge it again" : ": charged. Tap to leave it off this invoice")}
              style={{fontSize:12,fontWeight:700,padding:"2px 9px",borderRadius:99,cursor:"pointer",lineHeight:1.5,whiteSpace:"nowrap",
                border:"1.5px " + (o ? "dashed #b9bad4" : "solid #26296b"), background:o ? "#f6f6fb" : "#fff", color:o ? "#9a9cc0" : "#26296b"}}>
              <span style={{textDecoration:o ? "line-through" : "none"}}>{fmtShort(d)}</span>{o ? <span style={{fontWeight:600,fontSize:10.5,marginLeft:4}}>not charged</span> : null}
            </button>); })}
        </div>
      ))}
      <p className="text-xs mt-1" style={{color:"#9a9cc0"}} data-testid="fee-dates-hint">{hand ? "The lesson count is set by hand, so the dates do not change it." : "Tap a date to leave it off this invoice; tap again to charge it. The Schedule does not change."}</p>
    </div>
  );
}
// Studio F16: "+ Add an item" on a month invoice (a student's card, or a family's card with a choice of child)
function FeeAddItem({ kids, month, onAdd, fam }) {
  const [open, setOpen] = useState(false), [label, setLabel] = useState(""), [amt, setAmt] = useState(""), [qty, setQty] = useState("1"), [gst, setGst] = useState(false), [kid, setKid] = useState(0);
  const ref = React.useRef(null);
  const r = kids[kid] || kids[0];
  if (!r) return null;
  const hasGst = feeGstMode(r.s) !== "none";
  if (!open) return <div><button type="button" className="pb-act quiet" style={{marginTop:8}} onClick={() => setOpen(true)} data-testid="fee-add-item">+ Add an item</button></div>;
  const unit = +amt, q = Math.max(1, Math.round(+qty || 1)), ok = !!label.trim() && !!unit && isFinite(unit);
  const submit = (e) => { e.preventDefault(); if (!ok) return;
    onAdd(r.s, { label: label.trim().slice(0, 60), unit: feeCents(unit), qty: q, amount: feeCents(unit * q), gst: hasGst ? !!gst : false });
    setLabel(""); setAmt(""); setQty("1"); setGst(false); setOpen(false); };
  const pill = (on) => ({ fontSize: 12, fontWeight: 700, padding: "2px 10px", borderRadius: 99, cursor: "pointer", border: "1px solid " + (on ? "#26296b" : "#dcdcea"), background: on ? "#ecebf5" : "#fff", color: "#26296b" });
  return (
    <form onSubmit={submit} className="mt-2 p-3" style={{border:"1px solid #e2e1ec",borderRadius:10,background:"#fcfcfe"}} data-testid="fee-item-form">
      {fam ? <label className="flex flex-wrap items-center gap-2 text-sm mb-2" style={{color:"#4a4d86"}}>For
        <select className="input" style={{width:"auto",padding:"5px 8px",fontSize:13}} value={kid} onChange={e => { setKid(+e.target.value); setGst(false); }} data-testid="fee-item-kid">
          {kids.map((k, i) => <option key={k.s.id} value={i}>{k.s.name}</option>)}
        </select></label> : null}
      <div className="flex flex-wrap gap-1.5 mb-2">
        {FEE_PICKS.map(p => <button key={p} type="button" style={pill(p === "Other" ? false : label === p)} data-testid="fee-item-pick"
          onClick={() => { if (p === "Other") { setLabel(""); setTimeout(() => ref.current && ref.current.focus(), 0); } else setLabel(p); }}>{p}</button>)}
      </div>
      <div className="flex flex-wrap items-center gap-2 text-sm" style={{color:"#4a4d86"}}>
        <input ref={ref} className="input" style={{padding:"6px 10px",fontSize:13,flex:"1 1 150px",minWidth:0}} value={label} onChange={e => setLabel(e.target.value)} placeholder="Item, e.g. Books" aria-label="Item" data-testid="fee-item-label"/>
        <span>$</span>
        <input type="number" step="0.01" className="input" style={{padding:"6px 10px",fontSize:13,width:92}} value={amt} onChange={e => setAmt(e.target.value)} placeholder="each" aria-label="Amount each (a minus for a discount)" data-testid="fee-item-amount"/>
        <span>×</span>
        <input type="number" min="1" step="1" className="input" style={{padding:"6px 8px",fontSize:13,width:56}} value={qty} onChange={e => setQty(e.target.value)} aria-label="Quantity" data-testid="fee-item-qty"/>
        {hasGst ? <label className="flex items-center gap-1 text-xs" style={{color:"#26296b"}}><input type="checkbox" checked={gst} onChange={e => setGst(e.target.checked)} style={{accentColor:"#26296b"}} data-testid="fee-item-gst"/> GST</label> : null}
      </div>
      <div className="flex flex-wrap items-center gap-2 mt-2">
        <button className="pb-act" type="submit" disabled={!ok} data-testid="fee-item-save">Add{ok ? " " + (unit < 0 ? "-" : "+") + feeMoney(Math.abs(feeCents(unit * q))) : ""}</button>
        <button className="pb-act quiet" type="button" onClick={() => setOpen(false)} data-testid="fee-item-cancel">Cancel</button>
        <span className="text-xs" style={{color:"#9a9cc0"}}>On {month}’s invoice only. A minus is a discount.{hasGst ? " Tick GST if the item carries GST; lessons follow the student’s GST." : ""}</span>
      </div>
    </form>
  );
}
// the family's card on the Fees tab: one invoice, one number, one set of marks (written to each child's own invoice)""", 'components')

for old, new, tag, count in R:
    n = src.count(old)
    if n != count:
        sys.exit('patch_f16: "%s" found %d times (expected %d): not patched' % (tag, n, count))
    src = src.replace(old, new)
open(sys.argv[2], 'w', encoding='utf-8').write(src)
print('ok %d replacements' % len(R))
