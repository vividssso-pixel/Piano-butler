#!/usr/bin/env python3
"""Studio M11 (her 30 Dec 17:24-17:42): three tabs, the Week first, quick edits from a lesson, fewer extras.
 Tabs Schedule (first, the Week) · Students (with Family links) · Fees. Today goes (its To do line moves to the Schedule's
 top, the office notes to Fees). Out: name chips, Teaching guide and plan, Progress passport, Confirm's List, Fees'
 'Lessons by student' and By month / By term switch and its three views (A-Z kept), the students' grade / exam filters
 and sorts (search kept), Export's PDF and Excel (Backup kept). A lesson on the Week: Log this lesson, No lesson, Edit
 details. No data is removed. Exact-once replacements."""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit("expected %d, found %d: %r" % (count, n, old[:100]))
    s = s.replace(old, new)
def cut(start, end_marker, keep_end=True):
    """remove from `start` up to (not incl.) `end_marker`"""
    global s
    a = s.index(start); b = s.index(end_marker, a)
    s = s[:a] + s[b:]

# ── tabs ──
rep('''{[["today","Today"],["students","Students"],["schedule","Schedule"],["families","Families"],["fees","Fees"]].map(([key,label])=>(''',
    '''{[["schedule","Schedule"],["students","Students"],["fees","Fees"]].map(([key,label])=>(''')
rep('''  const [tab,      setTab]      = useState("today");''', '''  const [tab,      setTab]      = useState("schedule");   // Studio M11: the Week first''')
rep('''  const todo = useStudioTodo(userId, todoTick + (tab === "today" ? 1000 : 0));''', '''  const todo = useStudioTodo(userId, todoTick + (tab === "schedule" ? 1000 : 0));''')
# the old Today renders out; To do on the Schedule; office notes on Fees
a = s.index('''        {tab==="today" && <TodayTodo counts={todo}''')
b = s.index('''        {/* Families tab (Studio M2) */}''')
s = s[:a] + '''        {tab==="schedule" && <TodayTodo counts={todo} onGo={(k) => { setSchedPart(k); }}/>}
''' + s[b:]
rep('''        {tab==="families" && <FamiliesView students={current}/>}''', '''        {tab==="students" && view==="list" && <StuParts part={stuPart} setPart={setStuPart}/>}
        {tab==="students" && view==="list" && stuPart==="families" && <FamiliesView students={current}/>}''')
rep('''        {tab==="fees" && <FeesView students={students}''', '''        {tab==="fees" && <StudioOffice students={current} logs={logs}/>}
        {tab==="fees" && <FeesView students={students}''')
rep('''<button className="pb-act primary" onClick={onOpenFees} data-testid="office-open">Open Fees</button>''',
    '''{onOpenFees ? <button className="pb-act primary" onClick={onOpenFees} data-testid="office-open">Open Fees</button> : null}''')
# a pb-go to the old tabs lands on the new ones
rep('''if (d.part) setSchedPart(d.part); if (d.tab) {''', '''if (d.part) setSchedPart(d.part); if (d.tab === "families") { setStuPart("families"); d.tab = "students"; } if (d.tab === "today") d.tab = "schedule"; if (d.tab) {''')
rep('''  const [editing,  setEditing]  = useState(null);''', '''  const [editing,  setEditing]  = useState(null);
  const [stuPart, setStuPart] = useState("list");   // Studio M11: Students › Students / Family links
  const [logDate, setLogDate] = useState(null);     // Studio M11: a lesson logged from the Week keeps its own date''')

# ── Students: the list shows only for the Students part; search only ──
a = s.index('''                {/* Grade filter */}''')
b = s.index('''                {/* Active filter count badge */}''')
s = s[:a] + s[b:]

# ── student page: Teaching guide and plan, Progress passport out ──
a = s.index('''          <MoreItem title="Teaching guide and plan" testid="more-guide">''')
b = s.index('''          {drillsOn && <MoreItem title="Student link settings" testid="more-link"''')
s = s[:a] + s[b:]

