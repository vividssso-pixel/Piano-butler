# Studio M4 (her 29 Dec 00:23 "응", the eight fixes from the usability walk):
# 2 a family with no lesson time can get the times link (needs phase M) on the student page and in Families;
# 3 Families' copy buttons look like buttons; 4 the notice's "Contact below" line; 5 Today's To do first, short;
# 6 New times: one line of steps, only families with times shown (the rest behind "+ N more");
# 7 on a phone, New times lists the free times day by day (tap one to Offer) instead of the wide calendar;
# 8 a Waiting student's page: "Find a time" in place of "+ Log lesson".
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:80]); s = s.replace(a, b)
# 2: the times message for a family with no time yet; LessonLinkBox
i = s.index('const TIMES_LINK_MSG = (url) =>'); j = s.index('\n', i)
s = s[:i] + '''const TIMES_LINK_MSG = (url, noTime) => noTime
  ? "Hi! To find a lesson time for your child, please tap every time they could come each week, mark your best times if you have them, and press Save:\\n" + url + "&times\\nIf one of them is free, I will offer it on the same page for you to confirm."
  : "Hi! To plan next term's lessons, please tap every time your child could come each week, mark your best times if you have them, and press Save:\\n" + url + "&times\\nIt does not change your lesson time now. I will confirm a time with you.";   // Studio K4, M4''' + s[j:]
rep('''    if (noTime) return () => { off = true; };
    _supabase.rpc("pb_lesson_info"''', '''    _supabase.rpc("pb_lesson_info"''')
i = s.index('''  if (noTime) return (
    <div className="mt-4 pt-4" style={{borderTop:"1px solid #ecebf3"}} data-testid="lesson-link">''')
j = s.index('''  const url = lessonLinkUrl(token);''', i)
s = s[:i] + s[j:]
rep('''  const url = lessonLinkUrl(token);
  const copy = (what) => {
    const text = what === "msg" ? LESSON_LINK_MSG(url) : what === "times" ? TIMES_LINK_MSG(url) : url;''',
    '''  const url = lessonLinkUrl(token);
  const copy = (what) => {
    const text = what === "msg" ? LESSON_LINK_MSG(url) : what === "times" ? TIMES_LINK_MSG(url, noTime) : url;''')
rep('''        <button onClick={() => copy("msg")} className="btn-primary text-xs py-2 px-3" data-testid="lesson-link-msg">{copied === "msg" ? "Copied" : "Copy message"}</button>''',
    '''        {noTime ? null : <button onClick={() => copy("msg")} className="btn-primary text-xs py-2 px-3" data-testid="lesson-link-msg">{copied === "msg" ? "Copied" : "Copy message"}</button>}''')
rep('''        <button onClick={() => copy("times")} className="btn-ghost text-xs py-2 px-3" data-testid="lesson-link-times">''',
    '''        <button onClick={() => copy("times")} className={(noTime ? "btn-primary" : "btn-ghost") + " text-xs py-2 px-3"} data-testid="lesson-link-times">''')
rep('''      {!active && <p className="text-xs mt-2" style={{color:"#9a9cc0"}}>The student link is paused, so this page is paused too.</p>}''',
    '''      {noTime ? <p className="text-xs mt-2" style={{color:"#62649a"}} data-testid="lesson-link-notime">No lesson time yet: their page shows only "Times that suit you" (and any time you offer). Send the times message.</p> : null}
      {!active && <p className="text-xs mt-2" style={{color:"#9a9cc0"}}>The student link is paused, so this page is paused too.</p>}''')
# 3 + 2: Families rows
rep('''              {!s.lessonDay ? <span className="text-xs" style={{color:"#9a9cc0"}} data-testid="fam-notime">Give a lesson time in Edit first</span>
                : !r ? <button''', '''              {!r ? <button''')
rep('''                  <button className="pb-act quiet" onClick={() => copy("m" + s.id, LESSON_LINK_MSG(url))} data-testid="fam-copy-msg">''',
    '''                  {!s.lessonDay ? null : <button className="pb-act" onClick={() => copy("m" + s.id, LESSON_LINK_MSG(url))} data-testid="fam-copy-msg">''')
