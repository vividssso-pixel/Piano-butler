/* ===== Studio F19 (her 15 Dec 2026 13:56; Director's note 14:00): Fees & notices in three parts; closed days at once ===== */
/* Studio F19 (her 15 Dec 13:56): (A) Fees & notices shows one part at a time: "This month" (or "This term"), "Lessons by
   student", "Settings"; the By month / By term choice stays on top; the part last opened is kept on this device. Layout only.
   (B) Holidays at once. The teacher's account metadata `studio` gains
     closed: [{ id, from, to, label }]   every day from..to is a closed day, exactly like a day in the Settings list of days
                                         with no lesson: off on the Schedule (greyed "Holiday"), not on any invoice, and
                                         "Lesson anyway" keeps one lesson. Undo takes the whole range out.
   and a lesson on a date that is in none of the terms (after the first term's first day) is a holiday too: the Schedule
   shows the week as "Holidays"; "Lesson anyway" keeps one lesson (on the month's invoice, as on a closed day). Before the
   first term's first day nothing is judged, so a missing older term never greys lessons that are being taught. */
const stClosedCache = new WeakMap();
function stRanges(studio) {
  return (studio && Array.isArray(studio.closed) ? studio.closed : []).filter(r => r && /^\d{4}-\d{2}-\d{2}$/.test(String(r.from || "")))
    .map(r => ({ ...r, to: /^\d{4}-\d{2}-\d{2}$/.test(String(r.to || "")) && r.to >= r.from ? r.to : r.from })).sort((a, b) => a.from.localeCompare(b.from));
}
// every closed day: the Settings list (public holidays, her own days) and each day of each closed range
function stClosedDays(studio) {
  if (!studio) return [];
  if (typeof studio === "object" && stClosedCache.has(studio)) return stClosedCache.get(studio);
  const out = (studio.holidays || []).slice(), seen = new Set(out);
  stRanges(studio).forEach(r => { for (let d = new Date(r.from + "T12:00:00"), n = 0; ymdLocal(d) <= r.to && n < 400; d.setDate(d.getDate() + 1), n++) { const y = ymdLocal(d); if (!seen.has(y)) { seen.add(y); out.push(y); } } });
  if (typeof studio === "object") stClosedCache.set(studio, out);
  return out;
}
const stRangeAt = (studio, ymd) => stRanges(studio).find(r => ymd >= r.from && ymd <= r.to) || null;
const stTerms = (studio) => Object.values((studio && studio.terms) || {}).filter(t => t && t.start && t.end && t.end >= t.start);
// a date on or after the first term's first day that is in no term (the holidays between terms, and after the last term)
function stOutTerm(studio, ymd) {
  const ts = stTerms(studio); if (!ts.length || !ymd) return false;
  return ymd >= ts.map(t => t.start).sort()[0] && !ts.some(t => ymd >= t.start && ymd <= t.end);
}
// why a lesson is off (the lesson menu's note)
const stOffWhy = (studio, ymd) => { const r = stRangeAt(studio, ymd); if (r) return "Closed" + (r.label ? ": " + r.label : ""); if ((studio && studio.holidays || []).includes(ymd)) return "A closed day (Settings)"; return stOutTerm(studio, ymd) ? "Outside your terms" : ""; };
const stMerge = (m) => ({ ...STUDIO_DEFAULT, ...(m || {}), terms: { ...STUDIO_DEFAULT.terms, ...((m && m.terms) || {}) } });
const stDayCount = (a, b) => Math.round((new Date(b + "T12:00:00") - new Date(a + "T12:00:00")) / 864e5) + 1;
const stShort = (d) => new Date(d + "T12:00:00").toLocaleDateString("en-AU", { weekday: "short", day: "numeric", month: "short" });
// read the saved settings, change them, save; every open view hears it ("pb-studio")
async function stSaveStudio(fn) {
  let m = {};
  try { const { data } = await _supabase.auth.getUser(); m = (data && data.user && data.user.user_metadata && data.user.user_metadata.studio) || {}; } catch (e) {}
  const next = fn({ ...m });
  const { error } = await _supabase.auth.updateUser({ data: { studio: next } });
  if (!error) { try { window.dispatchEvent(new CustomEvent("pb-studio", { detail: next })); } catch (e) {} }
  return error || null;
}
// the studio settings (terms, closed days) for views that do not load them themselves
function useStudioSettings() {
  const [st, setSt] = useState(null);
  useEffect(() => {
    _supabase.auth.getUser().then(({ data }) => { const m = data && data.user && data.user.user_metadata && data.user.user_metadata.studio;
      setSt(stMerge(m)); }, () => setSt(STUDIO_DEFAULT));
    const f = (e) => setSt(stMerge(e.detail));   // Studio F19: a range closed or undone elsewhere
    window.addEventListener("pb-studio", f);
    return () => window.removeEventListener("pb-studio", f);
  }, []);
  return st || STUDIO_DEFAULT;
}
const ST_INK = "#26296b", ST_SOFT = "#6d6f9c";
// the closed ranges, each with Undo (Settings, and under Close days on the Schedule)
function StClosedRanges({ studio, compact }) {
  const [busy, setBusy] = useState(null), [err, setErr] = useState("");
  const list = stRanges(studio);
  const undo = async (r) => { setBusy(r.id); setErr(""); const e = await stSaveStudio(m => ({ ...m, closed: (Array.isArray(m.closed) ? m.closed : []).filter(x => !x || x.id !== r.id) })); setBusy(null); if (e) setErr("Could not save: " + e.message); };
  if (!list.length) return <p className="text-xs mt-2" style={{color:ST_SOFT}} data-testid="cr-none">No closed days yet.</p>;
  return <div className="mt-2" data-testid="cr-list">
    {list.map(r => <div key={r.id || r.from} className="flex flex-wrap items-center gap-x-3 gap-y-1 py-1.5 text-sm" style={{borderTop:"1px solid #ecebf3",color:ST_INK}} data-testid="cr-row">
      <b>{r.label || "Closed"}</b>
      <span style={{color:ST_SOFT}}>{r.from === r.to ? stShort(r.from) : stShort(r.from) + " to " + stShort(r.to)} · {stDayCount(r.from, r.to)} day{r.from === r.to ? "" : "s"}</span>
      <button className="pb-act quiet" style={{marginLeft:"auto"}} disabled={busy === r.id} onClick={() => undo(r)} data-testid="cr-undo">{busy === r.id ? "Undoing…" : "Undo"}</button>
    </div>)}
    {err ? <p className="text-xs" style={{color:"#b8421f"}}>{err}</p> : null}
  </div>;
}
// "Close days" on the Schedule: a first and a last day and a label; every lesson in it is off at once
function StClosePanel({ studio, onClose }) {
  const [from, setFrom] = useState(""), [to, setTo] = useState(""), [label, setLabel] = useState(""), [msg, setMsg] = useState(""), [busy, setBusy] = useState(false);
  const end = to || from, bad = !from || end < from;
  const save = async () => {
    if (bad) return; setBusy(true); setMsg("");
    const r = { id: "cd" + Date.now().toString(36) + Math.random().toString(36).slice(2, 5), from, to: end, label: label.trim().slice(0, 40) };
    const e = await stSaveStudio(m => ({ ...m, closed: (Array.isArray(m.closed) ? m.closed : []).concat([r]) }));
    setBusy(false);
    if (e) { setMsg("Could not save: " + e.message); return; }
    setMsg("Closed: " + (r.label || "these days") + ", " + (r.from === r.to ? stShort(r.from) : stShort(r.from) + " to " + stShort(r.to)) + "."); setFrom(""); setTo(""); setLabel("");
  };
  const lab = { display: "block", fontSize: 11, fontWeight: 700, color: ST_SOFT, marginBottom: 3 };
  const inp = { padding: "6px 8px", fontSize: 13 };
  return <div className="card p-4 mb-3 no-print" data-testid="cd-panel">
    <div className="flex items-center justify-between gap-2 mb-2"><b style={{color:ST_INK}}>Close days</b><button className="pb-act quiet" onClick={onClose} data-testid="cd-close">Done</button></div>
    <p className="text-xs mb-3" style={{color:ST_SOFT}}>Every lesson from the first day to the last is off at once: greyed on the Schedule and not on any invoice. “Lesson anyway” on one lesson still keeps it.</p>
    <div className="flex flex-wrap items-end gap-3">
      <label><span style={lab}>First day</span><input type="date" className="input" style={inp} value={from} onChange={e => setFrom(e.target.value)} data-testid="cd-from"/></label>
      <label><span style={lab}>Last day <span style={{fontWeight:400}}>(blank: one day)</span></span><input type="date" className="input" style={inp} value={to} min={from || undefined} onChange={e => setTo(e.target.value)} data-testid="cd-to"/></label>
      <label style={{flex:"1 1 180px"}}><span style={lab}>Label (optional)</span><input className="input w-full" style={inp} value={label} maxLength={40} placeholder="Christmas break" onChange={e => setLabel(e.target.value)} data-testid="cd-label"/></label>
    </div>
    <div className="flex flex-wrap gap-2 mt-2">{["Christmas break", "Public holiday", "Studio closed"].map(t => <button key={t} type="button" className="pb-act quiet" style={{fontSize:12}} onClick={() => setLabel(t)}>{t}</button>)}</div>
    <div className="flex flex-wrap items-center gap-3 mt-3">
      <button className="btn-primary text-xs py-2 px-4" disabled={bad || busy} style={bad ? {opacity:.5} : null} onClick={save} data-testid="cd-save">{from ? "Close " + stDayCount(from, bad ? from : end) + " day" + (stDayCount(from, bad ? from : end) === 1 ? "" : "s") : "Close these days"}</button>
      {from && end < from ? <span className="text-xs" style={{color:"#b8421f"}}>The last day is before the first.</span> : null}
      {msg ? <span className="text-xs" style={{color: /^Could/.test(msg) ? "#b8421f" : "#2e8a6e"}} data-testid="cd-msg">{msg}</span> : null}
    </div>
    <div className="mt-3"><span style={lab}>Closed days</span><StClosedRanges studio={studio}/></div>
  </div>;
}
// the shown week's bands: a closed range that touches it (with Undo), or "Holidays" when the week is outside every term
function StWeekBands({ studio, dates, lessonDates }) {
  const [busy, setBusy] = useState(null);
  const rs = stRanges(studio).filter(r => dates.some(d => d >= r.from && d <= r.to));
  // the whole week outside every term; or, in a term's first or last week, only the days that have a lesson
  const out0 = dates.filter(d => stOutTerm(studio, d)), out = out0.length === dates.length ? out0 : out0.filter(d => (lessonDates || []).includes(d)), allOut = out.length === dates.length;
  const band = { display: "flex", flexWrap: "wrap", alignItems: "center", gap: "4px 12px", background: "#f0f0f3", borderLeft: "4px solid #b9bacb", borderRadius: 10, padding: "8px 12px", marginBottom: 8, fontSize: 13, color: "#5c5e86" };
  const undo = async (r) => { setBusy(r.id); await stSaveStudio(m => ({ ...m, closed: (Array.isArray(m.closed) ? m.closed : []).filter(x => !x || x.id !== r.id) })); setBusy(null); };
  if (!rs.length && !out.length) return null;
  return <div className="no-print" data-testid="week-bands">
    {rs.map(r => <div key={r.id || r.from} style={band} data-testid="cd-band">
      <b style={{color:ST_INK}}>Closed{r.label ? ": " + r.label : ""}</b>
      <span>{r.from === r.to ? stShort(r.from) : stShort(r.from) + " to " + stShort(r.to)} · lessons off, not on the invoice</span>
      <button className="pb-act quiet" style={{marginLeft:"auto",fontSize:12}} disabled={busy === r.id} onClick={() => undo(r)} data-testid="cd-undo">{busy === r.id ? "Undoing…" : "Undo"}</button>
    </div>)}
    {out.length ? <div style={band} data-testid="hol-band">
      <b style={{color:ST_INK}}>{allOut ? "Holidays" : "Holidays, part of this week"}</b>
      <span>{allOut ? "This week is outside your terms" : out.map(stShort).join(", ") + (out.length === 1 ? " is" : " are") + " outside your terms"}: lessons are off and not on the invoice. Tap a lesson for “Lesson anyway”.</span>
    </div> : null}
  </div>;
}
// Studio F19: "Add a term" under the terms in Settings (Term 4, 2026 and any year)
function StAddTerm({ terms, onAdd }) {
  const y0 = String(new Date().getFullYear());
  const [y, setY] = useState(y0), [n, setN] = useState("4"), [a, setA] = useState(""), [b, setB] = useState("");
  const k = /^\d{4}$/.test(y) ? y + "-T" + n : "", have = !!(k && terms[k]), ok = k && !have && a && b && b >= a;
  const inp = { padding: "5px 8px", fontSize: 12 };
  return <div className="flex flex-wrap items-center gap-2 text-sm mt-2" style={{color:ST_INK}} data-testid="add-term">
    <span style={{width:100,flex:"none",whiteSpace:"nowrap",color:ST_SOFT}}>Add a term</span>
    <select className="input" style={{...inp,width:"auto"}} value={n} onChange={e => setN(e.target.value)} aria-label="Term number" data-testid="at-n">{["1", "2", "3", "4"].map(x => <option key={x} value={x}>Term {x}</option>)}</select>
    <input className="input" style={{...inp,width:72}} inputMode="numeric" maxLength={4} value={y} onChange={e => setY(e.target.value.replace(/\D/g, ""))} aria-label="Year" data-testid="at-y"/>
    <input type="date" className="input" style={{...inp,width:150,flex:"none"}} value={a} onChange={e => setA(e.target.value)} aria-label="New term first day" data-testid="at-a"/>
    <span style={{color:"#9a9cc0"}}>to</span>
    <input type="date" className="input" style={{...inp,width:150,flex:"none"}} value={b} min={a || undefined} onChange={e => setB(e.target.value)} aria-label="New term last day" data-testid="at-b"/>
    <button type="button" className="pb-act" disabled={!ok} style={ok ? null : {opacity:.5}} onClick={() => { if (!ok) return; onAdd(k, { start: a, end: b }); setA(""); setB(""); }} data-testid="at-add">Add</button>
    {have ? <span className="text-xs" style={{color:ST_SOFT}}>{feeTermLabel(k)} is already there: change its days above.</span> : a && b && b < a ? <span className="text-xs" style={{color:"#b8421f"}}>The last day is before the first.</span> : null}
  </div>;
}
// Studio F19: the three parts' buttons
const FEES_TAB_KEY = "pb_fees_tab_v1";
function FeesTabs({ tab, setTab, byMonth }) {
  return <div className="flex flex-wrap gap-2 mb-4" role="tablist" aria-label="Fees and notices" data-testid="fees-tabs" style={{borderBottom:"1.5px solid rgba(38,41,107,.14)",paddingBottom:10}}>
    {[["month", byMonth ? "This month" : "This term"], ["lessons", "Lessons by student"], ["settings", "Settings"]].map(([k, t]) =>
      <button key={k} role="tab" aria-selected={tab === k} className="pb-act" style={tab === k ? {background:ST_INK,color:"#fff",borderColor:ST_INK} : null} onClick={() => setTab(k)} data-testid={"fees-tab-" + k}>{t}</button>)}
  </div>;
}
// Studio F19: the month buttons and the month box (as By month had them), now also on "This month"
function FeeMonthPick({ studio, ym, setYm, label }) {
  const t1 = (Object.values(studio.terms || {}).map(t => t.start).sort()[0] || todayStr()).slice(0, 7);
  const next = (m) => { const d = new Date(m + "-01T12:00:00"); d.setMonth(d.getMonth() + 1); return ymdLocal(d).slice(0, 7); };
  const quick = [t1, next(t1)];
  return (
      <div className="flex flex-wrap items-center gap-2 mb-3">
        <b style={{color:"#26296b",marginRight:6}}>{label}</b>
        {quick.map(m => <button key={m} className="pb-act" aria-pressed={m === ym} style={m === ym ? {background:"#26296b",color:"#fff",borderColor:"#26296b"} : null} onClick={() => setYm(m)} data-testid={"month-" + m}>{feeMonthLabel(m, studio)}</button>)}
        <input type="month" className="input" style={{width:"auto",padding:"5px 8px",fontSize:13}} value={ym} onChange={e => e.target.value && setYm(e.target.value)} aria-label="Any month" data-testid="month-pick"/>
      </div>
  );
}
