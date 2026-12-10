#!/usr/bin/env python3
# Studio F5 (10 Dec 2026): the Fees tab (term invoices, paid / unpaid, messages ready to send) and the 2027 policy
# in the requests inbox. No database change: fees and invoices live in each student's `extra`, studio details in the
# teacher's own account metadata. Run from the repo root.
import sys
p = sys.argv[1] if len(sys.argv) > 1 else 'teacher-dashboard.html'
s = open(p, encoding='utf-8').read()

def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        sys.exit('expected 1, found %d: %r' % (n, old[:90]))
    s = s.replace(old, new)

FEES = r'''/* ═══════════════════════════════════════════════════════════════════════════
   FEES (Studio F5, 10 Dec 2026; her 9 Dec: everyone by the term, the least office work).
   One invoice a term per student: the student's weekly lessons inside the term (public holidays out, fortnightly
   every other week, from the start date when it is inside the term), minus lessons the teacher cancelled last term,
   times the student's own fee, plus GST when switched on. Stored with no database change:
     student.extra: fee, payer, mobile, email, payBy ("transfer" | "cash"),
                    invoices { "<term>": { no, sentAt, paidAt, paidBy, total, lessonsSet } }
     the teacher's account metadata `studio`: business, abn, gst, bank details, terms, holidays.
   Sending is one tap from her own phone or mail: the buttons open Messages or Mail with the text filled in.
═══════════════════════════════════════════════════════════════════════════ */
const STUDIO_DEFAULT = {
  business: "Clara Music", abn: "", gst: true, bankName: "", bsb: "", account: "",
  // NSW public schools, Eastern division, first to last day for students (education.nsw.gov.au, read 9 Dec 2026)
  terms: { "2027-T1": { start: "2027-02-03", end: "2027-04-09" }, "2027-T2": { start: "2027-04-29", end: "2027-07-02" },
           "2027-T3": { start: "2027-07-20", end: "2027-09-24" }, "2027-T4": { start: "2027-10-11", end: "2027-12-17" } },
  // Public holidays inside or beside the 2027 terms: Good Friday, Easter Saturday, Easter Monday, Anzac Day (observed), King's Birthday, Labour Day
  holidays: ["2027-03-26", "2027-03-27", "2027-03-29", "2027-04-26", "2027-06-14", "2027-10-04"],
};
const FEE_DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
const feeMoney = (n) => "$" + (Math.round((+n || 0) * 100) / 100).toFixed(2);
const feeTermLabel = (k) => { const m = /^(\d{4})-T(\d)$/.exec(k); return m ? "Term " + m[2] + ", " + m[1] : k; };
const feeMonday = (d) => { const m = new Date(d); m.setDate(d.getDate() - ((d.getDay() + 6) % 7)); return m; };
function feeLessonDates(s, term, holidays) {
  if (!term || !term.start || !term.end || term.end < term.start) return [];
  const out = [], from = s.startDate && s.startDate > term.start ? s.startDate : term.start;
  const fort = s.lessonsPerWeek === "fortnightly", twice = s.lessonsPerWeek == 2 && !!s.lessonDay2;
  const startMon = s.startDate ? feeMonday(new Date(s.startDate + "T12:00:00")) : null;
  for (let d = new Date(from + "T12:00:00"), n = 0; ymdLocal(d) <= term.end && n < 200; d.setDate(d.getDate() + 1), n++) {
    const ymd = ymdLocal(d), dn = FEE_DAYS[d.getDay()];
    if ((holidays || []).includes(ymd)) continue;
    const hit1 = s.lessonDay === dn, hit2 = twice && s.lessonDay2 === dn;
    if (!hit1 && !hit2) continue;
    if (fort && startMon && Math.round((feeMonday(d) - startMon) / 6048e5) % 2 !== 0) continue;
    out.push(ymd); if (hit1 && hit2) out.push(ymd);
  }
  return out;
}
function feeCalc(s, key, studio, logs) {
  const term = studio.terms[key] || {}, inv = (s.invoices || {})[key] || {};
  const dates = feeLessonDates(s, term, studio.holidays);
  const keys = Object.keys(studio.terms).sort(), prev = studio.terms[keys[keys.indexOf(key) - 1]];
  const credits = prev ? (logs || []).filter(l => String(l.studentId) === String(s.id) && l.type === "cancelled" && l.reason === "teacher" && l.date >= prev.start && l.date <= prev.end).length : 0;
  const auto = Math.max(0, dates.length - credits);
  const lessons = inv.lessonsSet != null ? +inv.lessonsSet : auto;
  const fee = +s.fee || 0, sub = fee * lessons, gst = studio.gst ? sub * 0.1 : 0;
  return { term, inv, dates, credits, auto, lessons, fee, sub, gst, total: sub + gst, first: dates[0] || term.start, lateStart: !!(s.startDate && s.startDate > term.start) };
}
const feeNextNo = (students, key) => {
  const max = Math.max(0, ...students.map(s => { const x = /-(\d+)$/.exec((((s.invoices || {})[key]) || {}).no || ""); return x ? +x[1] : 0; }));
  return key.slice(2, 4) + "T" + key.slice(-1) + "-" + String(max + 1).padStart(2, "0");
};
const feePayLine = (s, studio, no) => s.payBy === "cash"
  ? "Cash: the full amount in an envelope with " + firstNameOf(s.name) + "'s name, at the first lesson."
  : "Bank transfer: " + [studio.bankName, studio.bsb ? "BSB " + studio.bsb : "", studio.account ? "account " + studio.account : ""].filter(Boolean).join(", ") + ". Reference: " + no + ".";
function feeMsg(kind, s, c, key, studio, no, link) {
  const first = firstNameOf(s.name), hi = "Hi" + (s.payer ? " " + firstNameOf(s.payer) : "") + ",";
  const sum = c.lessons + " lesson" + (c.lessons === 1 ? "" : "s") + " x " + feeMoney(c.fee) + " = " + feeMoney(c.sub) + (studio.gst ? " + GST " + feeMoney(c.gst) + " = " + feeMoney(c.total) : "");
  if (kind === "reminder") return hi + " a friendly reminder that " + first + "'s piano fees for " + feeTermLabel(key) + " (" + feeMoney(c.total) + ", invoice " + no + ") are due before the first lesson on " + fmtShort(c.first) + ".\n" + feePayLine(s, studio, no) + "\nThank you! " + studio.business;
  if (kind === "pause") return hi + " " + first + "'s fees for " + feeTermLabel(key) + " (" + feeMoney(c.total) + ", invoice " + no + ") are still unpaid. As in the studio policy, lessons pause from the second week until they are paid; paused weeks are still charged because the place is kept.\n" + feePayLine(s, studio, no) + "\n" + studio.business;
  if (kind === "receipt") return hi + " thank you: " + first + "'s fees for " + feeTermLabel(key) + " (" + feeMoney(c.total) + ", invoice " + no + ") are paid. " + studio.business;
  return hi + " here is " + first + "'s piano lesson invoice for " + feeTermLabel(key) + " (" + fmtShort(c.term.start) + " to " + fmtShort(c.term.end) + ").\n"
    + sum + "\nDue before the first lesson, " + fmtShort(c.first) + ".\n" + feePayLine(s, studio, no)
    + "\nInvoice " + no + " · " + studio.business + (studio.abn ? " · ABN " + studio.abn : "")
    + (link ? "\nIf " + first + " can't come to a lesson, it can be online at the usual time: " + link : "");
}
const feeSms = (s, text) => "sms:" + String(s.mobile || "").replace(/[^\d+]/g, "") + "?&body=" + encodeURIComponent(text);
const feeMail = (s, subject, text) => "mailto:" + encodeURIComponent(s.email || "") + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(text);
function feeOpenInvoice(s, c, key, studio, no) {
  const w = window.open("", "_blank");
  if (!w) { alert("Allow pop-ups for this page to open the invoice."); return; }
  const e = stEsc, paid = c.inv.paidAt;
  const css = "body{font-family:Inter,-apple-system,'Segoe UI',sans-serif;color:#26296b;margin:0;background:#fff}.pg{max-width:720px;margin:0 auto;padding:40px 36px}"
    + "h1{font-family:'Playfair Display',Georgia,serif;font-size:30px;margin:0}small{color:#6d6f9c}table{width:100%;border-collapse:collapse;margin:22px 0}"
    + "th{text-align:left;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#6d6f9c;border-bottom:2px solid #26296b;padding:6px 4px}td{padding:9px 4px;border-bottom:1px solid #e2e1ec}"
    + ".r{text-align:right}.tot td{font-weight:800;font-size:17px;border-bottom:0}.top{display:flex;justify-content:space-between;gap:20px;align-items:flex-start}"
    + ".box{border:1px solid #e2e1ec;border-left:4px solid #e4572e;border-radius:0 10px 10px 0;padding:12px 14px;font-size:14px;margin-top:14px}"
    + ".paid{display:inline-block;border:3px solid #2e8a6e;color:#2e8a6e;font-weight:800;letter-spacing:.14em;padding:4px 12px;border-radius:8px;transform:rotate(-4deg);margin-top:8px}"
    + ".pol{font-size:12px;color:#6d6f9c;margin-top:22px;line-height:1.5}.bar{padding:12px;text-align:center;background:#f6f6fb}.bar button{font:700 14px Inter,sans-serif;background:#26296b;color:#fff;border:0;border-radius:99px;padding:9px 20px;cursor:pointer}"
    + "@media print{.bar{display:none}.pg{padding:0}}";
  const rows = '<tr><td>Piano lessons, ' + e(feeTermLabel(key)) + ' (' + e(fmtShort(c.term.start)) + ' to ' + e(fmtShort(c.term.end)) + ')<br><small>' + e(s.name) + ' · ' + (s.lessonDuration || 45) + ' min · ' + e(s.lessonDay || "") + (c.credits ? ' · ' + c.credits + ' lesson' + (c.credits === 1 ? '' : 's') + ' the teacher cancelled last term taken off' : '') + '</small></td><td class="r">' + c.lessons + '</td><td class="r">' + feeMoney(c.fee) + '</td><td class="r">' + feeMoney(c.sub) + '</td></tr>'
    + (studio.gst ? '<tr><td>GST (10%)</td><td></td><td></td><td class="r">' + feeMoney(c.gst) + '</td></tr>' : '')
    + '<tr class="tot"><td>Total' + (studio.gst ? ' (including GST)' : '') + '</td><td></td><td></td><td class="r">' + feeMoney(c.total) + '</td></tr>';
  w.document.write('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Invoice ' + e(no) + ' · ' + e(studio.business) + '</title><style>' + css + '</style></head><body>'
    + '<div class="bar"><button onclick="window.print()">Print or save as PDF</button></div><div class="pg">'
    + '<div class="top"><div><h1>' + e(studio.business) + '</h1>' + (studio.abn ? '<small>ABN ' + e(studio.abn) + '</small>' : '') + '</div>'
    + '<div class="r"><b>' + (studio.gst ? 'TAX INVOICE' : 'INVOICE') + '</b><br>' + e(no) + '<br><small>' + e(fmtDate(c.inv.sentAt || todayStr())) + '</small>' + (paid ? '<br><span class="paid">PAID</span>' : '') + '</div></div>'
    + '<p style="margin-top:26px"><small>To</small><br><b>' + e(s.payer || s.name) + '</b>' + (s.payer ? '<br><small>for ' + e(s.name) + '</small>' : '') + '</p>'
    + '<table><thead><tr><th>Item</th><th class="r">Lessons</th><th class="r">Per lesson</th><th class="r">Amount</th></tr></thead><tbody>' + rows + '</tbody></table>'
    + (paid ? '<div class="box"><b>Paid ' + e(fmtDate(paid)) + '</b>' + (c.inv.paidBy ? ' · ' + e(c.inv.paidBy === "cash" ? "cash" : "bank transfer") : '') + '. Thank you.</div>'
            : '<div class="box"><b>Due before the first lesson, ' + e(fmtDate(c.first)) + '.</b><br>' + e(feePayLine(s, studio, no)) + '</div>')
    + '<p class="pol">Studio policy: fees are paid once a term, in full, before the term’s first lesson. A lesson your child misses is not made up, refunded or carried over; instead it can be online at the usual time (ask through your lesson link by 2 hours before). A lesson the teacher cancels comes off the next term’s invoice. To stop lessons, tell the teacher at least 2 weeks before the next term.</p>'
    + '</div></body></html>');
  w.document.close();
}
function StudioDetails({ studio, onSave, saved }) {
  const [d, setD] = useState(studio);
  useEffect(() => { setD(studio); }, [studio]);
  const set = (k, v) => setD(x => ({ ...x, [k]: v }));
  const setTerm = (k, f, v) => setD(x => ({ ...x, terms: { ...x.terms, [k]: { ...x.terms[k], [f]: v } } }));
  const lab = "block text-xs font-bold text-slate-500 mb-1 uppercase tracking-wide";
  return (
    <details className="card p-4 mb-5" data-testid="studio-details" open={!(studio.bsb && studio.account)}>
      <summary className="font-bold cursor-pointer" style={{color:"#26296b"}}>Studio details <span className="text-xs font-normal" style={{color:"#6d6f9c"}}>· on every invoice{!(studio.bsb && studio.account) ? " · add your bank details" : ""}</span></summary>
      <div className="mt-3" style={{display:"grid",gridTemplateColumns:"repeat(auto-fit,minmax(200px,1fr))",gap:12}}>
        <div><label className={lab}>Business name</label><input className="input w-full" value={d.business} onChange={e=>set("business", e.target.value)} data-testid="sd-business"/></div>
        <div><label className={lab}>ABN</label><input className="input w-full" value={d.abn} onChange={e=>set("abn", e.target.value)}/></div>
        <div><label className={lab}>Bank account name</label><input className="input w-full" value={d.bankName} onChange={e=>set("bankName", e.target.value)}/></div>
        <div><label className={lab}>BSB</label><input className="input w-full" value={d.bsb} onChange={e=>set("bsb", e.target.value)} inputMode="numeric" data-testid="sd-bsb"/></div>
        <div><label className={lab}>Account number</label><input className="input w-full" value={d.account} onChange={e=>set("account", e.target.value)} inputMode="numeric" data-testid="sd-account"/></div>
        <label className="flex items-center gap-2 text-sm" style={{color:"#26296b",alignSelf:"end",paddingBottom:8}}><input type="checkbox" checked={!!d.gst} onChange={e=>set("gst", e.target.checked)} style={{accentColor:"#26296b"}} data-testid="sd-gst"/> Add 10% GST to fees</label>
      </div>
      <p className={lab + " mt-4"}>Terms (first and last day)</p>
      <div style={{display:"grid",gridTemplateColumns:"repeat(auto-fit,minmax(250px,1fr))",gap:8}}>
        {Object.keys(d.terms).sort().map(k => (
          <div key={k} className="flex items-center gap-2 text-sm" style={{color:"#26296b"}}>
            <span style={{width:86,flex:"none"}}>{feeTermLabel(k)}</span>
            <input type="date" className="input" style={{padding:"5px 8px",fontSize:12}} value={d.terms[k].start} onChange={e=>setTerm(k, "start", e.target.value)}/>
            <input type="date" className="input" style={{padding:"5px 8px",fontSize:12}} value={d.terms[k].end} onChange={e=>setTerm(k, "end", e.target.value)}/>
          </div>
        ))}
      </div>
      <label className={lab + " mt-4"}>Days with no lesson (public holidays and your closed days; YYYY-MM-DD, commas)</label>
      <input className="input w-full" style={{fontSize:12}} value={(d.holidays || []).join(", ")} onChange={e=>set("holidays", e.target.value.split(/[\s,]+/).filter(x => /^\d{4}-\d{2}-\d{2}$/.test(x)))} data-testid="sd-holidays"/>
      <div className="flex items-center gap-3 mt-4">
        <button className="btn-primary text-xs py-2 px-4" onClick={() => onSave(d)} data-testid="sd-save">Save studio details</button>
        {saved ? <span className="text-xs" style={{color: saved === "Saved" ? "#2e8a6e" : "#b8421f"}} data-testid="sd-saved">{saved}</span> : null}
      </div>
    </details>
  );
}
function FeesView({ students, logs, onPatch }) {
  const [studio, setStudio] = useState(null);
  const [saved, setSaved] = useState("");
  const [links, setLinks] = useState({});
  const [key, setKey] = useState(null);
  const [open, setOpen] = useState(null);
  const [copied, setCopied] = useState(null);
  useEffect(() => {
    const merge = (m) => ({ ...STUDIO_DEFAULT, ...(m || {}), terms: { ...STUDIO_DEFAULT.terms, ...((m && m.terms) || {}) } });
    _supabase.auth.getUser().then(({ data }) => setStudio(merge(data && data.user && data.user.user_metadata && data.user.user_metadata.studio)), () => setStudio(merge(null)));
    _supabase.from("student_links").select("student_id,token,active").then(({ data }) => { const m = {}; (data || []).forEach(r => { if (r.active) m[r.student_id] = r.token; }); setLinks(m); }, () => {});
  }, []);
  if (!studio) return <p className="text-sm text-slate-400">Loading…</p>;
  const keys = Object.keys(studio.terms).sort();
  const cur = key || keys.find(k => studio.terms[k].end >= todayStr()) || keys[keys.length - 1];
  const saveStudio = async (next) => {
    setStudio(next);
    const { error } = await _supabase.auth.updateUser({ data: { studio: next } });
    setSaved(error ? "Could not save: " + error.message : "Saved"); setTimeout(() => setSaved(""), 2500);
  };
  const list = students.filter(s => !s.paused);
  const rows = list.map(s => ({ s, c: feeCalc(s, cur, studio, logs) }));
  const real = rows.filter(r => !r.s.test && r.c.fee > 0);
  const sum = (f) => real.filter(f).reduce((a, r) => a + r.c.total, 0);
  const today = todayStr();
  const patchInv = (s, p) => onPatch(s, (base) => ({ invoices: { ...(base.invoices || {}), [cur]: { ...(((base.invoices || {})[cur]) || {}), ...p } } }));
  const copy = (id, text) => { const done = () => { setCopied(id); setTimeout(() => setCopied(null), 1500); }; try { navigator.clipboard.writeText(text).then(done, () => window.prompt("Copy:", text)); } catch (e) { window.prompt("Copy:", text); } };
  const bankMissing = !(studio.bsb && studio.account);
  return (
    <div data-testid="fees">
      <div className="flex flex-wrap items-center justify-between gap-3 mb-4">
        <div className="flex flex-wrap gap-2" role="tablist" aria-label="Term">
          {keys.map(k => <button key={k} className="pb-act" aria-pressed={k === cur} style={k === cur ? {background:"#26296b",color:"#fff",borderColor:"#26296b"} : null} onClick={() => setKey(k)} data-testid={"term-" + k}>{feeTermLabel(k)}</button>)}
        </div>
        <span className="text-xs" style={{color:"#6d6f9c"}}>{fmtShort(studio.terms[cur].start)} to {fmtShort(studio.terms[cur].end)}</span>
      </div>
      <div className="card p-4 mb-5 flex flex-wrap gap-x-8 gap-y-2 text-sm" style={{color:"#26296b"}} data-testid="fees-totals">
        <span>Term total <b>{feeMoney(sum(() => true))}</b></span>
        <span>Paid <b style={{color:"#2e8a6e"}}>{feeMoney(sum(r => r.c.inv.paidAt))}</b></span>
        <span>Sent, not paid <b style={{color:"#b8421f"}}>{feeMoney(sum(r => r.c.inv.sentAt && !r.c.inv.paidAt))}</b></span>
        <span>Not sent yet <b>{real.filter(r => !r.c.inv.sentAt && !r.c.inv.paidAt).length}</b></span>
      </div>
      <StudioDetails studio={studio} onSave={saveStudio} saved={saved}/>
      {rows.length === 0 && <p className="text-sm text-slate-400">No students yet.</p>}
      {rows.map(({ s, c }) => {
        const inv = c.inv, no = inv.no || feeNextNo(students, cur), first = firstNameOf(s.name);
        const link = links[s.id] ? lessonLinkUrl(links[s.id]) : "";
        const paid = !!inv.paidAt, sent = !!inv.sentAt, overdue = sent && !paid && today >= c.first, isOpen = open === s.id;
        const text = feeMsg("invoice", s, c, cur, studio, no, link);
        const markSent = () => { if (!sent) patchInv(s, { no, sentAt: today, total: c.total }); };
        const ready = c.fee > 0 && c.lessons > 0;
        return (
          <div key={s.id} className="card p-4 mb-3" data-testid="fee-row" data-student={s.id} style={{borderLeft:"4px solid " + (paid ? "#2e8a6e" : overdue ? "#e4572e" : sent ? "#26296b" : "#dcdcea")}}>
            <div className="flex flex-wrap items-center gap-x-3 gap-y-1">
              <b style={{color:"#26296b"}}>{s.name}</b>
              {s.test ? <span className="text-xs" style={{color:"#9a9cc0"}}>test · not in the totals</span> : null}
              <span className="text-xs px-2 py-0.5 rounded-full font-bold" data-testid="fee-status" style={paid ? {background:"#e8f4ee",color:"#2e8a6e"} : overdue ? {background:"#fdece5",color:"#b8421f"} : sent ? {background:"#eeeef6",color:"#26296b"} : {background:"#f6f6fb",color:"#6d6f9c"}}>
                {paid ? "Paid " + fmtShort(inv.paidAt) + (inv.paidBy === "cash" ? " · cash" : "") : overdue ? "Overdue · sent " + fmtShort(inv.sentAt) : sent ? "Sent " + fmtShort(inv.sentAt) : "Not sent"}
              </span>
              {sent || paid ? <span className="text-xs" style={{color:"#9a9cc0"}}>{inv.no}</span> : null}
              <span style={{marginLeft:"auto",fontWeight:800,color:"#26296b"}} data-testid="fee-total">{ready ? feeMoney(c.total) : "—"}</span>
            </div>
            <div className="flex flex-wrap items-center gap-2 mt-2 text-sm" style={{color:"#4a4d86"}}>
              <span>$</span>
              <input key={"f" + s.fee} type="number" min="0" step="0.5" defaultValue={s.fee || ""} placeholder="fee" aria-label={"Fee per lesson for " + s.name} className="input" style={{width:84,padding:"5px 8px"}} data-testid="fee-input"
                onBlur={e => { const v = e.target.value === "" ? "" : +e.target.value; if (v !== (s.fee || "")) onPatch(s, { fee: v }); }}/>
              <span>a lesson ×</span>
              <input key={"l" + c.lessons} type="number" min="0" step="1" defaultValue={c.lessons} aria-label={"Lessons this term for " + s.name} className="input" style={{width:64,padding:"5px 8px"}} data-testid="fee-lessons"
                onBlur={e => { const v = e.target.value === "" ? null : +e.target.value; if (v !== c.lessons) patchInv(s, { lessonsSet: v === c.auto ? null : v }); }}/>
              <span>lessons{studio.gst ? " + GST" : ""}</span>
              <span className="text-xs" style={{color:"#9a9cc0"}}>
                {s.lessonDay}{s.lessonsPerWeek === "fortnightly" ? ", fortnightly" : ""}{c.lateStart ? " · from " + fmtShort(s.startDate) : ""}{c.credits ? " · " + c.credits + " you cancelled last term taken off" : ""}{inv.lessonsSet != null ? " · set by hand (the count was " + c.auto + ")" : ""}
              </span>
            </div>
            {!c.fee ? <p className="text-xs mt-2" style={{color:"#b8421f"}} data-testid="fee-need">Set the fee per lesson to make this invoice.</p> : null}
            {ready && (
              <div className="flex flex-wrap gap-2 mt-3">
                {s.mobile ? <a className="pb-act primary" href={feeSms(s, text)} onClick={markSent} data-testid="fee-text">Text invoice</a> : null}
                {s.email ? <a className="pb-act" href={feeMail(s, "Piano lessons, " + feeTermLabel(cur) + ": invoice " + no, text)} onClick={markSent} data-testid="fee-email">Email invoice</a> : null}
                <button className="pb-act" onClick={() => { markSent(); feeOpenInvoice(s, { ...c, inv: { ...inv, sentAt: inv.sentAt || today } }, cur, studio, no); }} data-testid="fee-print">Invoice (print / PDF)</button>
                <button className="pb-act quiet" onClick={() => copy("i" + s.id, text)} data-testid="fee-copy">{copied === "i" + s.id ? "Copied" : "Copy text"}</button>
                {sent && !paid && s.mobile ? <a className="pb-act" href={feeSms(s, feeMsg(today > c.first ? "pause" : "reminder", s, c, cur, studio, no))} data-testid="fee-remind">{today > c.first ? "Text: lessons pause" : "Text reminder"}</a> : null}
                {!paid ? <>
                  <button className="pb-act" onClick={() => patchInv(s, { no, sentAt: inv.sentAt || today, total: c.total, paidAt: today, paidBy: "transfer" })} data-testid="fee-paid">Paid</button>
                  <button className="pb-act" onClick={() => patchInv(s, { no, sentAt: inv.sentAt || today, total: c.total, paidAt: today, paidBy: "cash" })} data-testid="fee-paid-cash">Paid (cash)</button>
                </> : <>
                  {s.mobile ? <a className="pb-act quiet" href={feeSms(s, feeMsg("receipt", s, c, cur, studio, no))} data-testid="fee-receipt">Text receipt</a> : null}
                  <button className="pb-act quiet" onClick={() => patchInv(s, { paidAt: null, paidBy: null })} data-testid="fee-unpaid">Undo paid</button>
                </>}
              </div>
            )}
            {ready && bankMissing && s.payBy !== "cash" ? <p className="text-xs mt-2" style={{color:"#b8421f"}}>Add your bank details in Studio details before sending.</p> : null}
            {ready && !s.mobile && !s.email ? <p className="text-xs mt-2" style={{color:"#6d6f9c"}}>Add a mobile or email under Contact to send with one tap.</p> : null}
            <button className="text-xs underline mt-2" style={{color:"#6d6f9c"}} onClick={() => setOpen(isOpen ? null : s.id)} data-testid="fee-contact-toggle">{isOpen ? "Hide contact" : "Contact" + (s.mobile || s.email ? ": " + [s.payer, s.mobile, s.email].filter(Boolean).join(" · ") : " (add)")}</button>
            {isOpen && (
              <div className="mt-2" style={{display:"grid",gridTemplateColumns:"repeat(auto-fit,minmax(170px,1fr))",gap:8}} data-testid="fee-contact">
                {[["payer", "Parent's name", "text"], ["mobile", "Mobile", "tel"], ["email", "Email", "email"]].map(([k, ph, type]) => (
                  <input key={k + (s[k] || "")} type={type} className="input" style={{padding:"6px 10px",fontSize:13}} defaultValue={s[k] || ""} placeholder={ph} aria-label={ph} data-testid={"fc-" + k}
                    onBlur={e => { const v = e.target.value.trim(); if (v !== (s[k] || "")) onPatch(s, { [k]: v }); }}/>
                ))}
                <select className="input" style={{padding:"6px 10px",fontSize:13}} value={s.payBy || "transfer"} onChange={e => onPatch(s, { payBy: e.target.value })} aria-label="Pays by" data-testid="fc-payby">
                  <option value="transfer">Pays by bank transfer</option><option value="cash">Pays in cash</option>
                </select>
              </div>
            )}
          </div>
        );
      })}
      <p className="text-xs mt-4" style={{color:"#9a9cc0"}}>The lesson count is this student’s lesson day inside the term, without the days listed under Studio details. Change a count by hand when it should differ.</p>
    </div>
  );
}

'''

