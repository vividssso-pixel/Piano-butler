#!/usr/bin/env python3
"""Studio F15: money, part 2, family invoices (her 12 Dec 21:37; Director's queue bundle 4, second half):
"a Family field groups students into one invoice, a line per child and a family total, one paid mark per family;
no sibling discount".
Replacements on teacher-dashboard.html as it is after F14 (apply_f14.sh; md5 0ac363ba...). No database change.
  students.extra.family   text   brothers and sisters carry the same family name (case and spaces ignored)
A family = two or more children (not paused, not test) with the same name. On the Fees tab (By month and By term) a
family gets ONE card and ONE invoice: each child's own lines (lessons, home visits, her own lines, each child's GST
setting), a family total, one invoice number, and Mark sent / Paid / Undo once for all. The marks are written to each
child's own invoice record (same number, each child's own total), so totals, the CSV, By month and the Today office
keep counting per child as before. No sibling discount (her 21:37). Each child's own card (lesson count by hand, extra
lines, contact) opens from the family card. Usage: python3 patch_f15.py <in.html> <out.html>"""
import sys
src = open(sys.argv[1], encoding='utf-8').read()
R = []
def rep(old, new, tag): R.append((old, new, tag))

# 1. the student's form: Family (after F14's visit fee)
rep("""                onChange={e=>set("visitFee", e.target.value === "" ? "" : +e.target.value)} data-testid="sm-visitfee"/>
            </label> : null}
""", """                onChange={e=>set("visitFee", e.target.value === "" ? "" : +e.target.value)} data-testid="sm-visitfee"/>
            </label> : null}
            {/* Studio F15: family invoices (her 12 Dec 21:37) */}
            <label className="text-xs text-slate-400 block mb-2">Family <span style={{color:"#9a9cc0"}}>(brothers and sisters: give each the same family name and their invoices become one)</span>
              <input className="input text-sm" style={{marginTop:4,display:"block",maxWidth:220}} value={f.family || ""} placeholder="e.g. Park" maxLength={40}
                onChange={e=>set("family", e.target.value)} data-testid="sm-family"/>
            </label>
""", 'form')

