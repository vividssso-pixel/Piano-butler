# Executed by patch_f11.py with `out` in scope: the Schedule, the student form and page, the Students list and App.
R2 = []
def rep2(old, new, tag): R2.append((old, new, tag))

# ── Schedule ──
rep2("""function ScheduleView({ students, logs, overrides, onLog, onAbsence, onSelect, onAdd, onSaveOverride, onDeleteOverride, onPermanentReschedule, onCreateSlot, onDeleteSlot, onCreateNewStudent, onDeleteStudent }) {
  const [weekOffset, setWeekOffset] = React.useState(0);""", """function ScheduleView({ students, logs, overrides, onLog, onAbsence, onSelect, onAdd, onSaveOverride, onDeleteOverride, onPermanentReschedule, onCreateSlot, onDeleteSlot, onCreateNewStudent, onDeleteStudent, onPatch, onSetLength }) {
  const [weekOffset, setWeekOffset] = React.useState(0);
  const studio = useStudioSettings();   // Studio F11: closed days
  const [menu, setMenu] = React.useState(null);   // Studio F11: the lesson menu""", 'sch-sig')
old_build = out[out.index("  // ── Build slots — apply weekly overrides ─────────────────────────────────"):out.index("  const byDay = {};\n  DAYS_ORDER.forEach(d => { byDay[d] = []; });")]
rep2(old_build, """  // ── Build slots — Studio F11: one week's lessons from sxWeekLessons (overrides, lengths, statuses, make-ups, one-offs) ──
  const wkAt = sxWeekAt(weekOffset);
  const weekAll = sxWeekLessons(students, weekOverrides, studio, currentWeekKey, wkAt.dateOf, weekOffset);
  const slots = weekAll.filter(x => !x.skipped);
  const skippedSlots = weekAll.filter(x => x.skipped); // slots hidden this week (skip override)
  const moveH = { onSaveOverride, onDeleteOverride, onPatch, onPermanentReschedule, onSetLength };

""", 'sch-build')
rep2("""            const count = byDay[day].length;
            const totalMins = byDay[day].reduce((sum, slot) => sum + (slot.dur||45), 0);""", """            const count = byDay[day].filter(x => !sxOff(x)).length;
            const totalMins = byDay[day].filter(x => !sxOff(x)).reduce((sum, slot) => sum + (slot.dur||45), 0);""", 'sch-count')
rep2("""                const isOffWeek = slot.fortnightly && !slot.fortActive;
""", """                const isOffWeek = slot.fortnightly && !slot.fortActive;
                const look = slot.st && SX_LOOK[slot.st], isHol = slot.st === "holiday", isAdd = slot.kind !== "regular", canDrag = !isHol && !isAdd;   // Studio F11
""", 'sch-look')
rep2("""                const todayStatus = !isToday ? null : todayLog ? (noLesson(todayLog) ? "absent" : "logged") : "pending";""",
     """                const todayStatus = !isToday || sxOff(slot) ? null : todayLog ? (noLesson(todayLog) ? "absent" : "logged") : "pending";""", 'sch-todaystatus')