# 1. the Fees components, before the requests inbox
rep('''/* ═══════════════════════════════════════════════════════════════════════════
   LESSON CHANGE REQUESTS (Studio F3, 5 Dec 2026)''', FEES + '''/* ═══════════════════════════════════════════════════════════════════════════
   LESSON CHANGE REQUESTS (Studio F3, 5 Dec 2026; the 2027 policy since F5: no make-up, online at the usual time by 2 hours before)''')

# 2. App: save part of a student (the latest copy, so two quick saves never overwrite each other)
rep('''  const _doDeleteStudent = async (id) => {''', '''  // Studio F5: save a few fields of one student (the Fees tab). `patch` is an object or a function of the latest student.
  const studentsRef = React.useRef(students); studentsRef.current = students;
  const patchStudent = async (s, patch) => {
    const base = studentsRef.current.find(x => x.id === s.id) || s;
    const merged = { ...base, ...(typeof patch === "function" ? patch(base) : patch) };
    studentsRef.current = studentsRef.current.map(x => x.id === s.id ? merged : x);
    setStudents(studentsRef.current);
    const { error } = await _supabase.from("students").update({ extra: studentToRow(merged).extra }).eq("id", s.id);
    if (error) { alert("Could not save: " + error.message + ". Reload the page before trying again."); return; }
    if (selected?.id === s.id) setSelected(merged);
  };

  const _doDeleteStudent = async (id) => {''')

