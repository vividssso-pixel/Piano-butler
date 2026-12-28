# Studio M1 (her 28 Dec 23:56 "찾아 들어가지 않아도 되게 직관적으로 딱딱 누를수 있게"): the Schedule in three parts.
#   Week       the week calendar (Close days here)
#   New times  the families' times painted on the calendar (fitting times on), the families who asked listed with
#              their answers; tap a free time, then Offer it to the family that can come
#   Requests   lesson change / cancel requests (moved from Today)
# Today keeps a short to-do line: new requests and answers, each a button into its part. Layout only; no data change.
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:80]); s = s.replace(a, b)

COMP = r'''
/* ═══ Studio M1: the Schedule's three parts and Today's to-do line ═══ */
function SchedParts({ part, setPart, counts }) {
  const P = [["week", "Week", "The lesson calendar"], ["times", "New times", "Families' times · offer one"], ["requests", "Requests", "Changes and cancellations"]];
  return (
    <div className="no-print mb-4" role="tablist" aria-label="Schedule" data-testid="sched-parts" style={{display:"grid", gridTemplateColumns:"repeat(3, minmax(0, 1fr))", gap:8}}>
      {P.map(([k, label, sub]) => { const on = part === k, n = counts && counts[k]; return (
        <button key={k} role="tab" aria-selected={on ? "true" : "false"} onClick={() => setPart(k)} data-testid={"sched-part-" + k}
          style={{textAlign:"left", padding:"10px 12px", borderRadius:14, cursor:"pointer", border:"1.5px solid " + (on ? "#26296b" : "rgba(38,41,107,0.18)"), background: on ? "#26296b" : "#fff", color: on ? "#fff" : "#26296b", minWidth:0}}>
          <span style={{display:"flex", alignItems:"center", gap:6, fontWeight:800, fontSize:14.5}}>{label}
            {n ? <span data-testid={"sched-count-" + k} style={{fontSize:11, fontWeight:800, borderRadius:99, padding:"1px 7px", background:"#e4572e", color:"#fff"}}>{n}</span> : null}</span>
          <span className="sched-sub" style={{display:"block", fontSize:11.5, opacity: on ? 0.85 : 0.7, marginTop:2, whiteSpace:"nowrap", overflow:"hidden", textOverflow:"ellipsis"}}>{sub}</span>
        </button>); })}
    </div>
  );
}
// new requests and answers to new times, counted for the to-do line and the badges
function useStudioTodo(userId, tick) {
  const [c, setC] = React.useState({ requests: 0, times: 0 });
  React.useEffect(() => {
    let off = false;
    const run = async () => {
      let r = 0, t = 0;
      try { const a = await _supabase.from("lesson_requests").select("id,status").eq("teacher_id", userId).limit(200); if (!a.error) r = (a.data || []).filter(x => x.status !== "done").length; } catch (e) {}
      try { const b = await _supabase.from("time_offers").select("id,status,done").in("status", ["yes", "no"]).eq("done", false).limit(200); if (!b.error) t = (b.data || []).length; } catch (e) {}
      if (!off) setC({ requests: r, times: t });
    };
    if (userId) run();
    const f = () => userId && run(); window.addEventListener("focus", f);
    return () => { off = true; window.removeEventListener("focus", f); };
  }, [userId, tick]);
  return c;
}
function TodayTodo({ counts, onGo }) {
  if (!counts.requests && !counts.times) return null;
  const b = (n, label, k) => n ? (
    <button onClick={() => onGo(k)} data-testid={"todo-" + k} className="pb-act" style={{display:"inline-flex", alignItems:"center", gap:8, padding:"8px 14px", fontSize:13.5}}>
      <span style={{fontSize:12, fontWeight:800, borderRadius:99, padding:"1px 8px", background:"#e4572e", color:"#fff"}}>{n}</span>{label} ›</button>) : null;
  return (
    <div className="card p-4 mb-6 flex flex-wrap items-center gap-2" data-testid="today-todo">
      <b style={{color:"#26296b", fontSize:14, marginRight:4}}>To do</b>
      {b(counts.requests, counts.requests === 1 ? "lesson change request" : "lesson change requests", "requests")}
      {b(counts.times, counts.times === 1 ? "answer to a new time" : "answers to new times", "times")}
    </div>
  );
}
</script>
<script type="text/babel">
'''
i = s.index('</script>\n<script type="text/babel">', s.index('<script type="text/babel">'))
s = s[:i] + COMP.lstrip('\n')[:-len('</script>\n<script type="text/babel">\n')] + s[i:]

# App state
rep('''  const [tab,      setTab]      = useState("today");''',
    '''  const [tab,      setTab]      = useState("today");
  const [schedPart, setSchedPart] = useState("week");   // Studio M1
  const [todoTick, setTodoTick] = useState(0);''')