rep2("""                    onClick={()=>{ onSelect(s); }}
                    onMouseDown={e=>{ if (!s.paused && !isOffWeek) onSlotMouseDown(e, slot); }}
                    style={{
                      position:"absolute", top: top+2, left:4, right:4, height: height-4,
                      borderRadius:8,
                      background: (isOffWeek || s.paused) ? "transparent" : slot.isOverridden ? "#fffefa" : todayStatus === "absent" ? "#fdf1ec" : "#ecebf5",
                      borderLeft:`3px solid ${(isOffWeek || s.paused) ? "#c9cae0" : todayStatus === "logged" ? "#2e8a6e" : todayStatus === "absent" ? "#e4572e" : "#26296b"}`,
                      outline: isPopoverOpen ? "2px solid #26296b" : slot.isOverridden ? "1.5px dashed #6d6f9c" : (isOffWeek || s.paused) ? "1px dashed #c9cae0" : "none",
                      opacity: (isOffWeek || s.paused) ? 0.5 : 1,""", """                    onClick={()=>{ setMenu(slot); }}
                    onMouseDown={e=>{ if (!s.paused && !isOffWeek && canDrag) onSlotMouseDown(e, slot); }}
                    style={{
                      position:"absolute", top: top+2, left:4, right:4, height: height-4,
                      borderRadius:8,
                      background: (isOffWeek || s.paused) ? "transparent" : look ? look.bg : todayStatus === "absent" ? "#fdf1ec" : "#ecebf5",
                      border: look && !isOffWeek && !s.paused ? "1.5px solid " + look.line : "none",
                      borderLeft:`3px solid ${(isOffWeek || s.paused) ? "#c9cae0" : look ? look.line : todayStatus === "logged" ? "#2e8a6e" : todayStatus === "absent" ? "#e4572e" : "#26296b"}`,
                      outline: isPopoverOpen ? "2px solid #26296b" : slot.notConf ? "1.5px dashed #26296b" : (isOffWeek || s.paused) ? "1px dashed #c9cae0" : "none",
                      outlineOffset: slot.notConf && !isPopoverOpen ? 1 : 0,
                      opacity: (isOffWeek || s.paused) ? 0.5 : isHol ? 0.7 : 1,""", 'sch-style')
rep2("""                      cursor: s.paused || isOffWeek ? "default" : "grab",""", """                      cursor: s.paused || isOffWeek || !canDrag ? "pointer" : "grab",""", 'sch-cursor')
rep2("""                    data-status={s.paused ? "paused" : isOffWeek ? "off-week" : (todayStatus || "")} data-moved={slot.isOverridden ? "1" : "0"}""",
     """                    data-status={s.paused ? "paused" : isOffWeek ? "off-week" : (todayStatus || "")} data-moved={slot.isOverridden ? "1" : "0"} data-sx={slot.st || ""} data-kind={slot.kind} data-notconf={slot.notConf ? "1" : "0"} data-date={slot.date}""", 'sch-data')
rep2("""                        textDecoration: todayStatus === "absent" ? "line-through" : "none",""", """                        textDecoration: todayStatus === "absent" || slot.st === "cant" ? "line-through" : "none",""", 'sch-strike')
rep2("""                      {!s.paused && !isOffWeek && (
                        <button
                          title="Reschedule\"""", """                      {!s.paused && !isOffWeek && canDrag && (
                        <button
                          title="Reschedule\"""", 'sch-pencil')
rep2("""                      {slot.isOverridden && (
                        <button title="Revert this slot\"""", """                      {slot.isOverridden && !isAdd && (
                        <button title="Revert this slot\"""", 'sch-revert')
rep2("""                      {!s.paused && !isOffWeek && !slot.isOverridden && (
                        <button title="Remove lesson\"""", """                      {!s.paused && !isOffWeek && !slot.isOverridden && canDrag && (
                        <button title="Remove lesson\"""", 'sch-skip')
rep2("""                        {fmtTime(slot.time)}, {safeDur} min{isOffWeek ? ", off week" : ""}
                        {slot.isOverridden && <span style={{marginLeft:4}}>moved</span>}
                      </span>
                    )}""", """                        {fmtTime(slot.time)}{(look || slot.notConf) && !isOffWeek && !s.paused && height < 56 ? null : <>, {safeDur} min</>}{isOffWeek ? ", off week" : ""}
                        {(look || slot.notConf) && !isOffWeek && !s.paused && height < 56 ? <b data-testid="slot-word" style={{color: look ? look.ink : "#34377b"}}> · {look ? look.word : "Not confirmed"}{look && slot.notConf ? ", not confirmed" : ""}</b> : null}
                      </span>
                    )}
                    {/* Studio F11: the status in a word (never colour alone); on a short slot it sits on the time line above */}
                    {!isOffWeek && !s.paused && (look || slot.notConf) && !isTiny && height >= 56 && (
                      <span data-testid="slot-word" style={{fontSize:"9.5px",fontWeight:800,lineHeight:"1.2",whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",maxWidth:"100%"}}>
                        {look ? <span style={{color:look.ink}}>{look.word}</span> : null}{look && slot.notConf ? <span style={{color:"#6d6f9c"}}> · </span> : null}{slot.notConf ? <span style={{color:"#34377b"}}>Not confirmed</span> : null}
                      </span>
                    )}""", 'sch-word')
