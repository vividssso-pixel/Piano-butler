#!/usr/bin/env python3
"""Studio M9 (her 30 Dec 16:13-16:14):
 A. 'Stopped lessons': keep a student's record instead of deleting (last lesson day, note), out of every
    working list, no lesson counted after the last day, the family link paused; 'Start lessons again'.
 B. Confirm's calendar: drag a lesson to a new day and time (5-minute steps), like Google Calendar;
    it moves the regular time from the term's first week, then 'let the family know'. Exact-once replacements."""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit("expected %d, found %d: %r" % (count, n, old[:90]))
    s = s.replace(old, new)

# ───────────── A. Stopped lessons ─────────────
rep('''function feeLessonDates(s, term, holidays) {''',
    '''// Studio M9 (her 30 Dec 16:13): a student who stopped keeps the record; no lesson counts after their last day
const leftAfter = (s, ymd) => !!(s && ((s.left && (!s.endDate || ymd > s.endDate)) || (Array.isArray(s.breaks) && s.breaks.some(b => b && b.from && b.to && ymd >= b.from && ymd <= b.to))));
const cfToday = () => ymdLocal(new Date());
function feeLessonDates(s, term, holidays) {''')
rep('''    if ((holidays || []).includes(ymd)) continue;
    const hit1 = s.lessonDay === dn, hit2 = twice && s.lessonDay2 === dn;''',
    '''    if ((holidays || []).includes(ymd)) continue;
    if (leftAfter(s, ymd)) continue;   // Studio M9
    const hit1 = s.lessonDay === dn, hit2 = twice && s.lessonDay2 === dn;''', 2)
rep('''    if (s.startDate && regYmd < s.startDate) continue;''',
    '''    if (s.startDate && regYmd < s.startDate) continue;
    if (leftAfter(s, regYmd)) continue;   // Studio M9''')
rep('''  const list = students.filter(s => !s.paused);
  const rows = list.map(s => ({ s, c: byMonth ? feeCalcMonth(s, cur, studio, overrides) : feeCalc(s, cur, studio, logs) }));''',
    '''  const list = students.filter(s => !s.paused && !leftAfter(s, byMonth ? cur + "-01" : ((studio.terms[cur] || {}).start || "")));   // Studio M9
  const rows = list.map(s => ({ s, c: byMonth ? feeCalcMonth(s, cur, studio, overrides) : feeCalc(s, cur, studio, logs) }));''')
rep('''  const rows = students.filter(s => !s.paused && !s.test).map(s => ({ s, c: feeCalc(s, cur, studio, logs) }));''',
    '''  const rows = students.filter(s => !s.paused && !s.test && !leftAfter(s, term.start)).map(s => ({ s, c: feeCalc(s, cur, studio, logs) }));''')
rep('''const sxAdds = (s) => (sxOf(s).add || []).filter(a => a && a.date && a.time);''', '''const sxAdds = (s) => (sxOf(s).add || []).filter(a => a && a.date && a.time && !leftAfter(s, a.date));   // Studio M9: none after the last lesson''')
rep('''function FeesByMonth({ students, studio, overrides, ym, setYm }) {
  const real = students.filter(s => !s.test);''',
    '''function FeesByMonth({ students, studio, overrides, ym, setYm }) {
  const real = students.filter(s => !s.test && !leftAfter(s, ym + "-01"));   // Studio M9''')

# the App: working views get the current students only
rep('''        {tab==="today" && <StudioOffice students={students} logs={logs}''', '''        {tab==="today" && <StudioOffice students={current} logs={logs}''')
rep('''          <TodayView
            students={students}''', '''          <TodayView
            students={current}''')
rep('''          <ScheduleView key={schedPart + ":" + weekJump} mode={schedPart}
            students={students}''', '''          <ScheduleView key={schedPart + ":" + weekJump} mode={schedPart}
            students={current}''')
