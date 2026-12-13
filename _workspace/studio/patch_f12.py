#!/usr/bin/env python3
"""Studio F12: fitting times, part A (her 12 Dec 22:00-22:06; Director's queue, "fitting times"). Exact-once replacements on
teacher-dashboard.html as committed in dd3c086 (F11 applied; md5 ad8f2452...). Usage: python3 patch_f12.py <in.html> <out.html>"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(sys.argv[1], encoding='utf-8').read()
R = []
def rep(old, new, tag): R.append((old, new, tag))

part = open(os.path.join(HERE, 'part_fit.js'), encoding='utf-8').read()
rep("function ScheduleView(", part + "function ScheduleView(", 'helpers')

# ── Schedule: state (before any early return) ──
rep("  const [menu, setMenu] = React.useState(null);   // Studio F11: the lesson menu\n",
    "  const [menu, setMenu] = React.useState(null);   // Studio F11: the lesson menu\n"
    "  const [fitIds, setFitIds] = React.useState(null);   // Studio F12: fitting times (null = off; else the chosen students' ids)\n"
    "  const [fitPick, setFitPick] = React.useState(null), [availFor, setAvailFor] = React.useState(null);\n", 'state')

# ── Schedule: the grid also spans the chosen people's available times ──
rep("""  const minTime = allTimes.length ? Math.max(0,   Math.floor((Math.min(...allTimes) - 30) / 60) * 60) : 8 * 60;
  const maxTime = allTimes.length ? Math.min(1440, Math.ceil((Math.max(...allTimes) + 90)  / 60) * 60) : 21 * 60;
""", """  let minTime = allTimes.length ? Math.max(0,   Math.floor((Math.min(...allTimes) - 30) / 60) * 60) : 8 * 60;
  let maxTime = allTimes.length ? Math.min(1440, Math.ceil((Math.max(...allTimes) + 90)  / 60) * 60) : 21 * 60;
  // Studio F12: while fitting, the grid also spans the chosen people's available and preferred times
  const fitOn = !!fitIds, fitPeople = fitOn ? fitIds.map(id => students.find(s => s.id === id)).filter(Boolean) : [];
  fitPeople.forEach(s => { const a = fitAvail(s);
    DAYS_ORDER.forEach(d => fitRuns(a.cells, d).forEach(r => { minTime = Math.min(minTime, Math.floor(r.from / 60) * 60); maxTime = Math.max(maxTime, Math.ceil(r.to / 60) * 60); }));
    a.pref.forEach(p => { const m = fitMin(p.time); minTime = Math.min(minTime, Math.floor(m / 60) * 60); maxTime = Math.max(maxTime, Math.ceil((m + 60) / 60) * 60); }); });
