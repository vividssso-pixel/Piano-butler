#!/usr/bin/env python3
"""Studio F17: the month's invoices as one compact table, by lesson day (her 13 Dec 2026 23:58, Director's note 14 Dec 00:42).

Her words: "이게 쭉 나열되어있는데 한꺼번에 보기 좋게 하는 방법은? 월화수목금토 이렇게 일별로 보여도 좋고".
Replacements on teacher-dashboard.html as it is after F16 (apply_f16.sh; md5 fa432692...). No database change: nothing new
is stored but the view she picks (By day, A-Z or Cards), on this device only (localStorage pb_fees_view_v1, in try/catch).
By month only; By term keeps its cards. Every number in the table is the card's own (feeCalcMonth, feeFamCalc).
usage: python3 patch_f17.py <in> <out>
"""
import sys

src = open(sys.argv[1], encoding='utf-8').read()
R = []
def rep(old, new, tag, count=1): R.append((old, new, tag, count))

# 1. the table's helpers and components, before FeesView -------------------------------------------------------------
rep("""function FeesView({ students, logs, onPatch, overrides }) {""", """/* Studio F17 (her 13 Dec 23:58): the month's invoices as one compact table, by lesson day (Monday first) or A-Z. A student
   with two weekly lessons is listed under both days but counted once, under the first; a family sits under its first
   child's day; anyone with no lesson day yet comes last. A tap on a row opens that student's or family's own card in place
   (the same card as before, with items and date chips). Every number is the card's own: feeCalcMonth, feeFamCalc; a day's
   subtotal adds what the month total above adds (sum: not a test student, a fee set), so the subtotals add up to it. */
const FT_DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];
const ftLessons = (c) => c.split ? c.lines.reduce((a, x) => a + (+x.n || 0), 0) : (+c.lessons || 0);
const ftExtras = (c) => feeCents((c.extras || []).reduce((a, x) => a + (+x.amount || 0), 0));
const FT_TONE = { paid: { background: "#e8f4ee", color: "#2e8a6e" }, overdue: { background: "#fdece5", color: "#b8421f" }, sent: { background: "#eeeef6", color: "#26296b" }, not: { background: "#f6f6fb", color: "#6d6f9c" } };
const FT_VIEW_KEY = "pb_fees_view_v1";
function feeTableItems(rows, fams, famOf, today) {
  const out = [];
  fams.forEach(g => {
    const f = feeFamCalc(g), ready = f.on.length > 0, overdue = f.sent && !f.paid && today >= f.first, k0 = g.kids[0].s, part = f.part || f.partPaid;
    out.push({ key: "f:" + g.fam, g, name: g.name + " family", kids: g.kids.map(r => firstNameOf(r.s.name)).join(", "), day1: k0.lessonDay || "", day2: "", time1: k0.lessonTime || "",
      lessons: g.kids.reduce((a, r) => a + (r.c.fee > 0 ? ftLessons(r.c) : 0), 0), extras: feeCents(g.kids.reduce((a, r) => a + (r.c.fee > 0 ? ftExtras(r.c) : 0), 0)),
      total: ready ? f.total : null, sum: feeCents(g.kids.reduce((a, r) => a + (r.c.fee > 0 ? +r.c.total || 0 : 0), 0)), payBy: f.who.payBy || "",
      st: f.paid ? "paid" : f.sent || part ? "sent" : "not", tone: f.paid ? "paid" : overdue ? "overdue" : f.sent || part ? "sent" : "not",
      word: f.paid ? "Paid" : overdue ? "Overdue" : f.sent ? "Sent" : f.partPaid ? "Partly paid" : f.part ? "Partly sent" : "Not sent" });
  });
  rows.filter(r => !famOf[r.s.id]).forEach(r => {
    const { s, c } = r, inv = c.inv || {}, paid = !!inv.paidAt, sent = !!inv.sentAt, overdue = sent && !paid && today >= c.first;
    const twice = s.lessonsPerWeek == 2 && !!s.lessonDay2 && s.lessonDay2 !== s.lessonDay;
    out.push({ key: "s:" + s.id, r, name: s.name, test: !!s.test, day1: s.lessonDay || "", day2: twice ? s.lessonDay2 : "", time1: s.lessonTime || "", time2: s.lessonTime2 || "",
      lessons: ftLessons(c), extras: ftExtras(c), total: c.fee > 0 && c.lessons > 0 ? c.total : null, sum: !s.test && c.fee > 0 ? +c.total || 0 : 0, payBy: s.payBy || "",
      st: paid ? "paid" : sent ? "sent" : "not", tone: paid ? "paid" : overdue ? "overdue" : sent ? "sent" : "not",
      word: paid ? "Paid" : overdue ? "Overdue" : sent ? "Sent" : "Not sent" });
  });
  return out;
}
function FeeViewBar({ view, setView, filter, setFilter, items }) {
  const n = { all: items.length, not: 0, sent: 0, paid: 0 }; items.forEach(x => { n[x.st]++; });
  const on = { background: "#26296b", color: "#fff", borderColor: "#26296b" };
  return (
    <div className="flex flex-wrap items-center gap-2 mb-3" data-testid="ft-bar">
      <div className="flex" role="tablist" aria-label="Show the invoices" style={{border:"1.5px solid rgba(38,41,107,.14)",borderRadius:999,padding:2}}>
        {[["day", "By day"], ["az", "A-Z"], ["cards", "Cards"]].map(([v, t]) => <button key={v} role="tab" aria-selected={view === v} className="pb-act" style={view === v ? on : {borderColor:"transparent"}} onClick={() => setView(v)} data-testid={"ft-view-" + v}>{t}</button>)}
      </div>
      {view !== "cards" ? <div className="flex flex-wrap gap-2" role="group" aria-label="Which invoices">
        {[["all", "All"], ["not", "Not sent"], ["sent", "Sent, not paid"], ["paid", "Paid"]].map(([k, t]) => <button key={k} className="pb-act quiet" aria-pressed={filter === k} style={filter === k ? on : null} onClick={() => setFilter(k)} data-testid={"ft-filter-" + k}>{t} <span style={{opacity:.75}}>{n[k]}</span></button>)}
      </div> : null}
    </div>
  );
}
function FeeTable({ items, view, filter, openKey, setOpen, renderOpen }) {
  const shown = items.filter(x => filter === "all" || x.st === filter);
  const byTime = (a, b) => (a.t || "99").localeCompare(b.t || "99") || a.x.name.localeCompare(b.x.name);
  let groups;
  if (view === "az") groups = [{ day: "az", title: "", list: shown.slice().sort((a, b) => a.name.localeCompare(b.name)).map(x => ({ x, dup: false, t: "" })) }];
  else {
    groups = FT_DAYS.map(d => ({ day: d, title: d, list: [] }));
    const wait = { day: "none", title: "No lesson day yet", list: [] };
    shown.forEach(x => {
      (groups.find(g => g.day === x.day1) || wait).list.push({ x, dup: false, t: x.time1 });
      if (x.day2) { const g2 = groups.find(g => g.day === x.day2); if (g2) g2.list.push({ x, dup: true, t: x.time2 }); }
    });
    groups.forEach(g => g.list.sort(byTime));
    groups = groups.concat([wait]).filter(g => g.list.length);
  }
  const subOf = (g) => feeCents(g.list.filter(e => !e.dup).reduce((a, e) => a + e.x.sum, 0));
  const tone = (k) => FT_TONE[k] || FT_TONE.not;
  return (
    <div data-testid="fees-table" style={{overflowX:"hidden"}}>
      <style>{".ft-tb{width:100%;border-collapse:collapse;font-size:14px;color:#26296b;background:#fff;border-radius:10px}.ft-tb th,.ft-tb td{padding:7px 8px;border-bottom:1px solid #ecebf3;text-align:left;vertical-align:middle}.ft-tb thead th{font-size:11px;font-weight:700;color:#6d6f9c;text-transform:uppercase;letter-spacing:.04em}.ft-tb .num{text-align:right;white-space:nowrap}.ft-tb tr.ft-r{cursor:pointer}.ft-tb tr.ft-r:hover td{background:#f8f8fc}.ft-tb tr.ft-r:focus-visible td{outline:2px solid #26296b;outline-offset:-2px}.ft-tb tr.ft-day td{background:#f6f6fb;font-weight:800;border-bottom:1.5px solid #26296b;padding-top:9px}.ft-tb tr.ft-sub td{font-weight:700;color:#4a4d86}.ft-tb tr.ft-open>td{background:#fbfbfe;padding:10px 6px 2px}.ft-tb .ft-note{display:block;font-size:11px;font-weight:400;color:#8a8cb0}@media (max-width:600px){.ft-tb .ft-m{display:none}.ft-tb th,.ft-tb td{padding:7px 5px}}"}</style>
      {groups.length === 0 ? <p className="text-sm" style={{color:"#6d6f9c"}} data-testid="ft-none">No invoices here this month.</p> : (
      <table className="ft-tb" data-testid="ft-table">
        <thead><tr><th>Student</th><th className="num ft-m">Lessons</th><th className="num ft-m">Extras</th><th className="num">Total</th><th className="ft-m">Pays by</th><th>Status</th></tr></thead>
        {groups.map(g => (
          <tbody key={g.day} data-testid="ft-group" data-day={g.day}>
            {g.title ? <tr className="ft-day"><td colSpan={6}>{g.title}</td></tr> : null}
            {g.list.map(e => {
              const x = e.x, k = x.key + "@" + g.day, isOpen = openKey === k, toggle = () => setOpen(isOpen ? null : k);
              const note = x.kids ? x.kids : e.dup ? "2nd lesson · counted under " + x.day1 : x.day2 ? "also " + x.day2 : x.test ? "test · not in the totals" : view === "az" && x.day1 ? x.day1 : "";
              return (
                <React.Fragment key={k}>
                  <tr className="ft-r" role="button" tabIndex={0} aria-expanded={isOpen} onClick={toggle} onKeyDown={ev => { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); toggle(); } }}
                    data-testid="ft-row" data-key={x.key} data-dup={e.dup ? "1" : "0"} style={e.dup ? {color:"#8a8cb0"} : null}>
                    <td><span style={{fontWeight:700}}>{isOpen ? "▾ " : "▸ "}{x.name}</span>{note ? <span className="ft-note">{note}</span> : null}</td>
                    <td className="num ft-m">{x.lessons}</td>
                    <td className="num ft-m">{x.extras ? (x.extras < 0 ? "-" : "") + feeMoney(Math.abs(x.extras)) : "—"}</td>
                    <td className="num" style={{fontWeight:800}} data-testid="ft-total">{x.total == null ? "—" : e.dup ? <span title={"counted under " + x.day1}>({feeMoney(x.total)})</span> : feeMoney(x.total)}</td>
                    <td className="ft-m">{x.payBy === "cash" ? "Cash" : x.payBy === "transfer" ? "Bank" : "—"}</td>
                    <td><span className="text-xs px-2 py-0.5 rounded-full font-bold" style={{...tone(x.tone), whiteSpace:"nowrap"}} data-testid="ft-status" data-st={x.st}>{x.word}</span></td>
                  </tr>
                  {isOpen ? <tr className="ft-open" data-testid="ft-open"><td colSpan={6}>{renderOpen(x)}</td></tr> : null}
                </React.Fragment>
              );
            })}
            {view !== "az" ? <tr className="ft-sub" data-testid="ft-sub" data-day={g.day}><td>{g.title} subtotal</td><td className="ft-m"></td><td className="ft-m"></td><td className="num" data-testid="ft-sub-total">{feeMoney(subOf(g))}</td><td className="ft-m"></td><td></td></tr> : null}
          </tbody>
        ))}
      </table>
      )}
    </div>
  );
}
function FeesView({ students, logs, onPatch, overrides }) {""", 'components')