rep2("""          <p className="text-sm font-semibold text-slate-500 mb-2">No lesson day yet ({unscheduled.length})</p>""",
     """          <p className="text-sm font-semibold text-slate-500 mb-2" data-testid="sch-waiting">Waiting: no lesson time yet ({unscheduled.length})</p>""", 'sch-waiting')
rep2("""  const unscheduled = students.filter(s => !s.lessonDay);""", """  const unscheduled = students.filter(s => !s.lessonDay && !s.test);""", 'sch-unsched')
# the reschedule popover's handlers go through sxApplyMove (moves and lengths)
rep2("""        onWeekOnly={({ toDay, toTime, weekKey: targetKey }) => {
          // Single-week override — use week from popover's week picker (may differ from currentWeekKey)
          const studentId = activePopover.slot.student.id;
          const slotIdx   = activePopover.slot.slotIdx;
          const wk = targetKey || currentWeekKey;
          if (onSaveOverride) onSaveOverride({ weekKey: wk, studentId, slotIdx, day: toDay, time: toTime });
          setActivePopover(null);
        }}
        onFromWeek={({ toDay, toTime, fromWeek: targetKey }) => {
          // "From this week onwards" permanent override
          const fw = targetKey || currentWeekKey;
          if (!fw) { alert("Could not determine week — please try again."); return; }
          if (onSaveOverride) onSaveOverride({
            weekKey: null,
            fromWeek: fw,
            studentId: activePopover.slot.student.id,
            slotIdx: activePopover.slot.slotIdx,
            day: toDay, time: toTime,
          });
          setActivePopover(null);
        }}
        onAllTime={({ toDay, toTime }) => {
          // Change lesson_day/lesson_time directly (affects all weeks past+future)
          if (onPermanentReschedule) {
            onPermanentReschedule({ student: activePopover.slot.student, slotIdx: activePopover.slot.slotIdx, toDay, toTime });
          }
          if (onDeleteOverride) onDeleteOverride(activePopover.overrideKey);
          setActivePopover(null);
        }}""", """        onWeekOnly={(v) => {
          // Single-week override — use week from popover's week picker (may differ from currentWeekKey); Studio F11: and the length
          sxApplyMove("week", activePopover.slot, { ...v, weekKey: v.weekKey || currentWeekKey }, moveH);
          setActivePopover(null);
        }}
        onFromWeek={(v) => {
          // "From this week onwards" permanent override; Studio F11: and the length from that week on
          sxApplyMove("from", activePopover.slot, { ...v, fromWeek: v.fromWeek || currentWeekKey }, moveH);
          setActivePopover(null);
        }}
        onAllTime={(v) => {
          // Change lesson_day/lesson_time directly (affects all weeks past+future); Studio F11: and the usual length
          sxApplyMove("all", activePopover.slot, v, moveH);
          if (v.moved && onDeleteOverride && !activePopover.slot.exact) onDeleteOverride(activePopover.overrideKey);
          setActivePopover(null);
        }}""", 'sch-rs-handlers')
rep2("""          const slotIdx = s.lessonDay ? 2 : 1;
          if (weekOnly) {
            // Store as a week override only — does not modify the student's regular slot
            if (onSaveOverride) onSaveOverride({
              weekKey: currentWeekKey,
              studentId: s.id,
              slotIdx,
              day,
              time,
            });
          } else {""", """          const slotIdx = s.lessonDay ? 2 : 1;
          if (weekOnly) {
            // Studio F11: a one-off lesson that week only (students.extra sched.add); the regular slot is untouched
            if (onPatch) onPatch(s, base => ({ sched: sxAddItem(base, { kind: "oneoff", date: wkAt.dateOf(day), time, dur }) }));
          } else {""", 'sch-oneoff')