""", 'bounds')

# ── Schedule: in fitting mode an empty time lists who could take it ──
rep("""              setNewSlotPopover({ day, time:`${hh}:${mm}`, anchorX: e.clientX, anchorY: e.clientY });""",
    """              if (fitOn) { setFitPick({ day, time:`${hh}:${mm}`, anchorX: e.clientX, anchorY: e.clientY }); return; }   // Studio F12
              setNewSlotPopover({ day, time:`${hh}:${mm}`, anchorX: e.clientX, anchorY: e.clientY });""", 'click')

# ── Schedule: the overlay, one lane per chosen person ──
rep("""              {/* Now: a coral line across today at the current time */}""",
    """              {/* Studio F12: the chosen people's available times, one lane each; solid where she is free, pale where she has a lesson */}
              {fitPeople.map((s, k) => {
                const n = fitPeople.length, col = FIT_COLORS[k % FIT_COLORS.length], a = fitAvail(s);
                const lane = { left: `calc(${k * 100 / n}% + 2px)`, width: `calc(${100 / n}% - 4px)` }, segs = [];
                fitRuns(a.cells, day).forEach(r => { for (let m = r.from; m < r.to; m += 15) {
                  const free = fitClash(byDay[day], m, m + 15, s.id).length === 0, last = segs[segs.length - 1];
                  if (last && last.to === m && last.free === free) last.to = m + 15; else segs.push({ from: m, to: m + 15, free }); } });
                return (
                  <React.Fragment key={"fit-" + s.id}>
                    {segs.map((g, i) => <div key={i} data-fit-seg={s.id} data-free={g.free ? "1" : "0"} data-from={fitHHMM(g.from)} data-to={fitHHMM(g.to)} style={{position:"absolute", ...lane,
                      top:(g.from - minTime) / 60 * SLOT_H, height:(g.to - g.from) / 60 * SLOT_H, borderRadius:5, pointerEvents:"none",
                      background: g.free ? fitHexA(col, 0.30) : fitHexA(col, 0.07), border: g.free ? "1.5px solid " + fitHexA(col, 0.8) : "1px dashed " + fitHexA(col, 0.4)}}/>)}
                    {a.pref.map((p, i) => p.day !== day ? null : (
                      <span key={"p" + i} data-fit-pref={s.id} data-rank={i + 1} style={{position:"absolute", left:`calc(${(k + 1) * 100 / n}% - 20px)`, top:(fitMin(p.time) - minTime) / 60 * SLOT_H - 7,
                        width:17, height:17, borderRadius:"50%", background:col, color:"#fff", fontSize:10.5, fontWeight:800, display:"flex", alignItems:"center", justifyContent:"center",
                        pointerEvents:"none", zIndex:3, boxShadow:"0 0 0 2px #fffefa"}}>{i + 1}</span>))}
                  </React.Fragment>
                );
              })}

              {/* Now: a coral line across today at the current time */}""", 'overlay')

# ── Schedule: the Fitting times button and its panel above the week ──
rep("""      {/* ── Weekly calendar grid ── */}""",
    """      {/* ── Studio F12: fitting times ── */}
      <div style={{display:"flex", justifyContent:"flex-end", marginBottom:10}} className="no-print">
        <button className="pb-act" data-testid="fit-toggle" aria-pressed={fitOn ? "true" : "false"}
          style={fitOn ? {background:"#26296b", color:"#fff", borderColor:"#26296b"} : null}
          onClick={() => { setFitPick(null); setFitIds(fitOn ? null : students.filter(s => !s.test && (!s.lessonDay || s.notConfirmed) && fitHas(s)).sort((a, b) => (a.lessonDay ? 1 : 0) - (b.lessonDay ? 1 : 0) || a.name.localeCompare(b.name)).map(s => s.id)); }}>
          {fitOn ? "Close fitting times" : "Fitting times"}
        </button>
      </div>
      {fitOn ? <FitPanel students={students} ids={fitIds} setIds={setFitIds} onEdit={setAvailFor}/> : null}

      {/* ── Weekly calendar grid ── */}""", 'panel')

# ── Schedule: the pick list and the editor ──
rep("""      {/* ── Studio F11: the lesson menu ── */}""",
    """      {/* ── Studio F12: who could take this time; the available-times editor ── */}
      <FitPick pick={fitPick} students={students} byDay={byDay} onClose={() => setFitPick(null)}
        onOpenStudent={(s) => { setFitPick(null); onSelect(s); }}
        onAddHere={(pk) => { setFitPick(null); setNewSlotPopover({ day: pk.day, time: pk.time, anchorX: pk.anchorX, anchorY: pk.anchorY }); }}/>
      {availFor ? <AvailEditor student={students.find(s => s.id === availFor.id) || availFor} onClose={() => setAvailFor(null)}
        onSave={(av) => { onPatch(availFor, { avail: av }); setAvailFor(null); }}/> : null}

      {/* ── Studio F11: the lesson menu ── */}""", 'pick')

# ── Student page: their available times under the lesson line, with Edit ──
rep("""function StudentDetail({ student, logs, onLog, onEditLog, onDeleteLog, onMarkAttended, onBack, onEdit, onPause, onResume, onDelete, act, onStartLesson, lessonOn }) {
""", """function StudentDetail({ student, logs, onLog, onEditLog, onDeleteLog, onMarkAttended, onBack, onEdit, onPause, onResume, onDelete, act, onStartLesson, lessonOn, onPatch }) {
  const [availEd, setAvailEd] = React.useState(false);   // Studio F12
""", 'detail-sig')
rep("""              <button onClick={() => onEdit(student)} className="pb-act no-print" style={{padding:"3px 11px",fontSize:12.5}} data-testid="detail-edit">Edit</button>
            </div>
""", """              <button onClick={() => onEdit(student)} className="pb-act no-print" style={{padding:"3px 11px",fontSize:12.5}} data-testid="detail-edit">Edit</button>
            </div>
            {/* Studio F12: the family's available times and 1st-3rd choices */}
            <div className="flex flex-wrap items-center gap-x-2 gap-y-1 mt-1" data-testid="detail-avail" style={{fontSize:12.5, color:"#4a4d86"}}>
              {fitHas(student) ? <span>Available: {fitSummary(student).slice(0, 4).join(", ")}{fitSummary(student).length > 4 ? ", +" + (fitSummary(student).length - 4) + " more" : ""}{fitPrefText(student) ? (fitSummary(student).length ? " · " : "") + fitPrefText(student) : ""}</span>
                : <span>Available times: not marked</span>}
              {onPatch ? <button onClick={() => setAvailEd(true)} className="pb-act no-print" style={{padding:"2px 10px",fontSize:12}} data-testid="detail-avail-edit">{fitHas(student) ? "Edit times" : "Mark times"}</button> : null}
            </div>
            {availEd && onPatch ? <AvailEditor student={student} onClose={() => setAvailEd(false)} onSave={(av) => { onPatch(student, { avail: av }); setAvailEd(false); }}/> : null}
""", 'detail-avail')
rep("""            <StudentDetail
              student={liveStudent} logs={logs}
""", """            <StudentDetail
              student={liveStudent} logs={logs} onPatch={patchStudent}
""", 'detail-prop')

for old, new, tag in R:
    n = src.count(old)
    if n != 1: sys.exit(f"patch_f12: '{tag}' found {n} times (want exactly 1): not patched")
    src = src.replace(old, new)
open(sys.argv[2], 'w', encoding='utf-8').write(src)
print(f"patch_f12: {len(R)} replacements")