# ── Export: Backup only ──
rep('''                    <button onClick={exportPDF} className="w-full text-left px-4 py-2.5 text-xs font-semibold text-slate-700 hover:bg-slate-50">Download PDF</button>
                    <button onClick={exportExcel} className="w-full text-left px-4 py-2.5 text-xs font-semibold text-slate-700 hover:bg-slate-50">Download Excel</button>
                    <div className="border-t border-slate-100"/>
''', '')

# ── Confirm: the calendar only ──
rep('''  const [view, setViewRaw] = React.useState(() => { try { return localStorage.getItem("pb_cf_view") || (window.innerWidth < 640 ? "list" : "cal"); } catch (e) { return "cal"; } });
  const setView = (v) => { setViewRaw(v); try { localStorage.setItem("pb_cf_view", v); } catch (e) {} };''', '''  const view = "cal";   // Studio M11: the calendar only''')
a = s.index('''          <div role="tablist" aria-label="Confirm view"''')
b = s.index('''          {view === "cal" ? <span className="flex flex-wrap gap-2" data-testid="cf-legend"''')
s = s[:a] + s[b:]

# ── Fees: month only, no 'Lessons by student', one view ──
a = s.index('''        <div className="flex" role="tablist" aria-label="Invoices by month or by term"''')
b = s.index('''      <FeesTabs tab={fTab} setTab={pickTab} byMonth={byMonth}/>''')
s = s[:a] + "      </div>\n" + s[b:]
rep('''    {[["month", byMonth ? "This month" : "This term"], ["lessons", "Lessons by student"], ["settings", "Settings"]].map(([k, t]) =>''',
    '''    {[["month", byMonth ? "This month" : "This term"], ["settings", "Settings"]].map(([k, t]) =>''')
rep('''return v === "az" || v === "cards" ? v : "day"; } catch (e) { return "day"; } });''', '''return v === "day" || v === "cards" ? v : "az"; } catch (e) { return "az"; } });   // Studio M11: A-Z, the other views out of sight''')
rep('''        {[["day", "By day"], ["az", "A-Z"], ["cards", "Cards"]].map(([v, t]) =>''', '''        {[].map(([v, t]) =>''')

# ── a lesson on the Week: quick edits ──
rep('''function SlotMenu({ item, studio, onClose, onOpenStudent, onMove, onPatch, onDeleteOverride }) {''',
    '''function SlotMenu({ item, studio, onClose, onOpenStudent, onMove, onPatch, onDeleteOverride, onLogAt, onNoLessonAt, onEditStudent }) {''')
rep('''            <button style={btn} onClick={() => { onClose(); onOpenStudent(s); }} data-testid="sm-open">Open {firstNameOf(name)}’s page</button>''',
    '''            {onLogAt && item.st !== "holiday" && item.st !== "cant" && item.date <= ymdLocal(new Date()) ? <button style={{ ...btn, background:"#26296b", color:"#fff", borderColor:"#26296b" }} onClick={() => { onClose(); onLogAt(s, item.date); }} data-testid="sm-log">Log this lesson<span style={{ ...sub, color:"#d9daf0" }}>What you did, homework, notes</span></button> : null}
            {onNoLessonAt && item.st !== "holiday" && item.date <= ymdLocal(new Date()) ? <button style={btn} onClick={() => { onClose(); onNoLessonAt(s, item.date); }} data-testid="sm-nolesson">No lesson<span style={sub}>Absent, sick, you cancelled, or moved</span></button> : null}
            <button style={btn} onClick={() => { onClose(); onOpenStudent(s); }} data-testid="sm-open">Open {firstNameOf(name)}’s page</button>
            {onEditStudent ? <button style={btn} onClick={() => { onClose(); onEditStudent(s); }} data-testid="sm-edit-student">Edit details<span style={sub}>Name, birthday, lesson time, fee</span></button> : null}''')