# 2. state: the view (kept on this device), the filter, the open row --------------------------------------------------
rep("""  const [kidsOpen, setKidsOpen] = useState({});   // Studio F15: a family's children's own cards shown
""", """  const [kidsOpen, setKidsOpen] = useState({});   // Studio F15: a family's children's own cards shown
  // Studio F17: By day (the default), A-Z or the cards as before; the choice is kept on this device only
  const [tView, setTView] = useState(() => { try { const v = localStorage.getItem(FT_VIEW_KEY); return v === "az" || v === "cards" ? v : "day"; } catch (e) { return "day"; } });
  const [tFilter, setTFilter] = useState("all");
  const [tOpen, setTOpen] = useState(null);
  const pickView = (v) => { setTView(v); setTOpen(null); try { localStorage.setItem(FT_VIEW_KEY, v); } catch (e) {} };
""", 'state')

# 3. a family's block as a function (the cards and the table's open row use the same) ---------------------------------
rep("""  return (
    <div data-testid="fees">
      <FeesByMonth""", """  const famBlock = (g) => <React.Fragment key={"fam-" + g.fam}>
        <FeeFamilyCard g={g} cur={cur} byMonth={byMonth} studio={studio} students={students} onPatch={onPatch} copy={copy} copied={copied} bankMissing={bankMissing} addItem={addItem}
          kidsOpen={!!kidsOpen[g.fam]} onToggleKids={() => setKidsOpen(x => ({ ...x, [g.fam]: !x[g.fam] }))}/>
        {kidsOpen[g.fam] ? <div style={{marginLeft:14}} data-testid="fam-kids">{g.kids.map(r => oneCard(r, true))}</div> : null}
      </React.Fragment>;
  const tItems = byMonth && rows.length ? feeTableItems(rows, fams, famOf, today) : [];   // Studio F17
  return (
    <div data-testid="fees">
      <FeesByMonth""", 'famBlock')