# 2. helpers, before F14's visit lines
rep("""// the invoice lines for a list of [{ date, fee }] home visits: one line per fee, fee 0 left out""",
"""/* Studio F15: family invoices. Children with the same Family name (case and spaces ignored), two or more, not paused, not test. */
const famKey = (s) => String((s && s.family) || "").trim().replace(/\\s+/g, " ").toLowerCase();
const feeAnd = (list) => list.length < 2 ? list.join("") : list.slice(0, -1).join(", ") + " and " + list[list.length - 1];
function feeFamilies(rows) {
  const by = {}, out = [];
  rows.forEach(r => { const k = !r.s.test && famKey(r.s); if (k) (by[k] = by[k] || []).push(r); });
  Object.keys(by).forEach(k => { if (by[k].length > 1) out.push({ fam: k, name: String(by[k][0].s.family).trim().replace(/\\s+/g, " "), kids: by[k] }); });
  return out;
}
// one child's lines, as words (the message)
const feeKidLines = (c) => (c.split ? c.lines.map(x => x.n + " lesson" + (x.n === 1 ? "" : "s") + " (" + x.day + ") x " + feeMoney(x.rate) + " = " + feeMoney(x.amount))
  : [c.lessons + " lesson" + (c.lessons === 1 ? "" : "s") + " x " + feeMoney(c.fee) + " = " + feeMoney(c.lessonSub)])
  .concat(c.extras.map(x => x.label + ": " + (+x.amount < 0 ? "-" : "") + feeMoney(Math.abs(+x.amount))));
// the family's invoice, summed from its children's own (each child's GST setting; no sibling discount)
function feeFamCalc(g) {
  const on = g.kids.filter(r => r.c.fee > 0 && r.c.lessons > 0), sum = (list, k) => feeCents(list.reduce((a, r) => a + (+r.c[k] || 0), 0));
  const add = on.filter(r => r.c.gstMode === "add"), incl = on.filter(r => r.c.gstMode === "incl");
  const sentL = on.filter(r => r.c.inv.sentAt || r.c.inv.paidAt), paidL = on.filter(r => r.c.inv.paidAt);
  const paid = on.length > 0 && paidL.length === on.length, sent = on.length > 0 && sentL.length === on.length;
  const pick = (k) => (g.kids.find(r => r.s[k]) || { s: {} }).s[k] || "";
  const f = { on, kind: g.kids[0].c.kind, term: g.kids[0].c.term, sub: sum(on, "sub"), gstAdd: sum(add, "gst"), gstIncl: sum(incl, "gst"), total: sum(on, "total"),
    first: on.map(r => r.c.first).sort()[0] || g.kids[0].c.first, sent, paid, part: !sent && sentL.length > 0, partPaid: !paid && paidL.length > 0,
    sentAt: sent ? sentL.map(r => r.c.inv.sentAt || r.c.inv.paidAt).sort()[0] : null, paidAt: paid ? paidL.map(r => r.c.inv.paidAt).sort().slice(-1)[0] : null,
    paidBy: paid ? (paidL.every(r => r.c.inv.paidBy === "cash") ? "cash" : "transfer") : null, no: (on.find(r => r.c.inv.no) || { c: { inv: {} } }).c.inv.no || "" };
  // the family as one payer (the first child with each detail) and as the invoice's "c"
  f.who = { name: feeAnd(on.map(r => r.s.name)), famFirst: feeAnd(on.map(r => firstNameOf(r.s.name))), payer: pick("payer"), mobile: pick("mobile"), email: pick("email"), payBy: pick("payBy") };
  f.c = { kind: f.kind, term: f.term, first: f.first, inv: { sentAt: f.sentAt, paidAt: f.paidAt, paidBy: f.paidBy }, sub: f.sub, total: f.total,
    gstMode: f.gstAdd ? "add" : f.gstIncl ? "incl" : "none", gst: f.gstAdd || f.gstIncl, gstIncl: f.gstAdd && f.gstIncl ? f.gstIncl : 0 };
  return f;
}
function feeFamMsg(kind, f, key, studio, no) {
  const w = f.who, hi = "Hi" + (w.payer ? " " + firstNameOf(w.payer) : "") + ",";
  if (kind === "reminder") return hi + " a friendly reminder that " + w.famFirst + "'s piano fees for " + feeTermLabel(key) + " (" + feeMoney(f.total) + ", invoice " + no + ") are due before the first lesson on " + fmtShort(f.first) + ".\\n" + feePayLine(w, studio, no) + "\\nThank you! " + studio.business;
  if (kind === "pause") return hi + " " + w.famFirst + "'s fees for " + feeTermLabel(key) + " (" + feeMoney(f.total) + ", invoice " + no + ") are still unpaid. As in the studio policy, lessons pause from the second week until they are paid; paused weeks are still charged because the place is kept.\\n" + feePayLine(w, studio, no) + "\\n" + studio.business;
  if (kind === "receipt") return hi + " thank you: " + w.famFirst + "'s fees for " + feeTermLabel(key) + " (" + feeMoney(f.total) + ", invoice " + no + ") are paid. " + studio.business;
  return hi + " here is the piano lesson invoice for " + w.famFirst + " for " + feeTermLabel(key) + (f.kind === "month" ? ".\\n" : " (" + fmtShort(f.term.start) + " to " + fmtShort(f.term.end) + ").\\n")
    + f.on.map(r => r.s.name + "\\n" + feeKidLines(r.c).join("\\n") + (r.c.gstMode === "add" ? "\\n+ GST " + feeMoney(r.c.gst) : "")).join("\\n\\n")
    + "\\n\\n" + (f.gstAdd ? "Subtotal " + feeMoney(f.sub) + " + GST " + feeMoney(f.gstAdd) + " = " + feeMoney(f.total) : "Total " + feeMoney(f.total)) + (f.gstIncl ? " (includes GST " + feeMoney(f.gstIncl) + ")" : "")
    + "\\nDue before the first lesson, " + fmtShort(f.first) + ".\\n" + feePayLine(w, studio, no)
    + "\\nInvoice " + no + " · " + studio.business + (studio.abn ? " · ABN " + studio.abn : "");
}
// the family's card on the Fees tab: one invoice, one number, one set of marks (written to each child's own invoice)
function FeeFamilyCard({ g, cur, byMonth, studio, students, onPatch, copy, copied, kidsOpen, onToggleKids, bankMissing }) {
  const f = feeFamCalc(g), w = f.who, today = todayStr(), no = f.no || feeNextNo(students, cur);
  const patchAll = (p) => f.on.forEach(r => onPatch(r.s, (base) => ({ invoices: { ...(base.invoices || {}), [cur]: { ...(((base.invoices || {})[cur]) || {}), ...(typeof p === "function" ? p(r) : p) } } })));
  const fixNo = () => { if (f.on.some(r => r.c.inv.no !== no)) patchAll({ no }); };
  const text = feeFamMsg("invoice", f, cur, studio, no), ready = f.on.length > 0;
  const paid = f.paid, sent = f.sent, overdue = sent && !paid && today >= f.first;
  return (
    <div className="card p-4 mb-3" data-testid="fee-family" data-family={g.fam} style={{borderLeft:"4px solid " + (paid ? "#2e8a6e" : overdue ? "#e4572e" : sent ? "#26296b" : "#dcdcea")}}>
      <div className="flex flex-wrap items-center gap-x-3 gap-y-1">
        <b style={{color:"#26296b"}}>{g.name} family</b>
        <span className="text-xs" style={{color:"#6d6f9c"}}>{g.kids.length} children · one invoice</span>
        <span className="text-xs px-2 py-0.5 rounded-full font-bold" data-testid="fam-status" style={paid ? {background:"#e8f4ee",color:"#2e8a6e"} : overdue ? {background:"#fdece5",color:"#b8421f"} : sent ? {background:"#eeeef6",color:"#26296b"} : {background:"#f6f6fb",color:"#6d6f9c"}}>
          {paid ? "Paid " + fmtShort(f.paidAt) + (f.paidBy === "cash" ? " · cash" : "") : overdue ? "Overdue · sent " + fmtShort(f.sentAt) : sent ? "Sent " + fmtShort(f.sentAt) : f.partPaid ? "Partly paid" : f.part ? "Partly sent" : "Not sent"}
        </span>
        {sent || paid ? <span className="text-xs" style={{color:"#9a9cc0"}}>{no}</span> : null}
        <span style={{marginLeft:"auto",fontWeight:800,color:"#26296b",textAlign:"right"}} data-testid="fam-total">{ready ? feeMoney(f.total) : "—"}</span>
        {ready && (f.gstAdd || f.gstIncl) ? <span className="text-xs" style={{flexBasis:"100%",textAlign:"right",color:"#6d6f9c"}} data-testid="fam-gst">{[f.gstAdd ? "+ GST " + feeMoney(f.gstAdd) : "", f.gstIncl ? "includes GST " + feeMoney(f.gstIncl) : ""].filter(Boolean).join(" · ")}</span> : null}
      </div>
      <div className="mt-2" style={{display:"grid",gap:4}}>
        {g.kids.map(r => {
          const on = f.on.includes(r);
          return (
            <div key={r.s.id} className="flex flex-wrap items-baseline gap-x-2 text-sm" style={{color:"#4a4d86",borderTop:"1px solid #ecebf3",paddingTop:4}} data-testid="fam-kid" data-student={r.s.id}>
              <b style={{color:"#26296b",minWidth:90}}>{r.s.name}</b>
              <span style={{flex:"1 1 200px"}}>{on ? feeKidLines(r.c).join(" · ") + (r.c.gstMode !== "none" ? " · " + feeGstNote(r.c) : "") : !r.c.fee ? <span style={{color:"#b8421f"}}>Set the fee per lesson (on {firstNameOf(r.s.name)}’s card below)</span> : "No lessons " + (byMonth ? "this month" : "this term")}</span>
              <b style={{color:"#26296b",marginLeft:"auto"}}>{on ? feeMoney(r.c.total) : ""}</b>
            </div>
          );
        })}
        {ready ? <div className="flex flex-wrap items-baseline gap-x-2 text-sm" style={{color:"#26296b",borderTop:"1.5px solid #26296b",paddingTop:4}}><b>Family total</b><span className="text-xs" style={{color:"#9a9cc0"}}>no sibling discount</span><b style={{marginLeft:"auto"}} data-testid="fam-sum">{feeMoney(f.total)}</b></div> : null}
      </div>
      {ready && (
        <div className="flex flex-wrap gap-2 mt-3">
          {w.mobile ? <a className="pb-act primary" href={feeSms(w, text)} onClick={fixNo} data-testid="fam-text">Text invoice</a> : null}
          {w.email ? <a className="pb-act" href={feeMail(w, "Piano lessons, " + feeTermLabel(cur) + ": invoice " + no, text)} onClick={fixNo} data-testid="fam-email">Email invoice</a> : null}
          <button className="pb-act" onClick={() => { fixNo(); feeOpenInvoice(w, f.c, cur, studio, no, f.on); }} data-testid="fam-print">Invoice (print / PDF)</button>
          <button className="pb-act quiet" onClick={() => { fixNo(); copy("f" + g.fam, text); }} data-testid="fam-copy">{copied === "f" + g.fam ? "Copied" : "Copy text"}</button>
          {!sent && !paid ? <button className="pb-act" onClick={() => patchAll(r => ({ no, sentAt: r.c.inv.sentAt || today, total: r.c.total }))} data-testid="fam-mark-sent">Mark sent</button> : null}
          {sent && !paid ? <button className="pb-act quiet" onClick={() => patchAll({ sentAt: null, total: null })} data-testid="fam-unsent">Undo sent</button> : null}
          {sent && !paid && w.mobile ? <a className="pb-act" href={feeSms(w, feeFamMsg(today > f.first ? "pause" : "reminder", f, cur, studio, no))} data-testid="fam-remind">{today > f.first ? "Text: lessons pause" : "Text reminder"}</a> : null}
          {!paid ? <>
            <button className="pb-act" onClick={() => patchAll(r => ({ no, sentAt: r.c.inv.sentAt || today, total: r.c.total, paidAt: today, paidBy: "transfer" }))} data-testid="fam-paid">Paid</button>
            <button className="pb-act" onClick={() => patchAll(r => ({ no, sentAt: r.c.inv.sentAt || today, total: r.c.total, paidAt: today, paidBy: "cash" }))} data-testid="fam-paid-cash">Paid (cash)</button>
          </> : <>
            {w.mobile ? <a className="pb-act quiet" href={feeSms(w, feeFamMsg("receipt", f, cur, studio, no))} data-testid="fam-receipt">Text receipt</a> : null}
            <button className="pb-act quiet" onClick={() => patchAll({ paidAt: null, paidBy: null })} data-testid="fam-unpaid">Undo paid</button>
            <button className="pb-act quiet" onClick={() => patchAll({ paidAt: null, paidBy: null, sentAt: null, total: null })} data-testid="fam-unpaid-unsent">Undo paid and sent</button>
          </>}
        </div>
      )}
      {ready && bankMissing && w.payBy !== "cash" ? <p className="text-xs mt-2" style={{color:"#b8421f"}}>Add your bank details in Studio details before sending.</p> : null}
      {ready && !w.mobile && !w.email ? <p className="text-xs mt-2" style={{color:"#6d6f9c"}}>Add a mobile or email under Contact on a child’s card to send with one tap.</p> : null}
      <button className="text-xs underline mt-2" style={{color:"#6d6f9c"}} onClick={onToggleKids} data-testid="fam-kids-toggle">{kidsOpen ? "Hide each child’s card" : "Each child’s card: lesson count, extra lines, contact"}</button>
    </div>
  );
}
// the invoice lines for a list of [{ date, fee }] home visits: one line per fee, fee 0 left out""", 'helpers')