rep('''{copied === "m" + s.id ? "Copied" : "Copy message"}</button>''', '''{copied === "m" + s.id ? "Copied" : "Copy message"}</button>}''')
rep('''                  <button className="pb-act quiet" onClick={() => copy("t" + s.id, TIMES_LINK_MSG(url))} data-testid="fam-copy-times">''',
    '''                  <button className={"pb-act" + (s.lessonDay ? "" : " primary")} onClick={() => copy("t" + s.id, TIMES_LINK_MSG(url, !s.lessonDay))} data-testid="fam-copy-times">''')
rep('''                  <button className="pb-act quiet" onClick={() => copy("l" + s.id, url)} data-testid="fam-copy-link">''',
    '''                  <button className="pb-act" onClick={() => copy("l" + s.id, url)} data-testid="fam-copy-link">''')
rep('''  const withTime = people.filter(s => s.lessonDay), noLink = withTime.filter(s => !links[String(s.id)]);''',
    '''  const withTime = people.filter(s => s.lessonDay), noLink = people.filter(s => !links[String(s.id)]);''')
rep('''<p className="text-sm mt-1" style={{color:"#4a4d86"}}>One private link per family. On it they ask for lesson changes and cancellations (the page explains the studio policy each time) and mark the times that suit them. What they send comes to Schedule › Requests and Schedule › New times.</p>''',
    '''<p className="text-sm mt-1" style={{color:"#4a4d86"}}>One private link per family: lesson changes and cancellations (with the studio policy) and the times that suit them. Their requests come to Schedule › Requests, their times to Schedule › New times. A family with no lesson time yet gets the times message.</p>''')
# 4: the notice line
rep('''Add them under Contact below.''', '''Add them on each student's page (Edit).''')
# 5: Today
rep('''        {tab==="today" && <StudioOffice students={students} logs={logs} onOpenFees={() => setTab("fees")}/>}
        {tab==="today" && <TodayTodo counts={todo} onGo={(k) => { setSchedPart(k); setTab("schedule"); }}/>}''',
    '''        {tab==="today" && <TodayTodo counts={todo} onGo={(k) => { setSchedPart(k); setTab("schedule"); }}/>}
        {tab==="today" && <StudioOffice students={students} logs={logs} onOpenFees={() => setTab("fees")}/>}''')
rep('''      {b(counts.requests, counts.requests === 1 ? "lesson change request" : "lesson change requests", "requests")}
      {b(counts.times, counts.times === 1 ? "answer to a new time" : "answers to new times", "times")}''',
    '''      {b(counts.requests, counts.requests === 1 ? "change request" : "change requests", "requests")}
      {b(counts.times, counts.times === 1 ? "time answer" : "time answers", "times")}''')
rep('''<span style={{fontSize:12, fontWeight:800, borderRadius:99, padding:"1px 8px", background:"#e4572e", color:"#fff"}}>{n}</span>{label} ›</button>) : null;''',
    '''<span style={{fontSize:12, fontWeight:800, borderRadius:99, padding:"1px 8px", background:"#e4572e", color:"#fff"}}>{n}</span>{label} ›</button>) : null;   // M4: short, one line on a phone''')
rep('''<button onClick={() => onGo(k)} data-testid={"todo-" + k} className="pb-act" style={{display:"inline-flex", alignItems:"center", gap:8, padding:"8px 14px", fontSize:13.5}}>''',
    '''<button onClick={() => onGo(k)} data-testid={"todo-" + k} className="pb-act" style={{display:"inline-flex", alignItems:"center", gap:6, padding:"7px 11px", fontSize:13, whiteSpace:"nowrap"}}>''')
rep('''      <b style={{color:"#26296b", fontSize:14, marginRight:4}}>To do</b>''', '''      <b className="todo-label" style={{color:"#26296b", fontSize:14, marginRight:2}}>To do</b>''')
# 6: New times: one line of steps, chips only for families with times
rep('''      {mode === "times" ? (
        <p className="no-print" data-testid="times-steps" style={{fontSize:13.5, color:"#26296b", margin:"0 0 10px", fontWeight:600}}>1 Choose the families below · 2 Tap a free time on the calendar · 3 Offer it to a family who can come. They answer Yes or No on their page.</p>
      ) : null}''', '')