rep('''function ScheduleView({ mode, students, logs, overrides, onLog, onAbsence, onSelect,''', '''function ScheduleView({ mode, students, logs, overrides, onLog, onAbsence, onEdit, onSelect,''')
rep('''      <SlotMenu item={menu} studio={studio} onClose={() => setMenu(null)} onOpenStudent={onSelect} onPatch={onPatch} onDeleteOverride={onDeleteOverride}
        onMove={(it) => setActivePopover(''', '''      <SlotMenu item={menu} studio={studio} onClose={() => setMenu(null)} onOpenStudent={onSelect} onPatch={onPatch} onDeleteOverride={onDeleteOverride}
        onLogAt={onLog} onNoLessonAt={onAbsence} onEditStudent={onEdit}
        onMove={(it) => setActivePopover(''')
rep('''          <ScheduleView key={schedPart + ":" + weekJump} mode={schedPart}
            students={current}
            logs={logs}
            overrides={overrides}
            onLog={setLogging}
            onAbsence={setAbsenceTarget}''', '''          <ScheduleView key={schedPart + ":" + weekJump} mode={schedPart}
            students={current}
            logs={logs}
            overrides={overrides}
            onLog={(st, date) => { setLogDate(typeof date === "string" ? date : null); setLogging(st); }}
            onAbsence={(st, date) => { setAbsencePreset(typeof date === "string" ? { date } : null); setAbsenceTarget(st); }}
            onEdit={setEditing}''')
rep('''function LogModal({ student, existingLog, currentMonth, lastLog, keysNow, onSave, onClose }) {
  const blank = { date:todayStr(),''', '''function LogModal({ student, existingLog, currentMonth, lastLog, keysNow, onSave, onClose, defaultDate }) {
  const blank = { date:defaultDate || todayStr(),''')
rep('''          onSave={saveLog}
          onClose={()=>{setLogging(null);setEditLog(null);}}''', '''          onSave={saveLog} defaultDate={logDate}
          onClose={()=>{setLogging(null);setEditLog(null);setLogDate(null);}}''')

rep('''        {tab==="students" && view==="list" && (''', '''        {tab==="students" && view==="list" && stuPart==="list" && (''')
rep('''        {tab==="students" && urgent.length > 0 && view==="list" && (''', '''        {tab==="students" && urgent.length > 0 && view==="list" && stuPart==="list" && (''')
rep('''                        {todayStatus === "pending" && (
                          <>
                            <button onClick={()=>onLog(s)} className="pb-slot-btn" style={{background:"#26296b",color:"#fff"}}>+ Log</button>
                            <button onClick={()=>onAbsence(s)} className="pb-slot-btn" style={{background:"transparent",color:"#6d6f9c"}}>No lesson</button>
                          </>
                        )}''', '''                        {/* Studio M11: Log / No lesson are in the lesson's menu (tap it); the small buttons stuck out of short blocks */}''')
rep('''onClick={()=>{setTab(key);if(view==="detail"){setView("list");setSelected(null);}}}>''', '''onClick={()=>{setTab(key);if(key==="students")setStuPart("list");if(view==="detail"){setView("list");setSelected(null);}}}>''')
# reviewer fixes
rep('''      setLogs(p => [rowToLog(data), ...p]);
    }
    setLogging(null);
  };''', '''      setLogs(p => [rowToLog(data), ...p]);
    }
    setLogging(null); setLogDate(null); setEditLog(null);   // Studio M11: the next log starts on today again
  };''')
rep('''          {drillsOn && <MoreItem title="Student link settings" testid="more-link"''', '''          <MoreItem title="Statement for parents" testid="more-statement">
            <StatementButton student={student} logs={studentLogs}/>
          </MoreItem>
          {drillsOn && <MoreItem title="Student link settings" testid="more-link"''')
rep('''return v === "lessons" || v === "settings" ? v : "month"; } catch (e) { return "month"; } });''', '''return v === "settings" ? v : "month"; } catch (e) { return "month"; } });   // Studio M11: "lessons" is gone''')
# the slot menu: a lesson already logged offers Edit log, never a second log
rep('''function SlotMenu({ item, studio, onClose, onOpenStudent, onMove, onPatch, onDeleteOverride, onLogAt, onNoLessonAt, onEditStudent }) {''',
    '''function SlotMenu({ item, studio, onClose, onOpenStudent, onMove, onPatch, onDeleteOverride, onLogAt, onNoLessonAt, onEditStudent, logs, onEditLog }) {''')