# 3. the tab and its view
rep('''{[["today","Today"],["students","Students"],["schedule","Schedule"]].map(([key,label])=>(''',
    '''{[["today","Today"],["students","Students"],["schedule","Schedule"],["fees","Fees"]].map(([key,label])=>(''')
rep('''        {/* Schedule tab */}''', '''        {/* Fees tab (Studio F5) */}
        {tab==="fees" && <FeesView students={students} logs={logs} onPatch={patchStudent}/>}

        {/* Schedule tab */}''')

# 4. the requests inbox follows the 2027 policy
rep('''          const isDone = r.status === "done", late = !r.in_time;''', '''          const isDone = r.status === "done", late = r.kind === "online" && +r.hours_before < 2;''')
rep('''<span style={{fontSize:11,fontWeight:800,letterSpacing:".05em",textTransform:"uppercase",borderRadius:99,padding:"2px 9px",background:late ? "#fdece5" : "#e8f4ee",color:late ? "#b8421f" : "#2e8a6e"}} data-testid="request-tag">{late ? "Under 2 days" : "In time"}</span>''',
    '''<span style={{fontSize:11,fontWeight:800,letterSpacing:".05em",textTransform:"uppercase",borderRadius:99,padding:"2px 9px",background:late ? "#fdece5" : r.kind === "online" ? "#e8f4ee" : "#eeeef6",color:late ? "#b8421f" : r.kind === "online" ? "#2e8a6e" : "#26296b"}} data-testid="request-tag">{late ? "Under 2 hours" : r.kind === "online" ? "Online" : "No make-up"}</span>''')
