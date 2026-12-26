# Studio K2 (her 26 Dec 2026 21:10 "응 지금은 그냥 단순 운영용도만", 21:11 "나중에 주력해도 되니"): one setting
# "Practice and drills", default OFF, hides the drills-linked parts. Nothing deleted, no data changed.
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:80]); s = s.replace(a, b)
# 1 context, first babel block
rep('<script type="text/babel">\n/* ===== Studio F18 ',
    '<script type="text/babel">\n/* Studio K2 (her 26 Dec 2026 21:10): "Practice and drills" in Fees & notices > Settings, kept as studio.drillsOn in the\n   account settings, default off. Off: no student links, practice days, homework ticks, chapter checks, Start lesson\n   with the materials or Lesson materials link on screen; lessons, the schedule and fees as before. Nothing is deleted. */\nconst DrillsCtx = React.createContext(false);\nconst useDrills = () => React.useContext(DrillsCtx);\nfunction DrillsRoot({ children }) {\n  const [on, setOn] = React.useState(false);\n  React.useEffect(() => {\n    const read = () => _supabase.auth.getUser().then(({ data }) => { const m = data && data.user && data.user.user_metadata && data.user.user_metadata.studio; setOn(!!(m && m.drillsOn)); }, () => {});\n    read();\n    const f = (e) => { const d = e.detail || {}; if ("drillsOn" in d) setOn(!!d.drillsOn); else read(); };\n    window.addEventListener("pb-studio", f);\n    return () => window.removeEventListener("pb-studio", f);\n  }, []);\n  return React.createElement(DrillsCtx.Provider, { value: on }, children);\n}\n/* ===== Studio F18 ')
# 2 root
rep('      <ErrorBoundary><App/></ErrorBoundary>', '      <ErrorBoundary><DrillsRoot><App/></DrillsRoot></ErrorBoundary>')
# 3 the switch, in Fees > Settings under Studio details
rep('      <StudioDetails studio={studio} onSave={saveStudio} saved={saved}/>',
    '      <StudioDetails studio={studio} onSave={saveStudio} saved={saved}/>\n      <DrillsSwitch/>')
rep('// Studio F19: "Add a term" under the terms in Settings',
    '''// Studio K2: the one switch for the drills-linked parts
function DrillsSwitch() {
  const on = useDrills();
  const [busy, setBusy] = useState(false), [err, setErr] = useState("");
  const flip = async () => { setBusy(true); setErr(""); const e = await stSaveStudio(m => ({ ...m, drillsOn: !on })); setBusy(false); if (e) setErr("Could not save: " + e.message); };
  return <div className="card p-4 mt-3 mb-3" data-testid="drills-switch">
    <label className="flex items-start gap-3" style={{cursor:"pointer",color:ST_INK}}>
      <input type="checkbox" checked={on} disabled={busy} onChange={flip} style={{marginTop:3,width:18,height:18,accentColor:"#26296b"}} data-testid="drills-on"/>
      <span><b className="text-sm">Practice and drills</b><br/><span className="text-xs" style={{color:ST_SOFT}}>Student links, practice days, homework ticks, chapter checks and lesson materials. Off: the dashboard shows lessons, the schedule and fees only. Nothing is deleted; turn it on any time.</span></span>
    </label>
    {err ? <p className="text-xs mt-2" style={{color:"#b8421f"}}>{err}</p> : null}
  </div>;
}
// Studio F19: "Add a term" under the terms in Settings''')
# 4 FeesView keeps drillsOn when it saves its own copy
rep('setStudio(x => x ? { ...x, closed: (e.detail || {}).closed } : x);', 'setStudio(x => x ? { ...x, closed: (e.detail || {}).closed, drillsOn: (e.detail || {}).drillsOn } : x);')
rep('    const next = { ...next0, closed: studio.closed };', '    const next = { ...next0, closed: studio.closed, drillsOn: studio.drillsOn };')
# 5 card
rep('function StudentCard({ student, logs, act, onLog, onSelect }) {', 'function StudentCard({ student, logs, act, onLog, onSelect }) {\n  const drillsOn = useDrills();   // Studio K2')
rep('  const st = studentStatus(student, studentLogs, act);', '  const st = studentStatus(student, studentLogs, drillsOn ? act : null);')
rep('<div className="grid grid-cols-3 gap-2 mb-4 mt-auto" data-testid="card-stats">', '<div className={"grid " + (drillsOn ? "grid-cols-3" : "grid-cols-1") + " gap-2 mb-4 mt-auto"} data-testid="card-stats">')
rep('''          {loading ? <CardStat wide value="…" label="practice and homework"/>
            : act.linked ? (<>''', '''          {!drillsOn ? null : loading ? <CardStat wide value="…" label="practice and homework"/>
            : act.linked ? (<>''')