rep('''{tab==="families" && <FamiliesView students={students}/>}''', '''{tab==="families" && <FamiliesView students={current}/>}''')
rep('''<ConfirmView students={students} overrides={overrides} onPatch={patchStudent}/>''',
    '''<ConfirmView students={current} overrides={overrides} onPatch={patchStudent}
          onMove={(s, idx, day, time, fromWeek) => saveOverride({ studentId: s.id, slotIdx: idx, day, time, fromWeek })}
          onUnmove={async (s, idx, fromWeek) => { const key = "from/" + fromWeek + "/" + s.id + "/" + idx, ex = overrides[key]; if (!ex || !ex.id) return true;
            const { error } = await _supabase.from("lesson_overrides").delete().eq("id", ex.id); if (error) return false;
            setOverrides(prev => { const n = { ...prev }; delete n[key]; return n; }); return true; }}/>''')
rep('''if (error) { alert("Could not save override: " + error.message); return; }''', '''if (error) { alert("Could not save override: " + error.message); return false; }''', 4)   # Studio M9: Confirm needs to know
rep('''<OffersInbox students={students}''', '''<OffersInbox students={current}''')
m = re.search(r'\{\(tab==="today" \|\| \(tab==="students" && view==="list"\)\) && <NameChips students=\{students\}', s)
if not m: sys.exit("NameChips not found")
s = s.replace(m.group(0), m.group(0).replace("students={students}", "students={current}"))
rep('''  const filtered = useMemo(()=>{
    const q = search.toLowerCase();
    let list = students.filter(s => {
      if (!showPaused && s.paused) return false;''',
    '''  const current = useMemo(() => students.filter(s => !(s.left && leftAfter(s, cfToday()))), [students]);   // a last day still ahead: they stay until then   // Studio M9: stopped students keep their record, out of the working lists
  const [showLeft, setShowLeft] = useState(false);
  const filtered = useMemo(()=>{
    const q = search.toLowerCase();
    let list = students.filter(s => {
      if (!showLeft && s.left && leftAfter(s, cfToday())) return false;
      if (!showPaused && s.paused) return false;''')
rep('''      return matchSearch && matchGrade && matchTrack;
    });''', '''      return matchSearch && matchGrade && matchTrack;
    });''')
rep('''  },[students, search, filterGrade, filterTrack, sortBy, logs]);''', '''  },[students, search, filterGrade, filterTrack, sortBy, logs, showPaused, showLeft]);''')
rep('''                {/* Show paused toggle */}''', '''                {students.some(s=>s.left && leftAfter(s, cfToday())) && (
                  <button onClick={()=>setShowLeft(p=>!p)} data-testid="show-left"
                    style={{fontSize:"11px",fontWeight:700,padding:"3px 10px",borderRadius:"99px",cursor:"pointer",border:"1px solid",
                      background:showLeft?"#ecebf5":"white", color:showLeft?"#26296b":"#7a7ca6", borderColor:showLeft?"#b8b9d9":"#e9e2d2"}}>
                    {students.filter(s=>s.left && leftAfter(s, cfToday())).length} stopped
                  </button>
                )}
                {/* Show paused toggle */}''')
rep('''{filtered.filter(s => s.lessonDay || s.test || s.paused).map(s=>(''', '''{filtered.filter(s => s.lessonDay || s.test || s.paused || s.left).map(s=>(''')
rep('''{(() => { const waiting = filtered.filter(s => !s.lessonDay && !s.test && !s.paused); return''', '''{(() => { const waiting = filtered.filter(s => !s.lessonDay && !s.test && !s.paused && !s.left); return''')
rep('''  const urgent = students.filter(s=>isExamStudent(s)''', '''  const urgent = current.filter(s=>isExamStudent(s)''')
# the card
rep('''      style={student.paused ? {opacity:0.55, filter:"grayscale(40%)"} : {}}
      onClick={()=>onSelect(student)}>''', '''      style={student.paused || (student.left && leftAfter(student, cfToday())) ? {opacity:0.55, filter:"grayscale(40%)"} : {}}
      onClick={()=>onSelect(student)}>''')