rep('''            {onLogAt && item.st !== "holiday" && item.st !== "cant" && item.date <= ymdLocal(new Date()) ?''',
    '''            {(() => { const lg = (logs || []).find(l => String(l.studentId) === String(item.student.id) && l.date === item.date); return lg && onEditLog ? <button style={btn} onClick={() => { onClose(); onEditLog(item.student, lg); }} data-testid="sm-editlog">Edit the log for this day<span style={sub}>{lg.type && lg.type !== "regular" ? "Recorded as no lesson" : "Logged"}</span></button> : null; })()}
            {onLogAt && !(logs || []).some(l => String(l.studentId) === String(item.student.id) && l.date === item.date) && item.st !== "holiday" && item.st !== "cant" && item.date <= ymdLocal(new Date()) ?''')
rep('''            {onNoLessonAt && item.st !== "holiday" && item.date <= ymdLocal(new Date()) ?''',
    '''            {onNoLessonAt && !(logs || []).some(l => String(l.studentId) === String(item.student.id) && l.date === item.date) && item.st !== "holiday" && item.date <= ymdLocal(new Date()) ?''')
rep('''        onLogAt={onLog} onNoLessonAt={onAbsence} onEditStudent={onEdit}''', '''        onLogAt={onLog} onNoLessonAt={onAbsence} onEditStudent={onEdit} logs={logs} onEditLog={onEditLog}''')
rep('''function ScheduleView({ mode, students, logs, overrides, onLog, onAbsence, onEdit, onSelect,''', '''function ScheduleView({ mode, students, logs, overrides, onLog, onAbsence, onEdit, onEditLog, onSelect,''')
rep('''            onAbsence={(st, date) => { setAbsencePreset(typeof date === "string" ? { date } : null); setAbsenceTarget(st); }}
            onEdit={setEditing}''', '''            onAbsence={(st, date) => { setAbsencePreset(typeof date === "string" ? { date } : null); setAbsenceTarget(st); }}
            onEdit={setEditing} onEditLog={(st, lg) => { setEditLog(lg); setLogging(st); }}''')
rep('''      {fTab === "settings" ? <>
      <StudioDetails studio={studio} onSave={saveStudio} saved={saved}/>''', '''      {fTab === "settings" ? <>
      <div className="card p-4 mb-5" data-testid="fees-mode-set"><b style={{color:"#26296b"}}>Invoices</b> <span className="text-xs" style={{color:"#6d6f9c"}}>· by month (usual) or by term</span>
        <div className="flex gap-2 mt-2">{[["month", "By month"], ["term", "By term"]].map(([m, t]) => <button key={m} className="pb-act" aria-pressed={mode === m ? "true" : "false"} data-testid={"fees-mode-" + m}
          style={mode === m ? {background:"#26296b",color:"#fff",borderColor:"#26296b"} : null} onClick={() => { setMode(m); pickTab("month"); }}>{t}</button>)}</div></div>
      <StudioDetails studio={studio} onSave={saveStudio} saved={saved}/>''')
COMP = r'''
/* ═══ Studio M11 (her 30 Dec 17:24): Students › Students / Family links ═══ */
function StuParts({ part, setPart }) {
  return <div className="flex gap-2 mb-4" role="tablist" aria-label="Students" data-testid="stu-parts">
    {[["list", "Students"], ["families", "Family links"]].map(([k, t]) =>
      <button key={k} role="tab" aria-selected={part === k ? "true" : "false"} className="pb-act" onClick={() => setPart(k)} data-testid={"stu-part-" + k}
        style={part === k ? {background:"#26296b", color:"#fff", borderColor:"#26296b"} : null}>{t}</button>)}
  </div>;
}
'''
anchor = s.index("function CfCalendar(")
s = s[:anchor] + COMP.lstrip("\n") + s[anchor:]
open(dst, "w", encoding="utf-8").write(s)
print("ok", len(s))
