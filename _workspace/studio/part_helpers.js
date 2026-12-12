/* Studio F11 (her 12 Dec 21:18-21:54; Director's note 23:43): ease of use. One place works out a week's lessons for the
   Schedule, Today, the name chips and the fees. No database change: moves and the teacher's own skips stay in
   lesson_overrides; the rest is in students.extra:
     notConfirmed: true                    not confirmed yet: dashed outline, its own subtotal in By month
     sched.w["<weekKey>/<slot>"]           { st: "cant" | "anyway", dur }  that week only: can't come, lesson anyway on a
                                           closed day, the lesson's length
     sched.durFrom["<slot>"]               [["<weekKey>", minutes], ...]  the length from that week on
     sched.add                             [{ id, kind: "makeup" | "oneoff", date, time, dur, for }]
   Fees by month: a closed day (Studio details) is not counted unless "Lesson anyway"; a can't-come is still counted (the
   family's absence; nothing is taken off); a one-off is counted at the 1st rate; a make-up is not counted (it replaces a
   lesson). Status is a soft tint, a solid border and a small word, never colour alone (her 21:38: moved yellow, can't come
   red, make-up green). */
const SX_LOOK = {
  moved:   { bg: "#fff4cc", line: "#c99a06", ink: "#5f4700", word: "Moved" },
  cant:    { bg: "#fde3dd", line: "#d4472a", ink: "#9e2b14", word: "No lesson" },
  makeup:  { bg: "#dff2e8", line: "#2e8a6e", ink: "#1c5e49", word: "Make-up" },
  oneoff:  { bg: "#e9e8f6", line: "#5b5ea6", ink: "#34377b", word: "One-off" },
  holiday: { bg: "#f0f0f3", line: "#b9bacb", ink: "#5c5e86", word: "Holiday" },
  anyway:  { bg: "#ecebf5", line: "#26296b", ink: "#26296b", word: "Lesson anyway" },
};
const sxOf = (s) => (s && s.sched && typeof s.sched === "object") ? s.sched : {};
const sxW = (s, wk, slot) => ((sxOf(s).w || {})[wk + "/" + slot]) || null;
const sxBaseDur = (s, slot) => slot === 2 ? (+s.lessonDuration2 || +s.lessonDuration || 45) : (+s.lessonDuration || 45);
const sxDur = (s, wk, slot) => {
  const w = sxW(s, wk, slot); if (w && +w.dur) return +w.dur;
  const f = ((sxOf(s).durFrom || {})[slot] || []).filter(x => x && x[0] <= wk).sort((a, b) => b[0].localeCompare(a[0]))[0];
  return f && +f[1] ? +f[1] : sxBaseDur(s, slot);
};
const sxAdds = (s) => (sxOf(s).add || []).filter(a => a && a.date && a.time);
const sxClosed = (studio, ymd) => !!(studio && ymd && (studio.holidays || []).includes(ymd));
const sxSetW = (s, wk, slot, patch) => {
  const sc = sxOf(s), w = { ...(sc.w || {}) }, k = wk + "/" + slot, v = { ...(w[k] || {}), ...patch };
  Object.keys(v).forEach(x => { if (v[x] == null || v[x] === "") delete v[x]; });
  if (Object.keys(v).length) w[k] = v; else delete w[k];
  return { ...sc, w };
};
const sxSetDurFrom = (s, slot, wk, dur) => { const sc = sxOf(s), df = { ...(sc.durFrom || {}) }; df[slot] = (df[slot] || []).filter(x => x[0] !== wk).concat([[wk, +dur]]); return { ...sc, durFrom: df }; };
const sxAddItem = (s, item) => { const sc = sxOf(s); return { ...sc, add: (sc.add || []).concat([{ id: "a" + Date.now().toString(36) + Math.random().toString(36).slice(2, 6), ...item }]) }; };
const sxEditItem = (s, id, patch) => { const sc = sxOf(s); return { ...sc, add: (sc.add || []).map(a => a.id === id ? { ...a, ...patch } : a) }; };
const sxDropItem = (s, id) => { const sc = sxOf(s); return { ...sc, add: (sc.add || []).filter(a => a.id !== id) }; };
// the name on a chip: the first name, or the whole name as stored when two students share a first name; never two alike
function sxChipNames(students) {
  const first = {}, out = {}, used = {};
  students.filter(s => !s.test).forEach(s => { const f = firstNameOf(s.name); first[f] = (first[f] || 0) + 1; });
  students.forEach(s => {
    const f = firstNameOf(s.name); let n = first[f] > 1 ? String(s.name || "").trim() : f;
    if (used[n]) { let i = 2; while (used[n + " (" + i + ")"]) i++; n = n + " (" + i + ")"; }
    used[n] = 1; out[s.id] = n;
  });
  return out;
}
// the week the Schedule shows at an offset: its Monday key (the overrides' key) and the date of each day (Sunday first)
const sxWeekAt = (offset) => {
  const now = new Date(), sun = new Date(now), mon = new Date(now);
  sun.setDate(now.getDate() - now.getDay() + offset * 7); mon.setDate(now.getDate() - ((now.getDay() + 6) % 7) + offset * 7);
  const map = {}; FEE_DAYS.forEach((d, i) => { const x = new Date(sun); x.setDate(sun.getDate() + i); map[d] = ymdLocal(x); });
  return { weekKey: ymdLocal(mon), dateOf: (d) => map[d] };
};
// one week's lessons for everyone. Items: { student, slotIdx (0 = an added lesson), kind (regular | makeup | oneoff), day,
// date, time, dur, overrideKey, effKey, exact, isOverridden, skipped, fortnightly, fortActive, st, notConf, addId, item, wk }
function sxWeekLessons(students, overrides, studio, weekKey, dateOf, weekOffset) {
  const o = overrides || {}, out = [], dates = new Set(FEE_DAYS.map(d => dateOf(d)));
  students.forEach(s => {
    if (s.test) return;   // Dashboard D6
    [1, 2].forEach(slot => {
      const regDay = slot === 2 ? s.lessonDay2 : s.lessonDay;
      if (!regDay || (slot === 2 && !(s.lessonsPerWeek == 2))) return;
      const ov = feeOverride(o, s.id, slot, weekKey), wkKey = weekKey + "/" + s.id + "/" + slot;
      const moved = !!(ov && !ov.skip);
      const day = moved ? ov.day : regDay, time = moved ? ov.time : ((slot === 2 ? s.lessonTime2 : s.lessonTime) || "09:00");
      const date = dateOf(day), w = sxW(s, weekKey, slot), closed = sxClosed(studio, date);
      const fortnightly = slot === 1 && s.lessonsPerWeek === "fortnightly";
      const st = closed && !(w && w.st === "anyway") ? "holiday" : w && w.st === "cant" ? "cant" : moved ? "moved" : closed ? "anyway" : "";
      out.push({ student: s, slotIdx: slot, kind: "regular", day, date, time, dur: sxDur(s, weekKey, slot),
        overrideKey: wkKey, effKey: ov && ov.fromWeek ? "from/" + ov.fromWeek + "/" + s.id + "/" + slot : wkKey, exact: !!o[wkKey],
        isOverridden: moved, skipped: !!(ov && ov.skip), fortnightly, fortActive: !fortnightly || isFortnightWeek(s.startDate, weekOffset || 0),
        st, notConf: !!s.notConfirmed, durSet: !!(w && +w.dur), wk: weekKey });
    });
    sxAdds(s).forEach(a => {
      if (!dates.has(a.date)) return;
      const kind = a.kind === "makeup" ? "makeup" : "oneoff";
      out.push({ student: s, slotIdx: 0, kind, day: FEE_DAYS[new Date(a.date + "T12:00:00").getDay()], date: a.date, time: a.time,
        dur: +a.dur || sxBaseDur(s, 1), overrideKey: "add/" + a.id, effKey: "add/" + a.id, exact: false, isOverridden: false, skipped: false,
        fortnightly: false, fortActive: true, st: kind, notConf: !!s.notConfirmed, addId: a.id, item: a, wk: weekKey });
    });
  });
  return out;
}
const sxOff = (x) => x && (x.st === "holiday" || x.st === "cant");
// the studio settings (terms, closed days) for views that do not load them themselves
function useStudioSettings() {
  const [st, setSt] = useState(null);
  useEffect(() => {
    _supabase.auth.getUser().then(({ data }) => { const m = data && data.user && data.user.user_metadata && data.user.user_metadata.studio;
      setSt({ ...STUDIO_DEFAULT, ...(m || {}), terms: { ...STUDIO_DEFAULT.terms, ...((m && m.terms) || {}) } }); }, () => setSt(STUDIO_DEFAULT));
  }, []);
  return st || STUDIO_DEFAULT;
}
const SxTag = ({ st, notConf, small }) => {
  const b = { display: "inline-block", fontSize: small ? 10 : 11, fontWeight: 800, padding: small ? "0 6px" : "1px 7px", borderRadius: 99, whiteSpace: "nowrap", lineHeight: 1.45, marginRight: 4 };
  const L = st && SX_LOOK[st];
  return <>{L ? <span data-testid="sx-tag" data-st={st} style={{ ...b, background: L.bg, color: L.ink, border: "1.5px solid " + L.line }}>{L.word}</span> : null}
    {notConf ? <span data-testid="sx-notconf" style={{ ...b, background: "#fffefa", color: "#34377b", border: "1.5px dashed #6d6f9c" }}>Not confirmed</span> : null}</>;
};
// what a menu or popover change does to the data. mode: week | from | all. v: { toDay, toTime, weekKey, fromWeek, dur, moved, durChanged }
function sxApplyMove(mode, item, v, h) {
  const s = item.student, slot = item.slotIdx, wk = v.weekKey || v.fromWeek || item.wk;
  if (v.moved) {
    if (mode === "week") h.onSaveOverride({ weekKey: wk, studentId: s.id, slotIdx: slot, day: v.toDay, time: v.toTime });
    else if (mode === "from") h.onSaveOverride({ weekKey: null, fromWeek: wk, studentId: s.id, slotIdx: slot, day: v.toDay, time: v.toTime });
    else { h.onPermanentReschedule({ student: s, slotIdx: slot, toDay: v.toDay, toTime: v.toTime }); if (item.exact) h.onDeleteOverride(item.overrideKey); }
  }
  if (v.durChanged) {
    if (mode === "week") h.onPatch(s, base => ({ sched: sxSetW(base, wk, slot, { dur: +v.dur }) }));
    else if (mode === "from") h.onPatch(s, base => ({ sched: sxSetDurFrom(base, slot, wk, v.dur) }));
    else h.onSetLength(s, slot, +v.dur);
  }
}
// One menu for a lesson on the Schedule and on Today (her 21:28): move, can't come, make-up, lesson anyway; each undoable.
function SlotMenu({ item, studio, onClose, onOpenStudent, onMove, onPatch, onDeleteOverride }) {
  const [form, setForm] = React.useState(null);   // null | "makeup" | "edit"
  const [fd, setFd] = React.useState({});
  React.useEffect(() => { setForm(null); }, [item && item.overrideKey]);
  if (!item) return null;
  const s = item.student, slot = item.slotIdx, wk = item.wk, L = item.st && SX_LOOK[item.st];
  const name = s.name, when = new Date(item.date + "T12:00:00").toLocaleDateString("en-AU", { weekday: "short", day: "numeric", month: "short" });
  const patch = (f) => { onPatch(s, base => ({ sched: f(base) })); onClose(); };
  const btn = { display: "block", width: "100%", textAlign: "left", padding: "10px 12px", borderRadius: 10, border: "1.5px solid #e9e2d2", background: "#fffefa", color: "#26296b", fontSize: 13.5, fontWeight: 700, cursor: "pointer", marginTop: 6 };
  const sub = { display: "block", fontSize: 11.5, fontWeight: 500, color: "#6d6f9c", marginTop: 1 };
  const next7 = (() => { const d = new Date(item.date + "T12:00:00"); d.setDate(d.getDate() + 7); return ymdLocal(d); })();
  const openForm = (k) => { setForm(k); setFd(k === "makeup" ? { date: next7, time: item.time, dur: item.dur } : { date: item.date, time: item.time, dur: item.dur }); };
  const note = item.st === "holiday" ? "A closed day (Studio details): not on the invoice." : item.st === "cant" ? "Still on the month's invoice (the family's absence)." :
    item.st === "makeup" ? "Not on the invoice: it replaces a lesson." + (item.item && item.item.for ? " For " + fmtShort(item.item.for) + "." : "") :
    item.st === "oneoff" ? "On the month's invoice at the 1st rate." : item.st === "anyway" ? "A closed day, taught anyway: on the invoice." : "";
  const field = (k, type, label, extra) => (<label className="text-xs" style={{color:"#6d6f9c",flex:1}}>{label}
    <input type={type} className="input" style={{padding:"6px 8px",fontSize:13,marginTop:3}} value={fd[k] ?? ""} onChange={e => setFd(p => ({ ...p, [k]: type === "number" ? e.target.value : e.target.value }))} data-testid={"sm-f-" + k} {...(extra || {})}/></label>);
  return (
    <>
      <div style={{position:"fixed",inset:0,zIndex:1001,background:"rgba(27,29,82,0.18)"}} onClick={onClose} data-testid="slot-menu-backdrop"/>
      <div role="dialog" aria-label={"Lesson: " + name} data-testid="slot-menu" onClick={e => e.stopPropagation()}
        style={{position:"fixed",zIndex:1002,left:"50%",top:"max(12px, 8vh)",transform:"translateX(-50%)",width:"min(360px, calc(100vw - 24px))",maxHeight:"84vh",overflowY:"auto",
          background:"#fff",borderRadius:16,padding:"16px 16px 14px",boxShadow:"0 10px 36px rgba(27,29,82,0.22)",border:"1px solid #e9e2d2"}}>
        <div style={{display:"flex",alignItems:"flex-start",justifyContent:"space-between",gap:8}}>
          <div style={{minWidth:0}}>
            <p style={{margin:0,fontSize:16,fontWeight:800,color:"#1b1d52"}}>{name}</p>
            <p style={{margin:"2px 0 4px",fontSize:12.5,color:"#62649a"}} data-testid="slot-menu-when">{when}, {fmtTime(item.time)} · {item.dur} min</p>
            <SxTag st={item.st} notConf={item.notConf}/>
            {note ? <p style={{margin:"6px 0 0",fontSize:11.5,color:"#6d6f9c"}}>{note}</p> : null}
          </div>
          <button onClick={onClose} aria-label="Close" style={{background:"#f1ebdb",border:"none",borderRadius:"50%",width:28,height:28,cursor:"pointer",fontSize:13,color:"#62649a",flexShrink:0}}>✕</button>
        </div>
        {form ? (
          <div style={{marginTop:10}} data-testid="slot-menu-form">
            <p style={{margin:"0 0 6px",fontSize:13,fontWeight:800,color:"#26296b"}}>{form === "makeup" ? "Make-up lesson" : "Change date or time"}</p>
            <div style={{display:"flex",gap:6,flexWrap:"wrap"}}>{field("date", "date", "Date")}{field("time", "time", "Time")}{field("dur", "number", "Minutes", { min: 5, step: 5, style: { padding:"6px 8px",fontSize:13,marginTop:3,width:80 } })}</div>
            <div style={{display:"flex",gap:6,marginTop:10}}>
              <button className="pb-act primary" data-testid="sm-form-save" disabled={!fd.date || !fd.time || !(+fd.dur > 0)}
                onClick={() => form === "makeup" ? patch(b => sxAddItem(b, { kind: "makeup", date: fd.date, time: fd.time, dur: +fd.dur, for: item.date }))
                                                 : patch(b => sxEditItem(b, item.addId, { date: fd.date, time: fd.time, dur: +fd.dur }))}>Save</button>
              <button className="pb-act quiet" onClick={() => setForm(null)}>Back</button>
            </div>
          </div>
        ) : (
          <div style={{marginTop:6}}>
            <button style={btn} onClick={() => { onClose(); onOpenStudent(s); }} data-testid="sm-open">Open {firstNameOf(name)}’s page</button>
            {item.kind === "regular" ? <>
              {item.st !== "holiday" && <button style={btn} onClick={() => { onClose(); onMove(item); }} data-testid="sm-move">Move or change length…<span style={sub}>This week only, or from now on</span></button>}
              {item.isOverridden && <button style={btn} data-testid="sm-undo-move" onClick={() => { onDeleteOverride(item.exact ? item.overrideKey : item.effKey); onClose(); }}>Undo move<span style={sub}>{item.exact ? "Back to the usual time this week" : "Back to the usual time (the move from " + fmtShort(item.effKey.split("/")[1]) + " on is removed)"}</span></button>}
              {item.durSet && <button style={btn} data-testid="sm-undo-length" onClick={() => patch(b => sxSetW(b, wk, slot, { dur: null }))}>Undo length change<span style={sub}>Back to {sxDur({ ...s, sched: sxSetW(s, wk, slot, { dur: null }) }, wk, slot)} min</span></button>}
              {item.st === "holiday" && <button style={btn} data-testid="sm-anyway" onClick={() => patch(b => sxSetW(b, wk, slot, { st: "anyway" }))}>Lesson anyway<span style={sub}>Teach on this closed day; it goes on the invoice</span></button>}
              {item.st === "anyway" && <button style={btn} data-testid="sm-undo-anyway" onClick={() => patch(b => sxSetW(b, wk, slot, { st: null }))}>Undo lesson anyway<span style={sub}>Back to a closed day, not on the invoice</span></button>}
              {item.st !== "holiday" && item.st !== "cant" && <button style={btn} data-testid="sm-cant" onClick={() => patch(b => sxSetW(b, wk, slot, { st: "cant" }))}>Can’t come this week<span style={sub}>Shown red “No lesson”; still on the invoice</span></button>}
              {item.st === "cant" && <button style={btn} data-testid="sm-undo-cant" onClick={() => patch(b => sxSetW(b, wk, slot, { st: null }))}>Undo can’t come</button>}
              {item.st !== "holiday" && <button style={btn} data-testid="sm-makeup" onClick={() => openForm("makeup")}>Make-up lesson…<span style={sub}>Pick a date and time; not on the invoice</span></button>}
            </> : <>
              <button style={btn} data-testid="sm-edit" onClick={() => openForm("edit")}>Change date or time…</button>
              <button style={btn} data-testid="sm-remove" onClick={() => patch(b => sxDropItem(b, item.addId))}>Remove this {item.kind === "makeup" ? "make-up" : "one-off lesson"}</button>
            </>}
          </div>
        )}
      </div>
    </>
  );
}