rep('''              {student.paused && <span style={pillS("#ecebf5","#4a4d86")}>Paused</span>}
              {!student.paused && !student.test && nextLessonDays !== null''', '''              {student.left && <span style={pillS("#ecebf5","#4a4d86")} data-testid="card-left">{student.endDate && student.endDate >= cfToday() ? "Stops after " + fmtShort(student.endDate) : "Stopped" + (student.endDate ? " · last lesson " + fmtShort(student.endDate) : "")}</span>}
              {student.paused && !student.left && <span style={pillS("#ecebf5","#4a4d86")}>Paused</span>}
              {!student.paused && !(student.left && leftAfter(student, cfToday())) && !student.test && nextLessonDays !== null''')
# the student page: banner, pills, the button
rep('''              {student.paused && <span style={pillS("#ecebf5","#4a4d86")}>Paused{student.pauseUntil ? " until " + fmtShort(student.pauseUntil) : ""}</span>}
              {!student.paused && (() => {''', '''              {student.paused && <span style={pillS("#ecebf5","#4a4d86")}>Paused{student.pauseUntil ? " until " + fmtShort(student.pauseUntil) : ""}</span>}
              {!student.paused && !(student.left && leftAfter(student, cfToday())) && (() => {''')
rep('''            <TimeOffers student={student} listOnly={!student.lessonDay}/>''', '''            {student.left ? <LeftBanner student={student} logs={logs} onPatch={onPatch}/> : null}
            <TimeOffers student={student} listOnly={!student.lessonDay}/>''')
rep('''              {student.paused ? <button onClick={()=>onResume(student)} className="btn-ghost text-xs py-1.5 px-3 font-semibold">Resume lessons</button>
                : <button onClick={()=>onPause(student)} className="btn-ghost text-xs py-1.5 px-3 font-semibold">Pause lessons</button>}
            </div>''', '''              {student.paused ? <button onClick={()=>onResume(student)} className="btn-ghost text-xs py-1.5 px-3 font-semibold">Resume lessons</button>
                : <button onClick={()=>onPause(student)} className="btn-ghost text-xs py-1.5 px-3 font-semibold">Pause lessons</button>}
            </div>
            {onPatch && !student.left ? <StopLessons student={student} logs={logs} onPatch={onPatch}/> : null}''')
rep('''<p className="text-xs text-slate-500">Delete this student and all their lesson logs. It cannot be undone.</p>''',
    '''<p className="text-xs text-slate-500">Delete this student and all their lesson logs. It cannot be undone.{!student.left ? <b> To keep their record, use Stopped lessons above.</b> : null}</p>''')