# Today: the to-do line in place of the two lists
i = s.index('''        {tab==="today" && <OffersInbox''')
j = s.index('''        {tab==="today" && (''', s.index('<RequestsInbox userId={userId}', i))
reqblock = s[s.index('''        {tab==="today" && (''', i):j]
assert '<RequestsInbox' in reqblock
s = s[:i] + '''        {tab==="today" && <TodayTodo counts={todo} onGo={(k) => { setSchedPart(k); setTab("schedule"); }}/>}
''' + s[j:]
req = reqblock.replace('{tab==="today" && (', '{tab==="schedule" && schedPart==="requests" && (', 1)
# Schedule: parts bar, then the part
rep('''        {/* Schedule tab */}
        {tab==="schedule" && (
          <ScheduleView''', '''        {/* Schedule tab: Week / New times / Requests (Studio M1) */}
        {tab==="schedule" && <SchedParts part={schedPart} setPart={(k) => { setSchedPart(k); setTodoTick(x => x + 1); }} counts={todo}/>}
        {tab==="schedule" && schedPart==="times" && <OffersInbox students={students} onOpen={s=>{setSelected(s);setView("detail");setTab("students");}} onChange={() => setTodoTick(x => x + 1)}/>}
''' + req + '''        {tab==="schedule" && schedPart!=="requests" && (
          <ScheduleView key={schedPart} mode={schedPart}''')
# the counts hook in App, next to the tab state's users
rep('''  const [userId,   setUserId]   = useState(null);''', '''  const [userId,   setUserId]   = useState(null);
  const todo = useStudioTodo(userId, todoTick + (tab === "today" ? 1000 : 0));   // Studio M1''')
# ScheduleView: mode
rep('''function ScheduleView({ students, logs, overrides, onLog, onAbsence, onSelect, onAdd, onSaveOverride, onDeleteOverride, onPermanentReschedule, onCreateSlot, onDeleteSlot, onCreateNewStudent, onDeleteStudent, onPatch, onSetLength }) {''',
    '''function ScheduleView({ mode, students, logs, overrides, onLog, onAbsence, onSelect, onAdd, onSaveOverride, onDeleteOverride, onPermanentReschedule, onCreateSlot, onDeleteSlot, onCreateNewStudent, onDeleteStudent, onPatch, onSetLength }) {''')
rep('''  const [fitIds, setFitIds] = React.useState(null);   // Studio F12: fitting times (null = off; else the chosen students' ids)''',
    '''  const fitDefault = () => students.filter(s => !s.test && (!s.lessonDay || s.notConfirmed || (s.avail && s.avail.from === "family")) && fitHas(s)).sort((a, b) => (a.lessonDay ? 1 : 0) - (b.lessonDay ? 1 : 0) || a.name.localeCompare(b.name)).map(s => s.id);
  const [fitIds, setFitIds] = React.useState(() => mode === "times" ? fitDefault() : null);   // Studio F12 (M1: on in New times)''')
rep('''      <div style={{display:"flex", justifyContent:"flex-end", flexWrap:"wrap", gap:8, marginBottom:10}} className="no-print">
        <button className="pb-act" data-testid="cd-toggle"''', '''      {mode === "times" ? (
        <p className="no-print" data-testid="times-steps" style={{fontSize:13.5, color:"#26296b", margin:"0 0 10px", fontWeight:600}}>1 Choose the families below · 2 Tap a free time on the calendar · 3 Offer it to a family who can come. They answer Yes or No on their page.</p>
      ) : null}
      <div style={{display: mode === "times" ? "none" : "flex", justifyContent:"flex-end", flexWrap:"wrap", gap:8, marginBottom:10}} className="no-print">
        <button className="pb-act" data-testid="cd-toggle"''')
rep('''        <button className="pb-act" data-testid="fit-toggle" aria-pressed={fitOn ? "true" : "false"}''',
    '''        <button className="pb-act" data-testid="fit-toggle" aria-pressed={fitOn ? "true" : "false"} hidden={mode === "week"}''')
# FitPick: Offer per row
rep('''function FitPick({ pick, students, byDay, onClose, onOpenStudent, onAddHere }) {
  if (!pick) return null;''', '''function FitPick({ pick, students, byDay, onClose, onOpenStudent, onAddHere }) {
  const [offerFor, setOfferFor] = React.useState(null), [ofFrom, setOfFrom] = React.useState(""), [ofMsg, setOfMsg] = React.useState(""), [ofBusy, setOfBusy] = React.useState(false);
  const studio = useStudioSettings();
  React.useEffect(() => { setOfferFor(null); setOfMsg(""); }, [pick]);
  if (!pick) return null;
  const nextTerm = () => { const t = Object.values((studio && studio.terms) || {}).map(x => x && x.start).filter(x => /^\\d{4}-\\d{2}-\\d{2}$/.test(x || "") && x > todayStr()).sort(); return t[0] || ""; };
  const startOffer = (s) => { setOfferFor(s); setOfMsg(""); setOfFrom((s.avail && s.avail.wantFrom) || nextTerm()); };
  const sendOffer = async (r) => {
    if (!/^\\d{4}-\\d{2}-\\d{2}$/.test(ofFrom)) { setOfMsg("Choose the date it starts."); return; }
    setOfBusy(true); setOfMsg("");
    const { error } = await _supabase.from("time_offers").insert({ student_id: r.s.id, day: pick.day, time: pick.time, minutes: r.dur, from_date: ofFrom, note: null });
    setOfBusy(false);
    setOfMsg(error ? "Could not send: " + error.message : "Offered. " + firstNameOf(r.s.name) + "'s family will see it on their lesson page.");
    if (!error) setOfferFor(null);
  };''')