rep('''{r.kind === "online" ? " · usual fee" : late ? " · full fee, no make-up (online still possible)" : " · offer another time or online"}''',
    '''{r.kind === "online" ? (late ? " · under 2 hours’ notice: message them if it can still be online" : " · send the video link") : r.kind === "move" ? " · times change only from a new term (2027 policy)" : " · not made up, refunded or carried over; send the home plan"}''')
rep('''notes: "Parent request" + (late ? " (under 2 days)" : "") + (r.note ? ": " + r.note : "") })}>{late ? "Log no lesson" : "Log no lesson + make-up"}</button>''',
    '''notes: "Parent request" + (r.note ? ": " + r.note : "") })}>Log no lesson</button>''')

# 5. the link message and box follow the 2027 policy
rep('''"\\nIt shows the studio policy (2 days' notice) for each lesson straight away and keeps a record for both of us.";''',
    '''"\\nIf your child can't come, the lesson can be online at the usual time: ask there by 2 hours before. It shows the studio policy and keeps a record for both of us.";''')
rep('''It explains the 2-day policy for each lesson and the request lands on your Today tab.''', '''It explains the studio policy every time (no make-ups; online at the usual time instead) and the request lands on your Today tab.''')

open(p, 'w', encoding='utf-8').write(s)
print('ok')