rep2("""      {/* ── Skip confirm popover ── */}""", """      {/* ── Studio F11: the lesson menu ── */}
      <SlotMenu item={menu} studio={studio} onClose={() => setMenu(null)} onOpenStudent={onSelect} onPatch={onPatch} onDeleteOverride={onDeleteOverride}
        onMove={(it) => setActivePopover({ overrideKey: it.overrideKey, slot: it, fromDay: it.day, fromTime: it.time, calendarWeekOffset: weekOffset,
          anchorRect: { left: Math.max(8, innerWidth / 2 - 160) + 328, right: Math.max(8, innerWidth / 2 - 160) - 8, top: 70 } })}/>

      {/* ── Skip confirm popover ── */}""", 'sch-menu')

rep2('''                <span style={{display:"block", fontSize:11, color:"#6d6f9c", marginTop:2}}>{count ? `${count} lesson${count!==1?"s":""}, ${timeStr}` : "No lessons"}</span>''', '''                <span style={{display:"block", fontSize:11, color:"#6d6f9c", marginTop:2}}>{count ? `${count} lesson${count!==1?"s":""}, ${timeStr}` : byDay[day].some(x => x.st === "holiday") ? "Holiday" : "No lessons"}</span>''', 'sch-dayhol')

# ── Student form: Not confirmed; Waiting ──
rep2("""                <option value="">— No lesson time yet —</option>""", """                <option value="">— Waiting: no lesson time yet —</option>""", 'sm-waiting')
rep2("""            {/* Studio F8: what each lesson costs and how the family pays */}""", """            {/* Studio F11: not confirmed yet (her 21:42) */}
            <label className="flex items-center gap-2 text-sm mb-2" style={{color:"#26296b"}}>
              <input type="checkbox" checked={!!f.notConfirmed} onChange={e => set("notConfirmed", e.target.checked || undefined)} style={{accentColor:"#26296b"}} data-testid="sm-notconf"/>
              Not confirmed yet <span className="text-xs" style={{color:"#9a9cc0"}}>(dashed on the Schedule; its own subtotal in By month)</span>
            </label>
            {/* Studio F8: what each lesson costs and how the family pays */}""", 'sm-notconf')

# ── Student page: when, how long, and Edit at the top ──
rep2("""            <p className="text-sm text-slate-400">{[gradeLabel(student), student.lessonDay ? student.lessonDay.slice(0,3) + "s " + fmtTime(student.lessonTime) : null, isExamStudent(student) && student.examDate ? "exam " + fmtShort(student.examDate) : null].filter(Boolean).join(" · ")}</p>""",
     """            <p className="text-sm text-slate-400">{[gradeLabel(student), isExamStudent(student) && student.examDate ? "exam " + fmtShort(student.examDate) : null].filter(Boolean).join(" · ")}</p>
            {/* Studio F11: lesson day(s), time(s) and length(s) at the top, with Edit beside them (her 21:18-21:27) */}
            <div className="flex flex-wrap items-center gap-x-3 gap-y-1 mt-1" data-testid="detail-when">
              {student.lessonDay ? <span className="text-sm font-semibold" style={{color:"#26296b"}} data-testid="detail-slot1">{student.lessonDay}s {fmtTime(student.lessonTime)} · {sxDur(student, sxWeekAt(0).weekKey, 1)} min{student.lessonsPerWeek === "fortnightly" ? " · fortnightly" : ""}</span>
                : <span className="text-sm font-semibold" style={{color:"#6d6f9c"}} data-testid="detail-waiting">Waiting: no lesson time yet</span>}
              {student.lessonsPerWeek == 2 && student.lessonDay2 ? <span className="text-sm font-semibold" style={{color:"#26296b"}} data-testid="detail-slot2">{student.lessonDay2}s {fmtTime(student.lessonTime2)} · {sxDur(student, sxWeekAt(0).weekKey, 2)} min</span> : null}
              {student.notConfirmed ? <SxTag notConf small/> : null}
              <button onClick={() => onEdit(student)} className="pb-act no-print" style={{padding:"3px 11px",fontSize:12.5}} data-testid="detail-edit">Edit</button>
            </div>""", 'detail-when')