# 4. the list: the table in month mode (unless she picks Cards), the cards as before otherwise ------------------------
rep("""      {fams.map(g => <React.Fragment key={"fam-" + g.fam}>
        <FeeFamilyCard g={g} cur={cur} byMonth={byMonth} studio={studio} students={students} onPatch={onPatch} copy={copy} copied={copied} bankMissing={bankMissing} addItem={addItem}
          kidsOpen={!!kidsOpen[g.fam]} onToggleKids={() => setKidsOpen(x => ({ ...x, [g.fam]: !x[g.fam] }))}/>
        {kidsOpen[g.fam] ? <div style={{marginLeft:14}} data-testid="fam-kids">{g.kids.map(r => oneCard(r, true))}</div> : null}
      </React.Fragment>)}
      {rows.filter(r => !famOf[r.s.id]).map(r => oneCard(r, false))}
""", """      {byMonth && rows.length ? <FeeViewBar view={tView} setView={pickView} filter={tFilter} setFilter={(k) => { setTFilter(k); setTOpen(null); }} items={tItems}/> : null}
      {byMonth && rows.length && tView !== "cards" ? (
        <FeeTable items={tItems} view={tView} filter={tFilter} openKey={tOpen} setOpen={setTOpen} renderOpen={x => x.g ? famBlock(x.g) : oneCard(x.r, false)}/>
      ) : <>
      {fams.map(famBlock)}
      {rows.filter(r => !famOf[r.s.id]).map(r => oneCard(r, false))}
      </>}
""", 'list')

for old, new, tag, count in R:
    n = src.count(old)
    if n != count:
        sys.exit('patch_f17: "%s" found %d times (expected %d): not patched' % (tag, n, count))
    src = src.replace(old, new)
open(sys.argv[2], 'w', encoding='utf-8').write(src)
print('ok %d replacements' % len(R))
