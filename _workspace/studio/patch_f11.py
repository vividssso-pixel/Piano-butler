#!/usr/bin/env python3
"""Studio F11: ease of use (her 12 Dec 21:18-21:54; Director's note 23:43). Exact-once replacements on teacher-dashboard.html
as committed in 6dbd7b6 (F10 + F9 applied). Usage: python3 patch_f11.py <in.html> <out.html>"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(sys.argv[1], encoding='utf-8').read()
R = []
def rep(old, new, tag): R.append((old, new, tag))

helpers = open(os.path.join(HERE, 'part_helpers.js'), encoding='utf-8').read()
rep("/* Studio F8: fees by month. A slot's lesson dates", helpers + "/* Studio F8: fees by month. A slot's lesson dates", 'helpers')

# ── fees: closed days by the lesson's real date, Lesson anyway; one-offs counted ──
rep("    if (!inTerm(regYmd) || hol.includes(regYmd)) continue;\n", "    if (!inTerm(regYmd)) continue;\n", 'fee-hol-1')
rep("    if (at.slice(0, 7) === ym) out.push(at);\n",
    "    if (hol.includes(at) && !((sxW(s, wk, slot) || {}).st === \"anyway\")) continue;   // Studio F11: a closed day is out unless \"Lesson anyway\"\n    if (at.slice(0, 7) === ym) out.push(at);\n", 'fee-hol-2')
rep("  const d1 = feeMonthSlot(s, 1, ym, studio, overrides), d2 = feeMonthSlot(s, 2, ym, studio, overrides);",
    "  // Studio F11: a one-off lesson counts at the 1st rate; a make-up does not count (it replaces a lesson)\n"
    "  const d1 = feeMonthSlot(s, 1, ym, studio, overrides).concat(sxAdds(s).filter(a => a.kind !== \"makeup\" && a.date.slice(0, 7) === ym).map(a => a.date)).sort(), d2 = feeMonthSlot(s, 2, ym, studio, overrides);",
    'fee-oneoff')

# ── By month: not-confirmed subtotal; Waiting ──
rep("""        <span>All <b data-testid="month-all">{feeMoney(tot(() => true))}</b></span>
""", """        <span>All <b data-testid="month-all">{feeMoney(tot(() => true))}</b></span>
        {active.some(x => x.s.notConfirmed) ? <span data-testid="month-notconf-line">Confirmed <b data-testid="month-confirmed">{feeMoney(tot(x => !x.s.notConfirmed))}</b> · Not confirmed <b data-testid="month-notconf">{feeMoney(tot(x => x.s.notConfirmed))}</b></span> : null}