# ── Students list: Waiting ──
rep2("""                {filtered.map(s=>(
                  <StudentCard key={s.id} student={s} logs={logs} act={roster[s.id]}
                    onLog={setLogging} onSelect={selectStudent}/>
                ))}""", """                {filtered.filter(s => s.lessonDay || s.test || s.paused).map(s=>(
                  <StudentCard key={s.id} student={s} logs={logs} act={roster[s.id]}
                    onLog={setLogging} onSelect={selectStudent}/>
                ))}""", 'list-main')
rep2("""              </div>
            )}
          </>
        )}

        {/* Detail view""", """              </div>
            )}
            {/* Studio F11: students with no lesson time yet, together under Waiting; a time in Edit moves them up */}
            {(() => { const waiting = filtered.filter(s => !s.lessonDay && !s.test && !s.paused); return waiting.length ? (
              <div className="mt-7" data-testid="waiting">
                <p className="text-sm font-bold mb-2" style={{color:"#26296b"}}>Waiting <span style={{fontWeight:500,color:"#6d6f9c"}}>· no lesson time yet ({waiting.length}). Give a time in Edit and they move up.</span></p>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                  {waiting.map(s => <StudentCard key={s.id} student={s} logs={logs} act={roster[s.id]} onLog={setLogging} onSelect={selectStudent}/>)}
                </div>
              </div>) : null; })()}
          </>
        )}

        {/* Detail view""", 'list-waiting')

# ── App: the length setter and the new props ──
rep2("""  // ── Create / Delete slot ─────────────────────────────────────────────────""", """  // Studio F11: the usual length of a lesson (slot 1 is the lesson_dur column, slot 2 in extra)
  const setLength = async (s, slotIdx, dur) => {
    if (!(+dur > 0)) return;
    if (slotIdx === 2) return patchStudent(s, { lessonDuration2: +dur });
    const { data, error } = await _supabase.from("students").update({ lesson_dur: +dur }).eq("id", s.id).select().single();
    if (error) { alert("Could not save the length: " + error.message); return; }
    const u = rowToStudent(data);
    setStudents(p => p.map(x => x.id === u.id ? u : x));
    if (selected?.id === u.id) setSelected(u);
  };

  // ── Create / Delete slot ─────────────────────────────────────────────────""", 'app-setlength')
rep2("""<NameChips students={students} logs={logs} current={null} onPick=""", """<NameChips students={students} logs={logs} overrides={overrides} current={null} onPick=""", 'app-chips')
rep2("""            onDeleteLog={deleteLog}
            onMarkAttended={markAttended}
          />
        )}

        {/* Fees tab (Studio F5) */}""", """            onDeleteLog={deleteLog}
            onMarkAttended={markAttended}
            overrides={overrides} onSaveOverride={saveOverride} onDeleteOverride={deleteOverride}
            onPatch={patchStudent} onPermanentReschedule={handlePermanentReschedule} onSetLength={setLength}
          />
        )}

        {/* Fees tab (Studio F5) */}""", 'app-today')
rep2("""            onDeleteStudent={_doDeleteStudent}
          />""", """            onDeleteStudent={_doDeleteStudent}
            onPatch={patchStudent} onSetLength={setLength}
          />""", 'app-schedule')

for old, new, tag in R2:
    n = out.count(old)
    if n != 1: sys.exit(f'{tag}: expected once, found {n}')
    out = out.replace(old, new)