COMP_A = r'''
/* ═══ Studio M9 (her 30 Dec 16:13): stopped lessons keep the record ═══
   extra: left, endDate (their last lesson day), leftNote, leftAt, linkPausedByStop; breaks [{from, to}] after a restart.
   Until endDate they stay everywhere; after it they leave Today, the Schedule, Families and Confirm and no lesson
   after it is billed (one-offs too). The parents' link is paused when the last day has passed (or when she taps it). */
async function pbLinkActive(studentId, on) {
  const { error } = await _supabase.from("student_links").update({ active: on }).eq("student_id", studentId);
  return !error;
}
function StopLessons({ student, logs, onPatch }) {
  const mine = (logs || []).filter(l => String(l.studentId) === String(student.id)).map(l => l.date).sort();
  const today = cfToday();
  const [open, setOpen] = React.useState(false), [d, setD] = React.useState(mine.length ? mine[mine.length - 1] : today), [note, setNote] = React.useState("");
  const [busy, setBusy] = React.useState(false), [err, setErr] = React.useState("");
  const save = async () => {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(d)) { setErr("Pick the last lesson day."); return; }
    setBusy(true); setErr("");
    const pause = d <= today, paused = pause ? await pbLinkActive(student.id, false) : false;
    await onPatch(student, { left: true, endDate: d, leftNote: note.trim().slice(0, 300), leftAt: today, linkPausedByStop: paused });
    setBusy(false); setOpen(false);
  };
  if (!open) return <div className="mb-3"><button className="btn-ghost text-xs py-1.5 px-3 font-semibold" onClick={() => setOpen(true)} data-testid="stop-open">Stopped lessons (keep the record)</button></div>;
  return (
    <div className="card p-4 mb-3" data-testid="stop-form" style={{background:"#fbfaf6"}}>
      <p className="text-sm font-bold" style={{color:"#26296b"}}>{firstNameOf(student.name)} stops lessons</p>
      <p className="text-xs mt-1" style={{color:"#6d6f9c"}}>Their lesson record stays. After the last lesson they leave Today, the Schedule, Families and Confirm, nothing after it goes on an invoice, and their parents' link is paused. You can start them again later.</p>
      <label className="block text-xs font-bold mt-3" style={{color:"#4a4d86"}}>Last lesson</label>
      <input type="date" className="input mt-1" value={d} onChange={e => setD(e.target.value)} data-testid="stop-date" style={{maxWidth:200}}/>
      <label className="block text-xs font-bold mt-3" style={{color:"#4a4d86"}}>Note (optional)</label>
      <input className="input mt-1" value={note} onChange={e => setNote(e.target.value)} placeholder="For example: moved to another city" data-testid="stop-note"/>
      {err ? <p className="text-xs mt-2" style={{color:"#b8421f"}}>{err}</p> : null}
      <div className="flex gap-2 mt-3">
        <button className="pb-act primary" disabled={busy} onClick={save} data-testid="stop-save">Save: stops lessons</button>
        <button className="pb-act quiet" onClick={() => setOpen(false)}>Cancel</button>
      </div>
    </div>);
}
const cfDayShift = (ymd, n) => { const d = new Date(ymd + "T12:00:00"); d.setDate(d.getDate() + n); return ymdLocal(d); };
function LeftBanner({ student, logs, onPatch }) {
  const today = cfToday(), ahead = student.endDate && student.endDate >= today;
  const n = (logs || []).filter(l => String(l.studentId) === String(student.id) && l.type !== "absent" && l.type !== "cancelled").length;
  const [busy, setBusy] = React.useState(false), [msg, setMsg] = React.useState(""), [back, setBack] = React.useState(null);
  const yr = (d) => fmtShort(d) + " " + d.slice(0, 4);
  const pauseNow = async () => { setBusy(true); const ok = await pbLinkActive(student.id, false); if (ok) await onPatch(student, { linkPausedByStop: true }); setMsg(ok ? "Their link is paused." : "Could not pause the link. Try again."); setBusy(false); };
  const restart = async () => {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(back || "")) { setMsg("Pick the first lesson back."); return; }
    setBusy(true); setMsg("");
    if (student.linkPausedByStop && !(await pbLinkActive(student.id, true))) { setMsg("Could not switch their link back on. Try again."); setBusy(false); return; }
    const gap = student.endDate && back > cfDayShift(student.endDate, 1) ? [{ from: cfDayShift(student.endDate, 1), to: cfDayShift(back, -1) }] : [];
    await onPatch(student, { left: false, endDate: "", leftNote: "", leftAt: "", linkPausedByStop: false, lastStopped: student.endDate || "", breaks: (Array.isArray(student.breaks) ? student.breaks : []).concat(gap) });
    setBusy(false);
  };
  return (
    <div className="card p-4 mt-2 mb-2" data-testid="left-banner" style={{background:"#f2f2f8", border:"1px solid #dcdcec"}}>
      <p className="text-sm" style={{color:"#26296b"}}><b>{ahead ? "Stops lessons" : "Stopped lessons"}</b>{student.endDate ? " · last lesson " + yr(student.endDate) : ""}</p>
      <p className="text-xs mt-1" style={{color:"#4a4d86"}} data-testid="left-span">{student.startDate ? "With you from " + yr(student.startDate) + (student.endDate ? " to " + yr(student.endDate) : "") + " · " : ""}{n} lesson{n === 1 ? "" : "s"} logged{student.leftNote ? " · " + student.leftNote : ""}</p>
      {ahead ? <p className="text-xs mt-1" style={{color:"#6d6f9c"}}>Lessons go on until then, and their parents' link stays on.</p> : null}
      <div className="flex flex-wrap gap-2 mt-2" style={{alignItems:"center"}}>
        {ahead && !student.linkPausedByStop ? <button className="pb-act" disabled={busy} onClick={pauseNow} data-testid="left-pause-link">Pause their link now</button> : null}
        {back === null ? <button className="pb-act" disabled={busy} onClick={() => setBack(today)} data-testid="left-back">Start lessons again</button> : <>
          <span className="text-xs font-bold" style={{color:"#4a4d86"}}>First lesson back</span>
          <input type="date" className="input" value={back} onChange={e => setBack(e.target.value)} data-testid="left-back-date" style={{maxWidth:170}}/>
          <button className="pb-act primary" disabled={busy} onClick={restart} data-testid="left-back-save">Start again</button>
          <button className="pb-act quiet" onClick={() => setBack(null)}>Cancel</button></>}
      </div>
      {msg ? <p className="text-xs mt-2" style={{color: /Could not|Pick/.test(msg) ? "#b8421f" : "#2e8a6e"}}>{msg}</p> : null}
    </div>);
}
'''

