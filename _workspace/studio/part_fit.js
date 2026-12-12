/* ═══ Studio F12: fitting times, part A (her 12 Dec 22:00-22:06; Director's queue 12 Dec evening, "fitting times") ═══
   A student's available times (the family's, never hers) painted on a week grid, with a 1st, 2nd and 3rd preferred time,
   kept in students.extra.avail = { cells: ["Monday 15:30", ...] (30-minute cells), pref: [{ day, time }] (up to 3), note, at }.
   No migration. On the Schedule, "Fitting times" shows the chosen people's times over the week: solid where they are free
   and so is she, pale and dashed where she already has a lesson; tap an empty time to list who could take it. */
const FIT_STEP = 30, FIT_FROM = 7 * 60, FIT_TO = 21 * 60;
const FIT_COLORS = ["#26296b", "#e4572e", "#2a7f6f", "#8a4f9e", "#b7791f", "#3f6fb5"];
const FIT_ORD = ["1st", "2nd", "3rd"];
const fitMin = (t) => { const [h, m] = String(t || "0:0").split(":").map(Number); return (h || 0) * 60 + (m || 0); };
const fitHHMM = (m) => String(Math.floor(m / 60)).padStart(2, "0") + ":" + String(m % 60).padStart(2, "0");
const fitHexA = (hex, a) => { const n = parseInt(hex.slice(1), 16); return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${a})`; };
const fitAvail = (s) => {
  const a = s && s.avail;
  if (!a || typeof a !== "object") return { cells: [], pref: [], note: "", at: "" };
  return { cells: Array.isArray(a.cells) ? a.cells.filter(c => typeof c === "string" && DAYS_ORDER.includes(c.split(" ")[0])) : [],
    pref: Array.isArray(a.pref) ? a.pref.filter(p => p && DAYS_ORDER.includes(p.day) && /^\d\d:\d\d$/.test(p.time || "")).slice(0, 3) : [],
    note: typeof a.note === "string" ? a.note : "", at: a.at || "" };
};
const fitHas = (s) => { const a = fitAvail(s); return a.cells.length > 0 || a.pref.length > 0; };
// One day's painted cells as runs [{ from, to }] in minutes
const fitRuns = (cells, day) => {
  const ms = cells.filter(c => c.startsWith(day + " ")).map(c => fitMin(c.slice(day.length + 1))).sort((a, b) => a - b), out = [];
  ms.forEach(m => { const r = out[out.length - 1]; if (r && r.to === m) r.to = m + FIT_STEP; else if (!r || r.to < m) out.push({ from: m, to: m + FIT_STEP }); });
  return out;
};
// Can the student come for [from, from + dur) on that day? (inside the painted cells; a preferred time always counts)
const fitCovers = (s, day, from, dur) => {
  const a = fitAvail(s), set = new Set(a.cells);
  if (a.pref.some(p => p.day === day && fitMin(p.time) === from)) return true;
  for (let m = Math.floor(from / FIT_STEP) * FIT_STEP; m < from + dur; m += FIT_STEP) if (!set.has(day + " " + fitHHMM(m))) return false;
  return true;
};
const fitPrefRank = (s, day, from) => { const i = fitAvail(s).pref.findIndex(p => p.day === day && fitMin(p.time) === from); return i < 0 ? 0 : i + 1; };
// Her lessons that week overlapping [from, to) on that day (closed days and can't-comes are free; the student's own lessons left out)
const fitClash = (dayLessons, from, to, exceptId) => (dayLessons || []).filter(x => !sxOff(x) && x.student && x.student.id !== exceptId
  && fitMin(x.time) < to && fitMin(x.time) + ((x.dur && x.dur > 0) ? x.dur : 45) > from);
const fitSummary = (s) => {
  const a = fitAvail(s), parts = [];
  DAYS_ORDER.forEach(d => fitRuns(a.cells, d).forEach(r => parts.push(d.slice(0, 3) + " " + fmtTime(fitHHMM(r.from)) + " to " + fmtTime(fitHHMM(r.to)))));
  return parts;
};
const fitPrefText = (s) => fitAvail(s).pref.map((p, i) => FIT_ORD[i] + " " + p.day.slice(0, 3) + " " + fmtTime(p.time)).join(" · ");
const fitHour = (m) => { const h = Math.floor(m / 60); return (h % 12 || 12) + (h >= 12 ? "pm" : "am"); };
const fitTimes = () => { const out = []; for (let m = FIT_FROM; m < FIT_TO; m += FIT_STEP) out.push(fitHHMM(m)); return out; };

// The week grid to paint (tap a cell, or press and drag), and the three preferred times
function AvailEditor({ student, onSave, onClose }) {
  const a0 = fitAvail(student);
  const [cells, setCells] = React.useState(() => new Set(a0.cells));
  const [pref, setPref] = React.useState(() => [0, 1, 2].map(i => a0.pref[i] ? { ...a0.pref[i] } : { day: "", time: "" }));
  const [note, setNote] = React.useState(a0.note);
  const paint = React.useRef(null);
  const times = fitTimes();
  const setCell = (k, on) => setCells(prev => { if (prev.has(k) === on) return prev; const n = new Set(prev); if (on) n.add(k); else n.delete(k); return n; });
  React.useEffect(() => {
    const up = () => { paint.current = null; };
    window.addEventListener("pointerup", up); window.addEventListener("pointercancel", up);
    return () => { window.removeEventListener("pointerup", up); window.removeEventListener("pointercancel", up); };
  }, []);
  const onDown = (e) => { const k = e.target.getAttribute && e.target.getAttribute("data-av"); if (!k) return; e.preventDefault(); const on = !cells.has(k); paint.current = on; setCell(k, on); };
  const onMove = (e) => { if (paint.current === null) return; const el = document.elementFromPoint(e.clientX, e.clientY); const k = el && el.getAttribute && el.getAttribute("data-av"); if (k) setCell(k, paint.current); };
  const setP = (i, f, v) => setPref(prev => prev.map((p, j) => j === i ? { ...p, [f]: v } : p));
  const save = () => onSave({ cells: [...cells].sort(), pref: pref.filter(p => p.day && p.time), note: note.trim(), at: todayStr() });
  const dayShort = { Sunday: "Sun", Monday: "Mon", Tuesday: "Tue", Wednesday: "Wed", Thursday: "Thu", Friday: "Fri", Saturday: "Sat" };
  return (
    <div data-testid="avail-editor" onClick={e => { if (e.target === e.currentTarget) onClose(); }}
      style={{position:"fixed", inset:0, zIndex:80, background:"rgba(20,22,60,0.38)", display:"flex", alignItems:"flex-start", justifyContent:"center", padding:"16px 8px", overflowY:"auto"}}>
      <div className="card" style={{width:"100%", maxWidth:560, padding:"18px 16px 16px", background:"#fffefa"}}>
        <h3 style={{fontFamily:"'Playfair Display',Georgia,serif", fontWeight:900, fontSize:20, color:"#26296b", margin:0}}>Available times</h3>
        <p style={{fontSize:13, color:"#4a4d86", margin:"2px 0 10px"}}><b>{student.name}</b>. Tap or drag across the times the family can come (their times, not yours).</p>
        <div onPointerDown={onDown} onPointerMove={onMove} data-testid="avail-grid"
          style={{display:"grid", gridTemplateColumns:"40px repeat(7, 1fr)", gap:2, touchAction:"none", userSelect:"none", WebkitUserSelect:"none"}}>
          <div/>
          {DAYS_ORDER.map(d => <div key={d} style={{fontSize:11.5, fontWeight:700, color:"#26296b", textAlign:"center"}}>{dayShort[d]}</div>)}
          {times.map(t => (
            <React.Fragment key={t}>
              <div style={{fontSize:10, color:"#6d6f9c", textAlign:"right", paddingRight:4, lineHeight:"15px", height:15}}>{t.endsWith(":00") ? fitHour(fitMin(t)) : ""}</div>
              {DAYS_ORDER.map(d => { const k = d + " " + t, on = cells.has(k); return (
                <div key={k} data-av={k} data-on={on ? "1" : "0"} title={d + " " + fmtTime(t)}
                  style={{height:15, borderRadius:3, cursor:"pointer", background: on ? "#26296b" : "#f1ede2", borderTop: t.endsWith(":00") ? "1px solid rgba(38,41,107,0.18)" : "1px solid transparent"}}/>
              ); })}
            </React.Fragment>
          ))}
        </div>
        <div style={{marginTop:14}}>
          <p style={{fontSize:13, fontWeight:700, color:"#26296b", margin:"0 0 6px"}}>Preferred times</p>
          {[0, 1, 2].map(i => (
            <div key={i} style={{display:"flex", alignItems:"center", gap:8, marginBottom:6}}>
              <span style={{width:28, fontSize:12.5, fontWeight:700, color:"#4a4d86"}}>{FIT_ORD[i]}</span>
              <select className="input" value={pref[i].day} onChange={e => setP(i, "day", e.target.value)} data-testid={"av-pref-day-" + i} style={{flex:1, minWidth:0, padding:"7px 10px", fontSize:13.5}}>
                <option value="">—</option>{DAYS_ORDER.map(d => <option key={d} value={d}>{d}</option>)}
              </select>
              <select className="input" value={pref[i].time} onChange={e => setP(i, "time", e.target.value)} data-testid={"av-pref-time-" + i} style={{flex:1, minWidth:0, padding:"7px 10px", fontSize:13.5}}>
                <option value="">—</option>{times.map(t => <option key={t} value={t}>{fmtTime(t)}</option>)}
              </select>
            </div>
          ))}
          <textarea className="input" rows={2} value={note} onChange={e => setNote(e.target.value)} placeholder="Note (e.g. not during swimming term)" data-testid="av-note"
            style={{width:"100%", marginTop:4, fontSize:13}}/>
        </div>
        <div style={{display:"flex", gap:8, marginTop:12, flexWrap:"wrap"}}>
          <button className="pb-act" onClick={() => setCells(new Set())} data-testid="av-clear">Clear the grid</button>
          <span style={{flex:1}}/>
          <button className="pb-act" onClick={onClose} data-testid="av-cancel">Cancel</button>
          <button className="btn-primary" style={{padding:"8px 18px", fontSize:13.5}} onClick={save} data-testid="av-save">Save</button>
        </div>
      </div>
    </div>
  );
}

// The chooser above the week: who to show, their preferred times, Edit times
function FitPanel({ students, ids, setIds, onEdit }) {
  const people = students.filter(s => !s.test).slice().sort((a, b) => {
    const g = (s) => !s.lessonDay ? 0 : s.notConfirmed ? 1 : 2;
    return g(a) - g(b) || (fitHas(b) ? 1 : 0) - (fitHas(a) ? 1 : 0) || a.name.localeCompare(b.name);
  });
  const cn = sxChipNames(students);
  const toggle = (id) => setIds(ids.includes(id) ? ids.filter(x => x !== id) : ids.concat(id));
  const chosen = ids.map(id => students.find(s => s.id === id)).filter(Boolean);
  return (
    <div className="card" data-testid="fit-panel" style={{padding:"14px 16px", marginBottom:14}}>
      <p style={{fontSize:13, color:"#4a4d86", margin:"0 0 8px"}}>Choose who to fit in. <b style={{color:"#26296b"}}>Solid</b>: they can come and you are free. <span style={{color:"#6d6f9c"}}>Pale, dashed</span>: you have a lesson then. Numbers are their 1st, 2nd, 3rd choice. Tap an empty time to see who could take it.</p>
      <div style={{display:"flex", flexWrap:"wrap", gap:6}}>
        {people.map(s => { const k = ids.indexOf(s.id), col = k >= 0 ? FIT_COLORS[k % FIT_COLORS.length] : null; return (
          <button key={s.id} onClick={() => toggle(s.id)} data-testid="fit-chip" data-student={s.id} aria-pressed={k >= 0 ? "true" : "false"}
            style={{display:"inline-flex", alignItems:"center", gap:6, fontSize:13, fontWeight:700, padding:"6px 12px", borderRadius:99, cursor:"pointer",
              color: k >= 0 ? "#fff" : "#26296b", background: k >= 0 ? col : "transparent", border: "1.5px solid " + (k >= 0 ? col : "rgba(38,41,107,0.25)"), opacity: fitHas(s) || k >= 0 ? 1 : 0.6}}>
            {cn[s.id] || firstNameOf(s.name)}
            {!s.lessonDay ? <span style={{fontSize:10.5, fontWeight:700, opacity:0.85}}>Waiting</span> : s.notConfirmed ? <span style={{fontSize:10.5, fontWeight:700, opacity:0.85}}>Not confirmed</span> : null}
            {!fitHas(s) ? <span style={{fontSize:10.5, fontWeight:600, opacity:0.8}}>no times</span> : null}
          </button>
        ); })}
      </div>
      {chosen.length ? (
        <div style={{marginTop:10, display:"grid", gap:6}}>
          {chosen.map((s, k) => { const sum = fitSummary(s), pt = fitPrefText(s), note = fitAvail(s).note; return (
            <div key={s.id} data-testid="fit-row" data-student={s.id} style={{display:"flex", alignItems:"flex-start", gap:8, fontSize:12.5, color:"#4a4d86"}}>
              <span style={{width:10, height:10, borderRadius:3, marginTop:4, flexShrink:0, background:FIT_COLORS[k % FIT_COLORS.length]}}/>
              <div style={{flex:1, minWidth:0}}>
                <b style={{color:"#26296b"}}>{s.name}</b>{" "}
                {fitHas(s) ? <span>{sum.slice(0, 4).join(", ")}{sum.length > 4 ? ", +" + (sum.length - 4) + " more" : ""}{pt ? <span style={{color:"#26296b", fontWeight:600}}>{(sum.length ? " · " : "") + pt}</span> : null}</span>
                  : <span>No times yet: Edit times to mark them.</span>}
                {note ? <div style={{fontStyle:"italic"}}>{note}</div> : null}
              </div>
              <button className="pb-act" style={{padding:"3px 10px", fontSize:12}} onClick={() => onEdit(s)} data-testid="fit-edit">Edit times</button>
            </div>
          ); })}
        </div>
      ) : null}
    </div>
  );
}

// Tap an empty time while fitting: who could take it (anyone with marked times, not only the chosen)
function FitPick({ pick, students, byDay, onClose, onOpenStudent, onAddHere }) {
  if (!pick) return null;
  const from = fitMin(pick.time);
  const here = fitClash(byDay[pick.day], from, from + 15, null);
  const rows = students.filter(s => !s.test && !s.paused && fitHas(s)).map(s => {
    const dur = (s.lessonDuration && s.lessonDuration > 0) ? s.lessonDuration : 45;
    if (!fitCovers(s, pick.day, from, dur)) return null;
    return { s, dur, rank: fitPrefRank(s, pick.day, from), clash: fitClash(byDay[pick.day], from, from + dur, s.id) };
  }).filter(Boolean).sort((a, b) => (a.clash.length ? 1 : 0) - (b.clash.length ? 1 : 0) || (a.rank || 9) - (b.rank || 9)
    || (a.s.lessonDay ? 1 : 0) - (b.s.lessonDay ? 1 : 0) || a.s.name.localeCompare(b.s.name));
  const W = Math.min(320, innerWidth - 16), left = Math.max(8, Math.min(innerWidth - W - 8, pick.anchorX - W / 2)), top = Math.max(8, Math.min(innerHeight - 360, pick.anchorY + 10));
  return (
    <div onClick={e => { if (e.target === e.currentTarget) onClose(); }} style={{position:"fixed", inset:0, zIndex:70}}>
      <div className="card" data-testid="fit-pick" style={{position:"fixed", left, top, width:W, maxHeight:340, overflowY:"auto", padding:"12px 14px", background:"#fffefa", boxShadow:"0 10px 30px rgba(38,41,107,0.22)"}}>
        <p style={{margin:0, fontWeight:800, color:"#26296b", fontSize:14}}>{pick.day} {fmtTime(pick.time)}</p>
        <p style={{margin:"0 0 8px", fontSize:12, color:"#6d6f9c"}}>{here.length ? "You have " + here.map(x => firstNameOf(x.student.name)).join(", ") + " then." : "Who could take this time"}</p>
        {rows.length ? rows.map(r => (
          <div key={r.s.id} data-testid="fit-pick-row" data-student={r.s.id} data-rank={r.rank} data-clash={r.clash.length ? "1" : "0"}
            style={{display:"flex", alignItems:"center", gap:8, padding:"6px 0", borderTop:"1px solid rgba(38,41,107,0.08)"}}>
            <div style={{flex:1, minWidth:0, fontSize:13}}>
              <b style={{color:"#26296b"}}>{r.s.name}</b>{" "}
              <span style={{fontSize:11.5, color:"#6d6f9c"}}>{r.dur} min{!r.s.lessonDay ? " · Waiting" : r.s.notConfirmed ? " · Not confirmed" : ""}</span>
              {r.rank ? <span style={{marginLeft:6, fontSize:11, fontWeight:800, color:"#fff", background:"#26296b", borderRadius:99, padding:"1px 7px"}}>{FIT_ORD[r.rank - 1]} choice</span> : null}
              {r.clash.length ? <div style={{fontSize:11.5, color:"#c0431f"}}>Clashes with {r.clash.map(x => firstNameOf(x.student.name) + " " + fmtTime(x.time)).join(", ")}</div> : null}
            </div>
            <button className="pb-act" style={{padding:"3px 10px", fontSize:12}} onClick={() => onOpenStudent(r.s)}>Open</button>
          </div>
        )) : <p style={{fontSize:13, color:"#4a4d86", margin:"4px 0"}} data-testid="fit-pick-none">No one has marked this time.</p>}
        <div style={{display:"flex", gap:8, marginTop:10}}>
          <button className="pb-act" style={{fontSize:12.5}} onClick={() => onAddHere(pick)} data-testid="fit-pick-add">Add a lesson here</button>
          <span style={{flex:1}}/>
          <button className="pb-act" style={{fontSize:12.5}} onClick={onClose}>Close</button>
        </div>
      </div>
    </div>
  );
}