rep('''            <button className="pb-act" style={{padding:"3px 10px", fontSize:12}} onClick={() => onOpenStudent(r.s)}>Open</button>
          </div>
        )) : <p''', '''            {!r.clash.length ? <button className="pb-act" style={{padding:"3px 10px", fontSize:12, background:"#26296b", color:"#fff", borderColor:"#26296b"}} onClick={() => startOffer(r.s)} data-testid="fit-pick-offer">Offer</button> : null}
            <button className="pb-act" style={{padding:"3px 10px", fontSize:12}} onClick={() => onOpenStudent(r.s)}>Open</button>
            {offerFor && offerFor.id === r.s.id ? (
              <div style={{flexBasis:"100%", display:"flex", flexWrap:"wrap", alignItems:"center", gap:6, padding:"6px 0 2px", fontSize:12.5, color:"#4a4d86"}} data-testid="fit-pick-offer-form">
                <span>{pick.day}s {fmtTime(pick.time)} · {r.dur} min, from</span>
                <input type="date" value={ofFrom} onChange={e => setOfFrom(e.target.value)} aria-label="Starts on" data-testid="fit-pick-offer-from" style={{fontSize:12.5, padding:"3px 6px", borderRadius:8, border:"1px solid rgba(38,41,107,0.25)"}}/>
                <button className="btn-primary text-xs py-1.5 px-3" disabled={ofBusy} onClick={() => sendOffer(r)} data-testid="fit-pick-offer-send">{ofBusy ? "Sending…" : "Send offer"}</button>
              </div>) : null}
          </div>
        )) : <p''')
rep('''          <div key={r.s.id} data-testid="fit-pick-row" data-student={r.s.id} data-rank={r.rank} data-clash={r.clash.length ? "1" : "0"}
            style={{display:"flex", alignItems:"center", gap:8,''', '''          <div key={r.s.id} data-testid="fit-pick-row" data-student={r.s.id} data-rank={r.rank} data-clash={r.clash.length ? "1" : "0"}
            style={{display:"flex", flexWrap:"wrap", alignItems:"center", gap:8,''')
rep('''        <div style={{display:"flex", gap:8, marginTop:10}}>
          <button className="pb-act" style={{fontSize:12.5}} onClick={() => onAddHere(pick)} data-testid="fit-pick-add">Add a lesson here</button>''',
    '''        {ofMsg ? <p data-testid="fit-pick-msg" style={{fontSize:12.5, margin:"8px 0 0", color: /^Offered/.test(ofMsg) ? "#2e8a6e" : "#b8421f"}}>{ofMsg}</p> : null}
        <div style={{display:"flex", gap:8, marginTop:10}}>
          <button className="pb-act" style={{fontSize:12.5}} onClick={() => onAddHere(pick)} data-testid="fit-pick-add">Add a lesson here</button>''')
# FitPanel rows: the family's wanted date and their offers
rep('''                {note ? <div style={{fontStyle:"italic"}}>{note}</div> : null}
              </div>
              <button className="pb-act" style={{padding:"3px 10px", fontSize:12}} onClick={() => onEdit(s)} data-testid="fit-edit">Edit times</button>''',
    '''                {s.avail && s.avail.wantFrom ? <span style={{fontWeight:600, color:"#26296b"}}> · from {fmtShort(s.avail.wantFrom)}</span> : null}
                {note ? <div style={{fontStyle:"italic"}}>{note}</div> : null}
                <TimeOffers student={s} listOnly/>
              </div>
              <button className="pb-act" style={{padding:"3px 10px", fontSize:12}} onClick={() => onEdit(s)} data-testid="fit-edit">Edit times</button>''')
# TimeOffers listOnly; OffersInbox onChange
rep('''function TimeOffers({ student }) {''', '''function TimeOffers({ student, listOnly }) {''')
rep('''      {!open ? <button onClick={start}''', '''      {listOnly ? null : !open ? <button onClick={start}''')
rep('''function OffersInbox({ students, onOpen }) {''', '''function OffersInbox({ students, onOpen, onChange }) {''')
rep('''  const done = async (o) => { await _supabase.from("time_offers").update({ done: true }).eq("id", o.id); load(); };''',
    '''  const done = async (o) => { await _supabase.from("time_offers").update({ done: true }).eq("id", o.id); load(); if (onChange) onChange(); };''')
open(dst, 'w', encoding='utf-8').write(s); print('ok')
s = open(dst, encoding='utf-8').read()
i = s.index('</style>')
s = s[:i] + '@media (max-width: 480px) { .sched-sub { display: none !important; } [data-testid=sched-parts] button { padding: 10px 8px !important; } [data-testid=sched-parts] button > span:first-child { font-size: 13.5px !important; white-space: nowrap; } }\n' + s[i:]
open(dst, 'w', encoding='utf-8').write(s); print('ok css')
