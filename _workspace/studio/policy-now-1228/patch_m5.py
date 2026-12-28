# Studio M5: the fresh reviewer's points on M1-M4 (29 Dec 00:50).
# B1 a change request: "Move it in the Week" opens Schedule › Week at that lesson's week (drag or ✎ there as usual).
# B2 a Yes: "Set <day> <time> from <date>" sets it (from that week on: the dashboard's own "from this week" move;
#    a Waiting student: their lesson time), then the card clears. "Done" stays for a no.
# 8 To do above the name chips, with its label; 16 the student card: one scheduling button; 17-18 Families wording;
# 19 "4 days before" in place of "100 hours before".
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:80]); s = s.replace(a, b)
# B1
rep('''                  <button className="pb-act primary" disabled={busy === r.id} data-testid="request-done" onClick={() => setStatus(r, "done")}>Done</button>
                </div>''', '''                  {r.kind === "move" && s ? <button className="pb-act primary" data-testid="request-week" onClick={() => window.dispatchEvent(new CustomEvent("pb-go", { detail: { tab: "schedule", part: "week", date: p.ymd } }))}>Move it in the Week ›</button> : null}
                  <button className={"pb-act" + (r.kind === "move" && s ? "" : " primary")} disabled={busy === r.id} data-testid="request-done" onClick={() => setStatus(r, "done")}>Done</button>
                </div>''')
rep('''Sent {reqAgo(r.created_at)} · {Math.floor(+r.hours_before)} hours before the lesson</div>''',
    '''Sent {reqAgo(r.created_at)} · {+r.hours_before >= 48 ? Math.floor(+r.hours_before / 24) + " days" : Math.floor(+r.hours_before) + " hours"} before the lesson</div>''')
rep('''  const [weekOffset, setWeekOffset] = React.useState(0);''', '''  const [weekOffset, setWeekOffset] = React.useState(() => {   // Studio M5: opened from a request: that lesson's week
    const d = window.__pbWeekDate; window.__pbWeekDate = null;
    if (!d || !/^\\d{4}-\\d{2}-\\d{2}$/.test(d)) return 0;
    const mon = (x) => { const t = new Date(x); t.setHours(12, 0, 0, 0); t.setDate(t.getDate() - ((t.getDay() + 6) % 7)); return t; };
    return Math.round((mon(new Date(d + "T12:00:00")) - mon(new Date())) / (7 * 864e5));
  });''')
rep('''if (d.part) setSchedPart(d.part); if (d.tab) { setTab(d.tab); setView("list"); } };''',
    '''if (d.date) { window.__pbWeekDate = d.date; setWeekJump(x => x + 1); } if (d.part) setSchedPart(d.part); if (d.tab) { setTab(d.tab); setView("list"); } setTodoTick(x => x + 1); };''')
# B2: apply the answer
rep('''function OffersInbox({ students, onOpen, onChange }) {''', '''function OffersInbox({ students, onOpen, onChange, onApply }) {
  const [applying, setApplying] = React.useState(null);''')
rep('''          <div className="text-sm mt-0.5" style={{color:"#4a4d86"}}>{l2What(o)}{o.status === "yes" ? " · change the lesson time in Edit for that date" : " · offer another time if there is one"}</div>
          <button onClick={() => done(o)} className="pb-act mt-2" style={{padding:"3px 11px", fontSize:12.5}} data-testid="offers-inbox-done">Done</button>''',
    '''          <div className="text-sm mt-0.5" style={{color:"#4a4d86"}}>{l2What(o)}{o.status === "yes" ? "" : " · offer another time if there is one"}</div>
          <div className="flex flex-wrap gap-2 mt-2">
            {o.status === "yes" && s && onApply ? <button className="pb-act primary" disabled={applying === o.id} data-testid="offers-inbox-apply"
              onClick={async () => { setApplying(o.id); const okd = await onApply(s, o); setApplying(null); if (okd) done(o); }}>
              {applying === o.id ? "Saving…" : s.lessonDay ? "Set " + o.day + "s " + l2Clock(o.time) + " from " + fmtShort(o.from_date) : "Make " + o.day + "s " + l2Clock(o.time) + " their lesson time"}</button> : null}
            <button onClick={() => done(o)} className="pb-act" style={{padding:"3px 11px", fontSize:12.5}} data-testid="offers-inbox-done">{o.status === "yes" ? "Done (I changed it myself)" : "Done"}</button>
          </div>''')