# ───────────── B. drag in Confirm's calendar ─────────────
a = s.index("function CfCalendar(")
b = s.index("function ConfirmView(")
CAL = r'''function CfCalendar({ items, pick, onPick, onDrop, ghost }) {
  const days = CF_DAYS;   // every day, so a lesson can be dragged to an empty one
  const gridRef = React.useRef(null), bodyRef = React.useRef(null), dragRef = React.useRef(null);
  const [drag, setDrag] = React.useState(null);
  if (!items.length) return <div className="card p-5 mb-4"><p className="text-sm" style={{color:"#6d6f9c"}}>No lesson times yet.</p></div>;
  const start = Math.max(0, Math.floor(Math.min(...items.map(i => i.m)) / 60) * 60 - 60), end = Math.min(24 * 60, Math.ceil(Math.max(...items.map(i => i.m + i.dur)) / 60) * 60 + 60);
  const PX = 1.3, H = (end - start) * PX;
  const at = drag || ghost;   // the dragged lesson's place while dragging, then while she decides
  const shown = items.map(it => at && at.key === it.key ? { ...it, day: at.day, m: at.m, moving: true } : it);
  const placed = [];
  days.forEach(d => {   // side by side when two lessons overlap
    const list = shown.filter(i => i.day === d).sort((x, y) => x.m - y.m || x.name.localeCompare(y.name));
    let group = [], gEnd = -1;
    const flush = () => { const lanes = []; group.forEach(it => { let k = lanes.findIndex(e => e <= it.m); if (k < 0) { k = lanes.length; lanes.push(0); } lanes[k] = it.m + it.dur; it.lane = k; }); group.forEach(it => { it.lanes = lanes.length; placed.push(it); }); group = []; };
    list.forEach(it => { if (group.length && it.m >= gEnd) flush(); group.push({ ...it }); gEnd = Math.max(gEnd, it.m + it.dur); });
    flush();
  });
  const hours = []; for (let h = start; h < end; h += 60) hours.push(h);
  const where = (e, st) => {
    const g = gridRef.current.getBoundingClientRect(), top = bodyRef.current.getBoundingClientRect().top;
    const colW = (g.width - 44) / 7, ci = Math.max(0, Math.min(6, Math.floor((e.clientX - g.left - 44) / colW)));
    let m = start + (e.clientY - top - st.grabY) / PX;
    m = Math.max(start, Math.min(end - st.dur, Math.round(m / 5) * 5));
    return { key: st.key, day: days[ci], m };
  };
  const down = (e, it) => {
    if (e.button || e.pointerType === "touch") return;   // a finger scrolls the page and taps; drag with a mouse or trackpad
    e.preventDefault();
    const r = e.currentTarget.getBoundingClientRect();
    const st = { key: it.key, it, x0: e.clientX, y0: e.clientY, grabY: e.clientY - r.top, dur: it.dur, moved: false };
    dragRef.current = st;
    // on the window: the block moves into another day's column while dragging, so its own events stop
    const mv = (ev) => { if (!st.moved && Math.hypot(ev.clientX - st.x0, ev.clientY - st.y0) < 6) return; st.moved = true; setDrag(where(ev, st)); };
    const stop = () => { window.removeEventListener("pointermove", mv); window.removeEventListener("pointerup", upw); window.removeEventListener("pointercancel", cancel); window.removeEventListener("keydown", esc); dragRef.current = null; };
    const cancel = () => { stop(); setDrag(null); };
    const esc = (ev) => { if (ev.key === "Escape") cancel(); };
    const upw = (ev) => {
      stop();
      if (!st.moved) { onPick(pick === it.sid ? null : it.sid); setDrag(null); return; }
      const g = gridRef.current && gridRef.current.getBoundingClientRect();
      if (!g || ev.clientX < g.left || ev.clientX > g.right || ev.clientY < g.top || ev.clientY > g.bottom) { setDrag(null); return; }   // let go outside the calendar: nothing moves
      const w = where(ev, st); setDrag(null);
      if (w.day !== it.day || w.m !== it.m) onDrop(it, w.day, w.m); else onPick(it.sid);
    };
    window.addEventListener("pointermove", mv); window.addEventListener("pointerup", upw); window.addEventListener("pointercancel", cancel); window.addEventListener("keydown", esc);
  };
  const tap = (e, it) => { if (e.pointerType === "touch") onPick(pick === it.sid ? null : it.sid); };
  return (
    <div className="card mb-4" data-testid="cf-cal" style={{padding:"12px 8px 12px 4px", overflowX:"auto"}}>
      <div ref={gridRef} style={{display:"grid", gridTemplateColumns:"44px repeat(7, minmax(96px, 1fr))", minWidth: 44 + 7 * 96}}>
        <div/>
        {days.map(d => <div key={d} style={{textAlign:"center", fontWeight:800, fontSize:13, color:"#26296b", paddingBottom:6}}>{d.slice(0, 3)}</div>)}
        <div ref={bodyRef} style={{position:"relative", height:H}}>
          {hours.map(h => <div key={h} style={{position:"absolute", top:(h - start) * PX - 6, right:6, fontSize:10.5, color:"#9a9cc0"}}>{l2Clock(fitHHMM(h)).replace(" ", "")}</div>)}
        </div>
        {days.map(d => (
          <div key={d} data-day={d} style={{position:"relative", height:H, borderLeft:"1px solid #ecebf3"}}>
            {hours.map(h => <div key={h} style={{position:"absolute", left:0, right:0, top:(h - start) * PX, borderTop:"1px solid #f2f2f8"}}/>)}
            {placed.filter(it => it.day === d).map(it => { const [bg, bd, fg] = CF_STYLE[it.g] || CF_STYLE.check, h = Math.max(it.dur * PX - 2, 22), on = pick === it.sid; return (
              <button key={it.key} onPointerDown={e => down(e, it)} onPointerUp={e => tap(e, it)} onKeyDown={e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); onPick(pick === it.sid ? null : it.sid); } }}
                data-testid="cf-cal-block" data-student={it.sid} data-group={it.g} data-moving={it.moving ? "1" : "0"} title={it.name + " · " + l2Clock(fitHHMM(it.m)) + " · drag to move"}
                style={{position:"absolute", top:(it.m - start) * PX + 1, height:h, left:"calc(" + (it.lane * 100 / it.lanes) + "% + 2px)", width:"calc(" + (100 / it.lanes) + "% - 4px)",
                  background:bg, border: it.moving ? "2px dashed #e4572e" : bd, color:fg, borderRadius:7, padding:"2px 5px", textAlign:"left", overflow:"hidden", cursor: drag ? "grabbing" : "grab", lineHeight:1.15,
                  boxShadow: it.moving ? "0 6px 18px rgba(38,41,107,0.25)" : on ? "0 0 0 2.5px #e4572e" : "none", zIndex: it.moving ? 4 : on ? 2 : 1, touchAction:"manipulation", userSelect:"none"}}>
                <b style={{fontSize:12, display:"block", whiteSpace:"nowrap", overflow:"hidden", textOverflow:"ellipsis"}}>{it.name}</b>
                {h >= 34 || it.moving ? <span style={{fontSize:10.5, opacity:0.85, whiteSpace:"nowrap"}} data-testid={it.moving ? "cf-drag-time" : undefined}>{l2Clock(fitHHMM(it.m))}</span> : null}
              </button>); })}
          </div>))}
      </div>
    </div>
  );
}
'''
s = s[:a] + CAL + s[b:]

