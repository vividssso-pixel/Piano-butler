#!/usr/bin/env python3
# Studio F3 (5 Dec 2026): requests inbox on the dashboard's Today tab. Run from the repo root.
import sys
p = sys.argv[1] if len(sys.argv) > 1 else 'teacher-dashboard.html'
s = open(p, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit('expected %d, found %d: %r' % (count, n, old[:80]))
    s = s.replace(old, new)

COMPONENT = r'''/* ═══════════════════════════════════════════════════════════════════════════
   LESSON CHANGE REQUESTS (Studio F3, 5 Dec 2026) — parents send them from lesson.html#k=<token>;
   table lesson_requests, migrations/2026-12-04_phaseF_lesson-requests.sql. "In time" was decided by the server
   (48 hours, Australia/Sydney). Hidden while the table does not exist yet or there is nothing to show.
═══════════════════════════════════════════════════════════════════════════ */
const REQ_SYD = new Intl.DateTimeFormat("en-AU", { timeZone: "Australia/Sydney", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", hourCycle: "h23", weekday: "long" });
const reqSyd = (iso) => { const o = {}; REQ_SYD.formatToParts(new Date(iso)).forEach(p => { o[p.type] = p.value; }); const h = o.hour === "24" ? "00" : o.hour; return { ymd: o.year + "-" + o.month + "-" + o.day, day: o.weekday, time: h + ":" + o.minute, h: +h, mi: +o.minute }; };
const reqWeekKey = (ymd) => { const d = new Date(ymd + "T12:00:00"); d.setDate(d.getDate() - ((d.getDay() + 6) % 7)); return ymdLocal(d); };
const reqSlot = (s, p) => (s.lessonDay2 && s.lessonDay2 === p.day && s.lessonTime2 === p.time && !(s.lessonDay === p.day && s.lessonTime === p.time)) ? 2 : 1;
const reqClock = (p) => (p.h % 12 || 12) + (p.mi ? ":" + String(p.mi).padStart(2, "0") : "") + (p.h < 12 ? " am" : " pm");
const reqWhen = (iso) => { const p = reqSyd(iso); return new Date(p.ymd + "T12:00:00").toLocaleDateString("en-AU", { weekday: "short", day: "numeric", month: "short" }) + ", " + reqClock(p); };
const reqAgo = (iso) => { const m = Math.round((Date.now() - new Date(iso)) / 60000); return m < 60 ? Math.max(m, 1) + " min ago" : m < 1440 ? Math.round(m / 60) + " h ago" : Math.round(m / 1440) + " d ago"; };
const REQ_KIND = { online: "Online at the usual time", move: "Change the time", miss: "Will miss the lesson" };
function RequestsInbox({ userId, students, logs, overrides, onSkip, onNoLesson }) {
  const [rows, setRows] = useState([]);
  const [showDone, setShowDone] = useState(false);
  const [busy, setBusy] = useState(null);
  const load = useCallback(() => {
    if (!userId) return;
    _supabase.from("lesson_requests").select("*").eq("teacher_id", userId).order("created_at", { ascending: false }).limit(60)
      .then(({ data, error }) => { setRows(error ? [] : (data || [])); });
  }, [userId]);
  useEffect(() => {
    load(); window.addEventListener("focus", load);
    const iv = setInterval(load, 60000);
    return () => { window.removeEventListener("focus", load); clearInterval(iv); };
  }, [load]);
  const setStatus = async (r, status) => {
    setBusy(r.id);
    const { error } = await _supabase.from("lesson_requests").update({ status }).eq("id", r.id);
    setBusy(null);
    if (error) { alert("Could not save: " + error.message); return; }
    setRows(prev => prev.map(x => x.id === r.id ? { ...x, status } : x));
  };
  const open = rows.filter(r => r.status !== "done");
  const done = rows.filter(r => r.status === "done").slice(0, 10);
  if (!open.length && !done.length) return null;
  const list = showDone ? open.concat(done) : open;
  return (
    <div className="card p-5 mb-6 fade-in" data-testid="requests">
      <div className="flex items-center justify-between gap-3 mb-1">
        <h2 className="font-bold" style={{fontSize:15,color:"#26296b"}}>Lesson change requests {open.length ? <span data-testid="requests-count" style={{marginLeft:6,background:"#e4572e",color:"#fff",borderRadius:99,padding:"1px 9px",fontSize:12}}>{open.length}</span> : null}</h2>
        {done.length ? <button className="text-xs underline" style={{color:"#6d6f9c"}} onClick={() => setShowDone(x => !x)} data-testid="requests-toggle-done">{showDone ? "Hide done" : "Show done (" + done.length + ")"}</button> : null}
      </div>
      {!open.length && !showDone ? <p className="text-sm" style={{color:"#6d6f9c"}}>All requests are done.</p> : null}
      <div>
        {list.map(r => {
          const s = students.find(x => String(x.id) === String(r.student_id));
          const p = reqSyd(r.lesson_at), wk = reqWeekKey(p.ymd), slot = s ? reqSlot(s, p) : 1;
          const ov = overrides[wk + "/" + r.student_id + "/" + slot];
          const skipped = !!(ov && ov.skip);
          const logged = logs.some(l => String(l.studentId) === String(r.student_id) && l.date === p.ymd);
          const isDone = r.status === "done", late = !r.in_time;
          return (
            <div key={r.id} className="py-3" style={{borderTop:"1px solid #ecebf3",opacity:isDone ? .55 : 1}} data-testid="request-row" data-in-time={r.in_time ? "1" : "0"} data-status={r.status}>
              <div className="flex flex-wrap items-center gap-2">
                <b style={{color:"#26296b"}}>{s ? s.name : "A student"}</b>
                <span className="text-sm" style={{color:"#26296b"}}>{reqWhen(r.lesson_at)}</span>
                <span style={{fontSize:11,fontWeight:800,letterSpacing:".05em",textTransform:"uppercase",borderRadius:99,padding:"2px 9px",background:late ? "#fdece5" : "#e8f4ee",color:late ? "#b8421f" : "#2e8a6e"}} data-testid="request-tag">{late ? "Under 2 days" : "In time"}</span>
              </div>
              <div className="text-sm mt-0.5" style={{color:"#4a4d86"}}>
                <b>{REQ_KIND[r.kind] || r.kind}</b>
                {r.kind === "online" ? " · usual fee" : late ? " · full fee, no make-up (online still possible)" : " · offer another time or online"}
              </div>
              {r.note ? <div className="text-sm mt-1" style={{color:"#26296b",background:"#f6f6fb",borderRadius:8,padding:"6px 10px"}} data-testid="request-note">“{r.note}”</div> : null}
              <div className="text-xs mt-1" style={{color:"#9a9cc0"}}>Sent {reqAgo(r.created_at)} · {Math.floor(+r.hours_before)} hours before the lesson</div>
              {!isDone && (
                <div className="flex flex-wrap gap-2 mt-2">
                  {r.kind !== "online" && s ? (skipped
                    ? <span className="pb-act quiet" style={{cursor:"default"}} data-testid="request-skipped">✓ Off the schedule</span>
                    : <button className="pb-act" data-testid="request-skip" onClick={() => onSkip(s, slot, wk, reqWhen(r.lesson_at))}>Take off the schedule</button>) : null}
                  {r.kind !== "online" && s ? (logged
                    ? <span className="pb-act quiet" style={{cursor:"default"}} data-testid="request-logged">✓ Logged</span>
                    : <button className="pb-act" data-testid="request-log" onClick={() => onNoLesson(s, { date: p.ymd, reason: r.kind === "move" ? "moved" : "absent", notes: "Parent request" + (late ? " (under 2 days)" : "") + (r.note ? ": " + r.note : "") })}>{late ? "Log no lesson" : "Log no lesson + make-up"}</button>) : null}
                  <button className="pb-act primary" disabled={busy === r.id} data-testid="request-done" onClick={() => setStatus(r, "done")}>Done</button>
                </div>
              )}
              {isDone && <button className="text-xs underline mt-1" style={{color:"#6d6f9c"}} onClick={() => setStatus(r, "new")}>Undo done</button>}
            </div>
          );
        })}
      </div>
    </div>
  );
}

'''

# 1. the component, before TodayView
rep('function TodayView({ students, logs, roster, onLog, onAbsence, onSelect, onDeleteLog, onMarkAttended }) {',
    COMPONENT + 'function TodayView({ students, logs, roster, onLog, onAbsence, onSelect, onDeleteLog, onMarkAttended }) {')

# 2. AbsenceModal takes an optional preset (date, reason, notes)
rep('function AbsenceModal({ student, onSave, onClose }) {\n  const [reason, setReason] = useState("absent");',
    'function AbsenceModal({ student, onSave, onClose, preset }) {\n  const [reason, setReason] = useState((preset && preset.reason) || "absent");')
rep('  const [date, setDate] = useState(todayStr());\n  const [makeupDate, setMakeupDate] = useState("");\n  const [notes, setNotes] = useState("");',
    '  const [date, setDate] = useState((preset && preset.date) || todayStr());\n  const [makeupDate, setMakeupDate] = useState("");\n  const [notes, setNotes] = useState((preset && preset.notes) || "");')

# 3. state for the preset
rep('  const [absenceTarget, setAbsenceTarget] = useState(null); // student to mark absent',
    '  const [absenceTarget, setAbsenceTarget] = useState(null); // student to mark absent\n  const [absencePreset, setAbsencePreset] = useState(null); // Studio F3: date, reason and notes from a parent request')
rep('    setLogs(p => [rowToLog(data), ...p]);\n    setAbsenceTarget(null);\n  };',
    '    setLogs(p => [rowToLog(data), ...p]);\n    setAbsenceTarget(null); setAbsencePreset(null);\n  };')
rep('{absenceTarget && <AbsenceModal student={absenceTarget} onSave={saveAbsence} onClose={()=>setAbsenceTarget(null)}/>}',
    '{absenceTarget && <AbsenceModal student={absenceTarget} preset={absencePreset} onSave={saveAbsence} onClose={()=>{setAbsenceTarget(null);setAbsencePreset(null);}}/>}')

# 4. the inbox on the Today tab
rep('''        {tab==="today" && (
          <TodayView''',
    '''        {tab==="today" && (
          <RequestsInbox userId={userId} students={students} logs={logs} overrides={overrides}
            onSkip={(s, slotIdx, weekKey, when) => { if (confirm("Take " + firstNameOf(s.name) + "'s lesson on " + when + " off the schedule for that week?")) saveOverride({ weekKey, studentId: s.id, slotIdx, skip: true }); }}
            onNoLesson={(s, preset) => { setAbsencePreset(preset); setAbsenceTarget(s); }}/>
        )}
        {tab==="today" && (
          <TodayView''')

open(p, 'w', encoding='utf-8').write(s)
print('ok')