# 3. the pay line: a family paying cash names all the children
rep(""""Cash: the full amount in an envelope with " + firstNameOf(s.name) + "'s name, at the first lesson.\"""",
    """"Cash: the full amount in an envelope with " + (s.famFirst ? s.famFirst + "'s names" : firstNameOf(s.name) + "'s name") + ", at the first lesson.\"""", 'payline')

# 4. the printed invoice: a family's rows (each child's lines, the child's name under its own lines), one total
rep("""function feeOpenInvoice(s, c, key, studio, no) {""", """function feeOpenInvoice(s, c, key, studio, no, fam) {""", 'inv-sig')
rep("""    + (c.gstMode === "incl" ? '<tr><td colspan="3"><small>Includes GST</small></td><td class="r"><small>' + feeMoney(c.gst) + '</small></td></tr>' : '');""",
    """    + (c.gstMode === "incl" || c.gstIncl ? '<tr><td colspan="3"><small>Includes GST</small></td><td class="r"><small>' + feeMoney(c.gstMode === "incl" ? c.gst : c.gstIncl) + '</small></td></tr>' : '');""", 'inv-incl')
# the rows statement becomes a function of one child (moved, not retyped: checked below)
a = src.index("  const rows = c.split ? c.lines.map(x => '<tr><td>Piano lessons, '")
b = src.index("    + gstRows;\n", a) + len("    + gstRows;\n")
old = src[a:b]
assert old.count("      + gstRows\n    : '<tr>") == 1 and old.count("e(x.label) + '</td>") == 2, 'rows block shape'
new = old.replace("  const rows = c.split ?", "  const kidRows = (s, c, nm) => (c.split ?", 1)
new = new.replace("      + gstRows\n    : '<tr>", "    : '<tr>", 1)
new = new.replace("e(x.label) + '</td>", "e(x.label) + (nm ? '<br><small>' + e(s.name) + '</small>' : '') + '</td>")
new = new[:new.rindex("    + gstRows;\n")] + "    );\n  // Studio F15: a family's invoice is each child's rows, then the family's GST and total\n  const rows = (fam ? fam.map(r => kidRows(r.s, r.c, true)).join('') : kidRows(s, c)) + gstRows;\n"
rep(old, new, 'inv-rows')