rep('''function ConfirmView({ students, overrides, onPatch }) {''', '''function ConfirmView({ students, overrides, onPatch, onMove, onUnmove }) {''')
rep('''  const [pick, setPick] = React.useState(null);''', '''  const [pick, setPick] = React.useState(null), [pend, setPend] = React.useState(null);   // Studio M9: a dragged lesson waiting for Move / Cancel''')
rep('''  ["contact", "Contact", "Ask these families for their free times."],''', '''  ["contact", "Contact", "Ask for their free times, or tell them their new time."],''')
rep('''  if (c && c.st === "keep") return { g: "ok", c, line: "Keeps this time" };''', '''  if (c && c.st === "moved") {   // Studio M9: she dragged it to a new time
    const [md, mt] = String(c.movedTo || "").split(" "), txt = md ? md + "s " + l2Clock(mt) : "a new time";
    return c.told ? { g: "ok", c, line: "Moved to " + txt + " · family told" } : { g: "contact", c, tell: true, txt: md ? md + "s at " + l2Clock(mt) : txt, line: "Moved to " + txt + " · let the family know" };
  }
  if (c && c.st === "keep") return { g: "ok", c, line: "Keeps this time" };''')
rep('''  const goTimes = () =>''', '''  const doMove = async () => {
    const p = pend; if (!p || !onMove) return;
    const s = students.find(x => String(x.id) === String(p.it.sid)); if (!s) { setPend(null); return; }
    const idx = +String(p.it.key).split("/")[1] || 1, hhmm = fitHHMM(p.m), c = (s.confirm || {})[tk], wk = cfMonday(term.start);
    const had = (overrides || {})["from/" + wk + "/" + s.id + "/" + idx], prevOv = had && had.day ? { day: had.day, time: had.time } : null;   // to undo it exactly
    setBusy(s.id); setErr("");
    const ok = await onMove(s, idx, p.day, hhmm, wk);
    if (ok === false) { setErr("Could not move the lesson. Nothing changed."); setBusy(""); return; }
    await save(s, { st: "moved", at: today, movedTo: p.day + " " + hhmm, movedIdx: idx, prevOv: (c && c.st === "moved" && c.prevOv !== undefined) ? c.prevOv : prevOv, told: "", asked: "", prevNC: prevNC(s, c) }, { notConfirmed: false });
    setPend(null); setPick(s.id);
  };
  const undoMove = async (s, c) => {
    const idx = c.movedIdx || 1, wk = cfMonday(term.start);
    setBusy(s.id); setErr("");
    const ok = c.prevOv && c.prevOv.day ? await onMove(s, idx, c.prevOv.day, c.prevOv.time, wk) : (onUnmove ? await onUnmove(s, idx, wk) : false);
    if (ok === false) { setErr("Could not undo the move. Nothing changed."); setBusy(""); return; }
    await save(s, null, { notConfirmed: prevNC(s, c) || undefined });
  };
  const goTimes = () =>''')