rep('''      {fitOn ? <FitPanel students={students} ids={fitIds} setIds={setFitIds} onEdit={setAvailFor}/> : null}''',
    '''      {fitOn ? <FitPanel students={students} ids={fitIds} setIds={setFitIds} onEdit={setAvailFor} steps={mode === "times"}/> : null}
      {fitOn && mode === "times" ? <FitList people={fitPeople} byDay={byDay} onPick={(day, time) => setFitPick({ day, time, anchorX: innerWidth / 2, anchorY: 120 })}/> : null}''')
rep('''function FitPanel({ students, ids, setIds, onEdit }) {''', '''function FitPanel({ students, ids, setIds, onEdit, steps }) {
  const [more, setMore] = React.useState(false);''')
i = s.index('''      <p style={{fontSize:13, color:"#4a4d86", margin:"0 0 8px"}}>Choose who to fit in.''')
j = s.index('</p>', i) + 4
old_p = s[i:j]
s = s[:i] + '''      {steps ? <p data-testid="times-steps" style={{fontSize:13.5, color:"#26296b", margin:"0 0 8px", fontWeight:600}}>Tap a free time{" "}<span className="fit-cal-word">on the calendar</span><span className="fit-list-word">below</span>, then Offer it. Numbers are their 1st, 2nd, 3rd choice.</p> : ''' + old_p[6:] + '''}''' + s[j:]
rep('''        {people.map(s => { const k = ids.indexOf(s.id), col = k >= 0 ? FIT_COLORS[k % FIT_COLORS.length] : null; return (''',
    '''        {people.filter(s => !steps || more || fitHas(s) || ids.includes(s.id)).map(s => { const k = ids.indexOf(s.id), col = k >= 0 ? FIT_COLORS[k % FIT_COLORS.length] : null; return (''')
# the "+ N more" chip after the chips' closing map
i = s.index('''            {!fitHas(s) ? <span style={{fontSize:10.5, fontWeight:600, opacity:0.8}}>no times</span> : null}
          </button>
        ); })}''')
j = i + len('''            {!fitHas(s) ? <span style={{fontSize:10.5, fontWeight:600, opacity:0.8}}>no times</span> : null}
          </button>
        ); })}''')
s = s[:j] + '''
        {steps && !more && people.some(s => !fitHas(s) && !ids.includes(s.id)) ? <button onClick={() => setMore(true)} data-testid="fit-more" style={{fontSize:12.5, fontWeight:700, padding:"6px 12px", borderRadius:99, cursor:"pointer", color:"#6d6f9c", background:"transparent", border:"1.5px dashed rgba(38,41,107,0.25)"}}>+ {people.filter(s => !fitHas(s) && !ids.includes(s.id)).length} without times</button> : null}''' + s[j:]