# 5. the Fees tab: families found, their own card first; a child's card has no send / paid buttons inside a family
rep("""  const real = rows.filter(r => !r.s.test && r.c.fee > 0);""", """  const real = rows.filter(r => !r.s.test && r.c.fee > 0);
  const fams = feeFamilies(rows), famOf = {}; fams.forEach(g => g.kids.forEach(r => { famOf[r.s.id] = g; }));   // Studio F15""", 'fams')
rep("""  const [copied, setCopied] = useState(null);
  useEffect(() => {
    const merge = (m) => ({ ...STUDIO_DEFAULT, ...(m || {}), terms: { ...STUDIO_DEFAULT.terms, ...((m && m.terms) || {}) } });""", """  const [copied, setCopied] = useState(null);
  const [kidsOpen, setKidsOpen] = useState({});   // Studio F15: a family's children's own cards shown
  useEffect(() => {
    const merge = (m) => ({ ...STUDIO_DEFAULT, ...(m || {}), terms: { ...STUDIO_DEFAULT.terms, ...((m && m.terms) || {}) } });""", 'state')
# the card arrow moves out of the JSX into oneCard (moved, not retyped)
a = src.index("      {rows.map(({ s, c }) => {\n")
b = src.index("      })}\n", a)
body = src[a + len("      {rows.map(({ s, c }) => {\n"):b]
assert body.rstrip().endswith(");") and body.count("{ready && (") == 1
body2 = body.replace("{ready && (", "{ready && !inFam && (", 1)
body2 = body2.replace("""            {!c.fee ? <p className="text-xs mt-2" style={{color:"#b8421f"}} data-testid="fee-need">""",
  """            {inFam ? <p className="text-xs mt-2" style={{color:"#6d6f9c"}} data-testid="fee-in-family">In the {famOf[s.id] ? famOf[s.id].name : String(s.family || "").trim()} family’s invoice: send it and mark it paid on the family card.</p> : null}
            {!c.fee ? <p className="text-xs mt-2" style={{color:"#b8421f"}} data-testid="fee-need">""", 1)