rep('''    const isMove = c && c.st === "move";''', '''    const isMove = c && c.st === "move";
    const tellMsg = r.tell ? "Hi! From " + cfTermName(term.key) + " (starts " + cfLong(term.start) + ") " + firstNameOf(s.name) + "'s lesson will be on " + r.txt + ". Please reply yes to confirm, or let me know if that does not work." : "";''')
rep('''          {r.g === "contact" ? (!url ? <button''', '''          {r.tell ? <>
            {s.mobile ? <a className="pb-act primary" href={feeSms(s, tellMsg)} data-testid="cf-text-tell">Text: new time</a> : null}
            <button className={"pb-act" + (s.mobile ? "" : " primary")} onClick={() => copy("n" + s.id, tellMsg)} data-testid="cf-copy-tell">{copied === "n" + s.id ? "Copied" : "Copy message"}</button>
            <button className="pb-act" disabled={b} onClick={() => save(s, { told: today })} data-testid="cf-told">Told ✓</button>
          </> : null}
          {(c && c.st === "moved") ? <button className="pb-act quiet" disabled={b} onClick={() => undoMove(s, c)} data-testid="cf-undo-move">Undo move</button> : null}
          {r.g === "contact" && !r.tell ? (!url ? <button''')
rep('''          {c && (c.st || c.asked) && !r.moved ? <button''', '''          {c && (c.st || c.asked) && !r.moved && c.st !== "moved" ? <button''')
rep('''          <p className="text-xs mb-2" style={{color:"#6d6f9c"}}>The first week of {cfTermName(tk)}. Tap a lesson to confirm it or mark it to move.</p>
          <CfCalendar items={items} pick={pick} onPick={setPick}/>''', '''          <p className="text-xs mb-2" style={{color:"#6d6f9c"}}>The first week of {cfTermName(tk)}. Tap a lesson to confirm it or mark it to move. Drag a lesson to give it a new time from {fmtShort(term.start)}.</p>
          <CfCalendar items={items} pick={pick} onPick={(id) => { setPend(null); setPick(id); }} onDrop={(it, day, m) => { setPend({ it, day, m, key: it.key }); setPick(null); }} ghost={pend ? { key: pend.key, day: pend.day, m: pend.m } : null}/>''')