rep('''<OffersInbox students={students} onOpen={s=>{setSelected(s);setView("detail");setTab("students");}} onChange={() => setTodoTick(x => x + 1)}/>''',
    '''<OffersInbox students={students} onOpen={s=>{setSelected(s);setView("detail");setTab("students");}} onChange={() => setTodoTick(x => x + 1)}
          onApply={async (s, o) => {   // Studio M5: a Yes becomes the regular time (from that week on), nothing else
            if (!s.lessonDay) {
              const merged = { ...s, lessonDay: o.day, lessonTime: o.time, ...(o.minutes ? { lessonDuration: o.minutes } : {}), notConfirmed: false };
              const row = studentToRow(merged);
              const { data, error } = await _supabase.from("students").update({ lesson_day: o.day, lesson_time: o.time, lesson_dur: row.lesson_dur, extra: row.extra }).eq("id", s.id).select().single();
              if (error) { alert("Could not save: " + error.message); return false; }
              const upd = data ? rowToStudent(data) : merged;
              studentsRef.current = studentsRef.current.map(x => x.id === s.id ? { ...x, ...upd, avail: x.avail } : x); setStudents(studentsRef.current);
              return true; }
            const t = new Date(o.from_date + "T12:00:00"); t.setDate(t.getDate() - ((t.getDay() + 6) % 7));
            await saveOverride({ studentId: s.id, slotIdx: 1, day: o.day, time: o.time, fromWeek: ymdLocal(t) });
            if (s.notConfirmed) await patchStudent(s, { notConfirmed: false });
            return true; }}/>''')
# 8: To do above the name chips, label back
i = s.index('''        {tab==="today" && <TodayTodo counts={todo} onGo={(k) => { setSchedPart(k); setTab("schedule"); }}/>}
''')
line = '''        {tab==="today" && <TodayTodo counts={todo} onGo={(k) => { setSchedPart(k); setTab("schedule"); }}/>}
'''
s = s[:i] + s[i + len(line):]
j = s.index('''        {(tab==="today" || (tab==="students" && view==="list")) && <NameChips''')
s = s[:j] + line + s[j:]
s = s.replace('@media (max-width: 420px) { .todo-label { display: none; } [data-testid=today-todo] { padding: 12px !important; } }', '@media (max-width: 420px) { .todo-label { flex-basis: 100%; } [data-testid=today-todo] { padding: 12px !important; } }')
# 16: Waiting student's card: no second "Offer" form there (Find a time does it)
rep('''            <TimeOffers student={student}/>''', '''            <TimeOffers student={student} listOnly={!student.lessonDay}/>''')
# 17-18 Families wording
rep('''{copied === "m" + s.id ? "Copied" : "Copy message"}</button>}''', '''{copied === "m" + s.id ? "Copied" : "Copy lesson-change message"}</button>}''')
rep('''{copied === "t" + s.id ? "Copied" : "Copy times message"}</button>''', '''{copied === "t" + s.id ? "Copied" : "Copy free-times message"}</button>''')
rep('''(activeRows.length === 1 ? "Copy the 1 link" : "Copy all " + activeRows.length + " links")''', '''"Copy all links (" + activeRows.length + ")"''')
rep('''<p className="text-sm mt-1" style={{color:"#4a4d86"}}>One private link per family: lesson changes and cancellations (with the studio policy) and the times that suit them. Their requests come to Schedule › Requests, their times to Schedule › New times. A family with no lesson time yet gets the times message.</p>''',
    '''<p className="text-sm mt-1" style={{color:"#4a4d86"}}>One private link per family. What they send comes to Schedule › Requests and Schedule › New times.</p>''')
rep('''{copied === "times" ? "Copied" : "Copy times message"}</button>''', '''{copied === "times" ? "Copied" : "Copy free-times message"}</button>''')
rep('''{copied === "msg" ? "Copied" : "Copy message"}</button>}''', '''{copied === "msg" ? "Copied" : "Copy lesson-change message"}</button>}''')
rep('''  const [schedPart, setSchedPart] = useState("week");   // Studio M1''', '''  const [schedPart, setSchedPart] = useState("week");   // Studio M1
  const [weekJump, setWeekJump] = useState(0);   // Studio M5: a request's "Move it in the Week" re-opens the Week at its date''')
rep('''          <ScheduleView key={schedPart} mode={schedPart}''', '''          <ScheduleView key={schedPart + ":" + weekJump} mode={schedPart}''')
open(dst, 'w', encoding='utf-8').write(s); print('ok')