# 7: the phone list, and hide the wide calendar on a phone in New times
COMP = r'''
/* Studio M4: New times on a phone: the chosen families' free times, day by day; tap a time to Offer it */
function FitList({ people, byDay, onPick }) {
  const days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"];
  const rows = [];
  days.forEach(day => people.forEach((s, k) => {
    const dur = (s.lessonDuration && s.lessonDuration > 0) ? s.lessonDuration : 45;
    fitRuns(fitAvail(s).cells, day).forEach(r => {
      const starts = []; for (let m = r.from; m < r.to; m += FIT_STEP) if (fitCovers(s, day, m, dur)) starts.push({ m, free: !fitClash(byDay[day], m, m + dur, s.id).length, rank: fitPrefRank(s, day, m) });
      if (starts.length) rows.push({ day, s, k, r, starts });
    });
    fitAvail(s).pref.filter(p => p.day === day && !fitAvail(s).cells.includes(day + " " + p.time)).forEach(p => {
      const m = fitMin(p.time); rows.push({ day, s, k, r: { from: m, to: m + dur }, starts: [{ m, free: !fitClash(byDay[day], m, m + dur, s.id).length, rank: fitPrefRank(s, day, m) }] });
    });
  }));
  return (
    <div className="card fit-list no-print" data-testid="fit-list" style={{padding:"6px 14px", marginBottom:14}}>
      {!rows.length ? <p style={{fontSize:13, color:"#6d6f9c", margin:"8px 0"}}>No times from the chosen families yet.</p> : null}
      {days.filter(d => rows.some(x => x.day === d)).map(d => (
        <div key={d} style={{padding:"8px 0", borderTop:"1px solid #ecebf3"}}>
          <p style={{margin:"0 0 4px", fontWeight:800, color:"#26296b", fontSize:13.5}}>{d}</p>
          {rows.filter(x => x.day === d).map((x, i) => (
            <div key={i} data-testid="fit-list-row" data-student={x.s.id} style={{display:"flex", flexWrap:"wrap", alignItems:"center", gap:6, padding:"3px 0"}}>
              <span style={{width:9, height:9, borderRadius:3, background:FIT_COLORS[x.k % FIT_COLORS.length], flexShrink:0}}/>
              <b style={{fontSize:13, color:"#26296b", minWidth:52}}>{firstNameOf(x.s.name)}</b>
              {x.starts.map(st => (
                <button key={st.m} onClick={() => onPick(d, fitHHMM(st.m))} data-testid="fit-list-time" data-free={st.free ? "1" : "0"}
                  style={{fontSize:12.5, fontWeight:700, padding:"4px 9px", borderRadius:99, cursor:"pointer", border:"1.5px solid " + (st.free ? "#26296b" : "rgba(38,41,107,0.2)"), background: st.rank ? "#26296b" : "#fff", color: st.rank ? "#fff" : st.free ? "#26296b" : "#9a9cc0", textDecoration: st.free ? "none" : "line-through"}}>
                  {fmtTime(fitHHMM(st.m)).replace(":00", "")}{st.rank ? " · " + FIT_ORD[st.rank - 1] : ""}
                </button>))}
            </div>))}
        </div>))}
      <p style={{fontSize:11.5, color:"#9a9cc0", margin:"6px 0 8px"}}>Crossed out: you have a lesson then. Filled: their 1st, 2nd or 3rd choice.</p>
    </div>
  );
}
</script>
<script type="text/babel">
'''
i = s.index('</script>\n<script type="text/babel">', s.index('<script type="text/babel">'))
s = s[:i] + COMP.lstrip('\n')[:-len('</script>\n<script type="text/babel">\n')] + s[i:]
rep('''      {/* ── Weekly calendar grid ── */}
      <div className="card overflow-hidden" style={{marginBottom: unscheduled.length ? 24 : 0}}>''',
    '''      {/* ── Weekly calendar grid ── */}
      <div className={"card overflow-hidden" + (mode === "times" ? " fit-cal" : "")} style={{marginBottom: unscheduled.length ? 24 : 0}}>''')
i = s.index('</style>')
s = s[:i] + '.fit-list, .fit-list-word { display: none; } @media (max-width: 420px) { .todo-label { display: none; } [data-testid=today-todo] { padding: 12px !important; } } @media (max-width: 640px) { .fit-list { display: block; } .fit-list-word { display: inline; } .fit-cal, .fit-cal-word { display: none !important; } }\n' + s[i:]
# 8: Waiting student: Find a time
rep('''            : <button onClick={()=>onLog(student)} className="btn-primary text-sm py-2.5 px-4" style={{flex:1}} data-testid="detail-log">+ Log lesson</button>}''',
    '''            : !student.lessonDay ? <button onClick={() => window.dispatchEvent(new CustomEvent("pb-go", { detail: { tab: "schedule", part: "times" } }))} className="btn-primary text-sm py-2.5 px-4" style={{flex:1}} data-testid="detail-findtime">Find a time (Schedule › New times)</button>
            : <button onClick={()=>onLog(student)} className="btn-primary text-sm py-2.5 px-4" style={{flex:1}} data-testid="detail-log">+ Log lesson</button>}''')
rep('''  const todo = useStudioTodo(userId, todoTick + (tab === "today" ? 1000 : 0));   // Studio M1''',
    '''  const todo = useStudioTodo(userId, todoTick + (tab === "today" ? 1000 : 0));   // Studio M1
  useEffect(() => { const go = (e) => { const d = (e && e.detail) || {}; if (d.part) setSchedPart(d.part); if (d.tab) { setTab(d.tab); setView("list"); } }; window.addEventListener("pb-go", go); return () => window.removeEventListener("pb-go", go); }, []);''')
open(dst, 'w', encoding='utf-8').write(s); print('ok')