rep('''          {picked ? <div className="card p-4" data-testid="cf-picked"''', '''          {pend ? <div className="card p-4" data-testid="cf-pending" style={{position:"sticky", bottom:12, zIndex:6, boxShadow:"0 6px 24px rgba(38,41,107,0.18)"}}>
            <p className="text-sm" style={{color:"#26296b"}}>Move <b>{pend.it.name}</b> to <b data-testid="cf-pending-to">{pend.day}s {l2Clock(fitHHMM(pend.m))}</b> from {cfLong(term.start)}?</p>
            <p className="text-xs mt-1" style={{color:"#6d6f9c"}}>Their regular time changes from the term's first week. Then let the family know.</p>
            <div className="flex gap-2 mt-2"><button className="pb-act primary" disabled={!!busy} onClick={doMove} data-testid="cf-pending-move">Move</button>
              <button className="pb-act" onClick={() => setPend(null)} data-testid="cf-pending-cancel">Cancel</button></div></div> : null}
          {picked && !pend ? <div className="card p-4" data-testid="cf-picked"''')

# put the new components at the end of the first babel block
anchor = s.index("function CfCalendar(")
s = s[:anchor] + COMP_A.lstrip("\n") + s[anchor:]
open(dst, "w", encoding="utf-8").write(s)
print("ok", len(s))