""", 'month-notconf')
rep("""{x.s.lessonsPerWeek === "fortnightly" ? ", fortnightly" : ""}</div></td>""",
    """{x.s.lessonsPerWeek === "fortnightly" ? ", fortnightly" : ""}{x.s.notConfirmed ? " · Not confirmed" : ""}</div></td>""", 'month-row-notconf')
rep("""{s.paused ? "Paused" : "No lesson time yet"}</div></td>""", """{s.paused ? "Paused" : "Waiting: no lesson time yet"}</div></td>""", 'month-waiting')

rep("""  const active = real.filter(s => !s.paused && s.lessonDay).map(""", """  const oneoffIn = (s) => sxAdds(s).some(a => a.kind !== "makeup" && a.date.slice(0, 7) === ym);   // Studio F11: a Waiting student with a one-off lesson
  const active = real.filter(s => !s.paused && (s.lessonDay || oneoffIn(s))).map(""", 'month-active')
rep("""  const other = real.filter(s => s.paused || !s.lessonDay)""", """  const other = real.filter(s => s.paused || (!s.lessonDay && !oneoffIn(s)))""", 'month-other')

# ── Studio office: names that tell two students apart ──
rep("""  const names = (list) => list.slice(0, 6).map(r => firstNameOf(r.s.name)).join(", ")""",
    """  const cn = sxChipNames(students), names = (list) => list.slice(0, 6).map(r => cn[r.s.id]).join(", ")""", 'office-names')

# ── Name chips: this week's real lessons; names never alike ──
rep("""function NameChips({ students, logs, onPick, current }) {
  const dn = ["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"][new Date().getDay()], today = todayStr();
  const todays = [];
  students.filter(s => !s.paused && !s.test).forEach(s => {
    const fortOk = s.lessonsPerWeek !== "fortnightly" || isFortnightWeek(s.startDate);
    if (s.lessonDay === dn && fortOk) todays.push({ s, t: s.lessonTime || "09:00", tag: fmtTime(s.lessonTime || "09:00") });
    if (s.lessonsPerWeek === 2 && s.lessonDay2 === dn) todays.push({ s, t: s.lessonTime2 || "09:00", tag: fmtTime(s.lessonTime2 || "09:00") });
  });""", """function NameChips({ students, logs, onPick, current, overrides }) {
  const today = todayStr(), studio = useStudioSettings(), cn = sxChipNames(students), wa = sxWeekAt(0);
  const todays = [];
  // Studio F11: today's lessons as the Schedule has them (moves, make-ups, one-offs; closed days and can't-comes left out)
  sxWeekLessons(students.filter(s => !s.paused), overrides, studio, wa.weekKey, wa.dateOf, 0)
    .filter(x => x.date === today && x.fortActive && !x.skipped && !sxOff(x))
    .forEach(x => todays.push({ s: x.student, t: x.time, tag: fmtTime(x.time) }));""", 'chips-1')
rep("""      {firstNameOf(s.name)}{tag ? <span style={{fontWeight:600, opacity:0.7, marginLeft:5, fontSize:12}}>{tag}</span> : null}</button>);""",
    """      {cn[s.id] || firstNameOf(s.name)}{tag ? <span style={{fontWeight:600, opacity:0.7, marginLeft:5, fontSize:12}}>{tag}</span> : null}</button>);""", 'chips-2')

# ── Today: the week's real lessons, statuses, one menu ──
rep("""function TodayView({ students, logs, roster, onLog, onAbsence, onSelect, onDeleteLog, onMarkAttended }) {""",
    """function TodayView({ students, logs, roster, onLog, onAbsence, onSelect, onDeleteLog, onMarkAttended, overrides, onSaveOverride, onDeleteOverride, onPatch, onPermanentReschedule, onSetLength }) {
  const studio = useStudioSettings();   // Studio F11
  const [menu, setMenu] = React.useState(null), [moving, setMoving] = React.useState(null);""", 'today-sig')
rep("""  // Today's lessons -- paused students are listed too (faded)
  const slots = [];
  students.forEach(s => {
    if (s.test) return;   // Dashboard D6: the test student has no lesson day
    const isFort = s.lessonsPerWeek === "fortnightly";
    const fortOk = !isFort || isFortnightWeek(s.startDate);
    if (s.lessonDay === todayName && fortOk) slots.push({ student:s, time: s.lessonTime||"09:00", dur: s.lessonDuration||45 });
    if (s.lessonsPerWeek===2 && s.lessonDay2===todayName) slots.push({ student:s, time: s.lessonTime2||"09:00", dur: s.lessonDuration2||s.lessonDuration||45 });
  });
  slots.sort((a,b) => a.time.localeCompare(b.time));
""", """  // Today's lessons -- paused students are listed too (faded). Studio F11: as the Schedule has them this week (moves, lengths,
  // make-ups, one-offs, closed days, can't-comes); a lesson the teacher took off the schedule is not listed.
  const wa = sxWeekAt(0), today0 = todayStr();
  const slots = sxWeekLessons(students, overrides, studio, wa.weekKey, wa.dateOf, 0).filter(x => x.date === today0 && x.fortActive && !x.skipped);
  slots.sort((a,b) => a.time.localeCompare(b.time));
  const moveH = { onSaveOverride, onDeleteOverride, onPatch, onPermanentReschedule, onSetLength };
""", 'today-slots')
rep("""  const nextIdx = slots.findIndex(sl => statusOf(sl.student) === "pending" && toMin(sl.time) + sl.dur > nowMin);
  const n = (st) => slots.filter(sl => statusOf(sl.student) === st).length;
  const active = slots.length - n("paused");""", """  const nextIdx = slots.findIndex(sl => statusOf(sl.student) === "pending" && !sxOff(sl) && toMin(sl.time) + sl.dur > nowMin);
  const n = (st) => slots.filter(sl => !sxOff(sl) && statusOf(sl.student) === st).length;
  const active = slots.filter(sl => !sxOff(sl)).length - n("paused");""", 'today-counts')
rep("""    if (slots.some(sl => !sl.student.paused) || makeups.length) return null;""",
    """    if (slots.some(sl => !sl.student.paused && !sxOff(sl)) || makeups.length) return null;""", 'today-nextlater')
rep("""            const meta = [gradeLabel(s)];   // Dashboard D1: the plan phase is on the student page
            return (
              <div key={i} className="pb-row" data-lesson-row="1" data-status={status} data-next={isNext ? "1" : "0"}>""",
    """            const meta = [gradeLabel(s)];   // Dashboard D1: the plan phase is on the student page
            const off = sxOff(slot), look = slot.st && SX_LOOK[slot.st];
            return (
              <div key={i} className="pb-row" data-lesson-row="1" data-status={status} data-next={isNext ? "1" : "0"} data-sx={slot.st || ""} data-kind={slot.kind}
                style={look ? { background: look.bg, boxShadow: "inset 3px 0 0 " + look.line, opacity: slot.st === "holiday" ? 0.75 : 1 } : undefined}>""", 'today-row')
rep("""                  <button className="pb-name" onClick={()=>onSelect(s)} title={"Open " + s.name}>{s.name}</button>
                  <p className="pb-meta">
                    {meta.join(", ")}""", """                  <button className="pb-name" onClick={()=>onSelect(s)} title={"Open " + s.name}>{s.name}</button>
                  {(slot.st || slot.notConf) ? <div style={{margin:"3px 0 1px"}}><SxTag st={slot.st} notConf={slot.notConf} small/></div> : null}
                  <p className="pb-meta">
                    {meta.join(", ")}""", 'today-tag')
rep("""                <div className="pb-acts">
                  {status === "paused" && <span className="pb-tag">Paused</span>}
                  {status === "pending" && (<>""", """                <div className="pb-acts">
                  {status !== "paused" && <button onClick={()=>setMenu(slot)} className="pb-act quiet" data-testid="today-change" title="Move, can't come, make-up">Change ▾</button>}
                  {status === "paused" && <span className="pb-tag">Paused</span>}
                  {status === "pending" && !off && (<>""", 'today-acts')
rep("""              </div>
            );
          })}
          {makeups.map(({ log, student: s }) => {""", """              </div>
            );
          })}
          <SlotMenu item={menu} studio={studio} onClose={() => setMenu(null)} onOpenStudent={onSelect} onPatch={onPatch} onDeleteOverride={onDeleteOverride}
            onMove={(it) => setMoving({ overrideKey: it.overrideKey, slot: it, fromDay: it.day, fromTime: it.time, calendarWeekOffset: 0, anchorRect: { left: Math.max(8, innerWidth / 2 - 160) + 328, right: Math.max(8, innerWidth / 2 - 160) - 8, top: 70 } })}/>
          <ReschedulePopover activePopover={moving} weekOverrides={overrides || {}} onCancel={() => setMoving(null)}
            onWeekOnly={(v) => { sxApplyMove("week", moving.slot, v, moveH); setMoving(null); }}
            onFromWeek={(v) => { sxApplyMove("from", moving.slot, v, moveH); setMoving(null); }}
            onAllTime={(v) => { sxApplyMove("all", moving.slot, v, moveH); setMoving(null); }}
            onReset={() => { onDeleteOverride(moving.slot.exact ? moving.slot.overrideKey : moving.slot.effKey); setMoving(null); }}/>
          {makeups.map(({ log, student: s }) => {""", 'today-menu')

# ── Reschedule popover: the lesson's length too (15-minute steps or any number) ──
rep("""  const [targetWeekOffset, setTargetWeekOffset] = React.useState(0);
  const popRef = React.useRef(null);
  const [pos, setPos] = React.useState({ left: 0, top: 0 });

  // Sync when a NEW slot is opened (overrideKey changes) — also reset week offset
  React.useEffect(() => {
    if (activePopover) {
      setEditDay(activePopover.toDay  || activePopover.fromDay);
      setEditTime(activePopover.toTime || activePopover.fromTime);
      setTargetWeekOffset(0);
    }
  }, [activePopover?.overrideKey]);""", """  const [targetWeekOffset, setTargetWeekOffset] = React.useState(0);
  const [editDur, setEditDur] = React.useState(() => (activePopover && activePopover.slot && activePopover.slot.dur) || 45);   // Studio F11
  const popRef = React.useRef(null);
  const [pos, setPos] = React.useState({ left: 0, top: 0 });

  // Sync when a NEW slot is opened (overrideKey changes) — also reset week offset
  React.useEffect(() => {
    if (activePopover) {
      setEditDay(activePopover.toDay  || activePopover.fromDay);
      setEditTime(activePopover.toTime || activePopover.fromTime);
      setTargetWeekOffset(0);
      setEditDur((activePopover.slot && activePopover.slot.dur) || 45);
    }
  }, [activePopover?.overrideKey, activePopover]);""", 'rs-state')
rep("""  }, [activePopover, editDay, editTime, targetWeekOffset]);""", """  }, [activePopover, editDay, editTime, targetWeekOffset, editDur]);""", 'rs-pos')
rep("""  const endTime = minsToTime(timeToMins(editTime) + dur);
  const changed = editDay !== fromDay || editTime !== fromTime || targetWeekOffset !== 0;

  // Pass edited values back to handlers — include targetWeekKey
  const handleWeekOnly  = () => onWeekOnly({ toDay: editDay, toTime: editTime, weekKey: targetWeekKey });
  const handleFromWeek  = () => onFromWeek && onFromWeek({ toDay: editDay, toTime: editTime, fromWeek: targetWeekKey });
  const handleAllTime   = () => onAllTime  && onAllTime({ toDay: editDay, toTime: editTime });""",
"""  const endTime = minsToTime(timeToMins(editTime) + (+editDur || dur));
  const moved = editDay !== fromDay || editTime !== fromTime || targetWeekOffset !== 0;
  const durChanged = +editDur > 0 && +editDur !== dur;   // Studio F11: the length
  const changed = moved || durChanged;

  // Pass edited values back to handlers — include targetWeekKey
  const extra = { dur: +editDur, moved, durChanged };
  const handleWeekOnly  = () => onWeekOnly({ toDay: editDay, toTime: editTime, weekKey: targetWeekKey, ...extra });
  const handleFromWeek  = () => onFromWeek && onFromWeek({ toDay: editDay, toTime: editTime, fromWeek: targetWeekKey, ...extra });
  const handleAllTime   = () => onAllTime  && onAllTime({ toDay: editDay, toTime: editTime, ...extra });""", 'rs-handlers')
rep("""            <p style={{fontSize:12, color:"#62649a", margin:"3px 0 0"}}>{studentName} · {dur}min</p>""",
    """            <p style={{fontSize:12, color:"#62649a", margin:"3px 0 0"}}>{studentName} · {+editDur || dur} min{+editDur !== dur ? " (was " + dur + ")" : ""}</p>""", 'rs-title')
rep("""        <hr style={{border:"none", borderTop:"1px solid #f1ebdb", margin:"0 -4px"}}/>

        {/* ── Save options ── */}""", """        {/* ── Length (Studio F11): 15-minute steps or any number ── */}
        <div data-testid="rs-length">
          <p style={{fontSize:11, fontWeight:700, color:"#7a7ca6", textTransform:"uppercase", letterSpacing:"0.06em", margin:"0 0 6px"}}>Length</p>
          <div style={{display:"flex", gap:4, flexWrap:"wrap", alignItems:"center"}}>
            {[15, 30, 45, 60, 75, 90].map(m => (
              <button key={m} type="button" onClick={() => setEditDur(m)} aria-pressed={+editDur === m} data-testid={"rs-dur-" + m}
                style={{padding:"5px 9px", borderRadius:8, fontSize:12, fontWeight:700, cursor:"pointer", border:"1.5px solid " + (+editDur === m ? "#26296b" : "#e9e2d2"),
                  background: +editDur === m ? "#26296b" : "#faf6ec", color: +editDur === m ? "#fff" : "#4a4d86"}}>{m}</button>
            ))}
            <input type="number" min="5" max="240" step="5" value={editDur} onChange={e => setEditDur(e.target.value === "" ? "" : +e.target.value)} aria-label="Minutes" data-testid="rs-dur-custom"
              style={{width:62, padding:"5px 6px", borderRadius:8, border:"1.5px solid #e9e2d2", fontSize:12, fontWeight:700, color:"#26296b"}}/>
            <span style={{fontSize:11, color:"#7a7ca6"}}>min, ends {fmtTime(endTime)}</span>
          </div>
        </div>

        <hr style={{border:"none", borderTop:"1px solid #f1ebdb", margin:"0 -4px"}}/>

        {/* ── Save options ── */}""", 'rs-length')
rep("""              { onClick: handleFromWeek, emoji:"", title:"From this week onwards", sub:"Previous weeks stay unchanged" },
              { onClick: handleAllTime,  emoji:"", title:"All weeks",              sub:"Applies to past and future" },
            ].map(opt => (
              <button key={opt.title} onClick={opt.onClick} style={{""", """              { onClick: handleFromWeek, emoji:"", title:"From this week onwards", sub:"Previous weeks stay unchanged" },
              { onClick: handleAllTime,  emoji:"", title:"All weeks",              sub:"Applies to past and future" },
            ].map(opt => (
              <button key={opt.title} onClick={opt.onClick} data-testid={"rs-save-" + opt.title.split(" ")[0].toLowerCase()} style={{""", 'rs-testids')
rep("""            Change the day or time above to see save options""", """            Change the day, time or length above to see save options""", 'rs-hint')

# ── Add lesson popover: "this week only" becomes a one-off lesson ──
rep("""              This week only
              <span style={{display:"block", fontSize:11, fontWeight:400, color:"#7a7ca6", marginTop:1}}>
                Won't appear from next week
              </span>""", """              One-off lesson (this week only)
              <span style={{display:"block", fontSize:11, fontWeight:400, color:"#7a7ca6", marginTop:1}}>
                Shown as “One-off”; on that month’s invoice
              </span>""", 'create-oneoff-label')

out = src
for old, new, tag in R:
    n = out.count(old)
    if n != 1: sys.exit(f'{tag}: expected once, found {n}')
    out = out.replace(old, new)
# Schedule and App parts follow in patch_f11b.py-style blocks appended below
exec(open(os.path.join(HERE, 'part_schedule.py'), encoding='utf-8').read())
open(sys.argv[2], 'w', encoding='utf-8').write(out)
print('patched', len(R) + len(R2), 'places')