# 6 Today line
rep('function TodayActivity({ a }) {\n  if (!a || !a.linked) return null;', 'function TodayActivity({ a }) {\n  const drillsOn = useDrills();   // Studio K2\n  if (!drillsOn || !a || !a.linked) return null;')
# 7 student page
rep('function StudentDetail({ student, logs, onLog, onEditLog, onDeleteLog, onMarkAttended, onBack, onEdit, onPause, onResume, onDelete, act, onStartLesson, lessonOn, onPatch, students }) {',
    'function StudentDetail({ student, logs, onLog, onEditLog, onDeleteLog, onMarkAttended, onBack, onEdit, onPause, onResume, onDelete, act, onStartLesson, lessonOn, onPatch, students }) {\n  const drillsOn = useDrills();   // Studio K2\n  if (!drillsOn) onStartLesson = null;')
rep('  const cardSt = studentStatus(student, studentLogs, act);', '  const cardSt = studentStatus(student, studentLogs, drillsOn ? act : null);')
rep('          {linkRow ? <button onClick={copyStudentLink}', '          {!drillsOn ? null : linkRow ? <button onClick={copyStudentLink}')
rep('      <ThisWeekCard studentId={student.id} logs={studentLogs} compact/>\n      {linkRow && <PracticeWeek studentId={student.id}/>}',
    '      {drillsOn && <ThisWeekCard studentId={student.id} logs={studentLogs} compact/>}\n      {drillsOn && linkRow && <PracticeWeek studentId={student.id}/>}')
rep('          {linkRow && <MoreItem title="Practice, last 14 days"', '          {drillsOn && linkRow && <MoreItem title="Practice, last 14 days"')
rep('          {linkRow && <MoreItem title="Drill progress and best scores"', '          {drillsOn && linkRow && <MoreItem title="Drill progress and best scores"')
rep('          {linkRow && <MoreItem title="Where to start and chapter checks"', '          {drillsOn && linkRow && <MoreItem title="Where to start and chapter checks"')
rep('''          <MoreItem title="Student link settings" testid="more-link" open={linkOpen} onToggle={e=>setLinkOpen(e.currentTarget.open)}>
            <StudentLinkPanel student={student} logs={studentLogs} onRow={setLinkRow}/>
          </MoreItem>''', '''          {drillsOn && <MoreItem title="Student link settings" testid="more-link" open={linkOpen} onToggle={e=>setLinkOpen(e.currentTarget.open)}>
            <StudentLinkPanel student={student} logs={studentLogs} onRow={setLinkRow}/>
          </MoreItem>}''')
# 8 header links
rep('function App() {\n  const [students, setStudents] = useState([]);', 'function App() {\n  const drillsOn = useDrills();   // Studio K2\n  const [students, setStudents] = useState([]);')
rep('{" "}<a href="drills.html?teacher=1" className="pb-act quiet pb-mat-m"', '{" "}{drillsOn && <a href="drills.html?teacher=1" className="pb-act quiet pb-mat-m"')
rep('title="Chapters, toolbox, printable books and cut-outs">Materials ↗</a>{" "}', 'title="Chapters, toolbox, printable books and cut-outs">Materials ↗</a>}{" "}')
i = s.index('<a href="drills.html?teacher=1" className="pb-mat"'); j = s.index('</a>', i) + 4
s = s[:i] + '{drillsOn && ' + s[i:j] + '}' + s[j:]
open(dst, 'w', encoding='utf-8').write(s); print('ok')