assert body2.count("fee-in-family") == 1
body2 = body2.replace("{ready && bankMissing && s.payBy", "{ready && !inFam && bankMissing && s.payBy", 1).replace("{ready && !s.mobile && !s.email ?", "{ready && !inFam && !s.mobile && !s.email ?", 1)
assert body2.count("!inFam") == 3
rep(src[a:b + len("      })}\n")], """      {fams.map(g => <React.Fragment key={"fam-" + g.fam}>
        <FeeFamilyCard g={g} cur={cur} byMonth={byMonth} studio={studio} students={students} onPatch={onPatch} copy={copy} copied={copied} bankMissing={bankMissing}
          kidsOpen={!!kidsOpen[g.fam]} onToggleKids={() => setKidsOpen(x => ({ ...x, [g.fam]: !x[g.fam] }))}/>
        {kidsOpen[g.fam] ? <div style={{marginLeft:14}} data-testid="fam-kids">{g.kids.map(r => oneCard(r, true))}</div> : null}
      </React.Fragment>)}
      {rows.filter(r => !famOf[r.s.id]).map(r => oneCard(r, false))}
""", 'loop')
rep("""  return (
    <div data-testid="fees">""", """  // one student's invoice card (inFam: inside a family, so its own send and paid buttons are on the family card)
  const oneCard = ({ s, c }, inFam) => {
""" + body2 + """  };
  return (
    <div data-testid="fees">""", 'onecard')

# 6. CSV: the family name at the end of each row
rep(""""Total", "Sent", "Paid", "Paid by"];""", """"Total", "Sent", "Paid", "Paid by", "Family"];""", 'csv-head')
rep("""c.inv.paidAt ? (c.inv.paidBy === "cash" ? "cash" : "bank transfer") : ""].map(q).join(","));""",
    """c.inv.paidAt ? (c.inv.paidBy === "cash" ? "cash" : "bank transfer") : "", famOf[s.id] ? famOf[s.id].name : ""].map(q).join(","));""", 'csv-row')

for old, new, tag in R:
    n = src.count(old)
    if n != 1: sys.exit('patch %s: found %d times' % (tag, n))
    src = src.replace(old, new)
open(sys.argv[2], 'w', encoding='utf-8').write(src)
print('ok', len(R), 'replacements')
