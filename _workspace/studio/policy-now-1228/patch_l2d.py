# Studio L2, dashboard (her 28 Dec 21:23 "개런티는 없다고 하고 내가 만약 가능한 곳이있으면 눌러서 컨펌 받는걸로"):
# the family's "from when" beside their times; "Offer a time" on the student page (time_offers, phase L); the
# family's Yes / No on the Today tab. Without migration L the table is missing and every new part stays hidden.
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:80]); s = s.replace(a, b)
COMP = r'''
/* ═══ Studio L2: offer a new regular time; the family confirms it on their lesson page (phase L, time_offers) ═══ */
const L2_DAYS = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"];
const l2Clock = (t) => { const [h, m] = String(t || "0:0").split(":").map(Number); return ((h % 12) || 12) + (m ? ":" + String(m).padStart(2, "0") : "") + (h < 12 ? " am" : " pm"); };
const l2Times = () => { const o = []; for (let m = 7 * 60; m < 21 * 60; m += 15) o.push(String(Math.floor(m / 60)).padStart(2, "0") + ":" + String(m % 60).padStart(2, "0")); return o; };
const l2What = (o) => o.day + "s " + l2Clock(o.time) + (o.minutes ? " · " + o.minutes + " min" : "") + ", from " + fmtShort(o.from_date);
const L2_ST = { sent: ["Waiting for the family", "#eeeef6", "#26296b"], yes: ["Yes, confirmed", "#e8f4ee", "#2e8a6e"], no: ["No", "#fdece5", "#b8421f"], withdrawn: ["Withdrawn", "#f2f2f6", "#9a9cc0"] };
function TimeOffers({ student }) {
  const [rows, setRows] = React.useState(null);   // null: loading or no table (phase L not run): nothing shown
  const [open, setOpen] = React.useState(false);
  const [busy, setBusy] = React.useState(false);
  const [msg, setMsg] = React.useState("");
  const av = (student && student.avail) || {}, p1 = (Array.isArray(av.pref) && av.pref[0]) || {};
  const [f, setF] = React.useState({});
  const load = React.useCallback(() => {
    _supabase.from("time_offers").select("*").eq("student_id", student.id).order("created_at", { ascending: false }).limit(10)
      .then(({ data, error }) => setRows(error ? null : (data || [])), () => setRows(null));
  }, [student.id]);
  React.useEffect(() => { setRows(null); setOpen(false); setMsg(""); load(); }, [student.id]);
  if (rows === null) return null;
  const start = () => { setF({ day: p1.day || student.lessonDay || "Monday", time: p1.time || student.lessonTime || "16:00", minutes: +student.lessonDuration || 30, from: av.wantFrom || "", note: "" }); setMsg(""); setOpen(true); };
  const send = async () => {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(f.from)) { setMsg("Choose the date the new time starts."); return; }
    setBusy(true); setMsg("");
    const { error } = await _supabase.from("time_offers").insert({ student_id: student.id, day: f.day, time: f.time, minutes: +f.minutes || null, from_date: f.from, note: f.note.trim() || null });
    setBusy(false);
    if (error) { setMsg("Could not send: " + error.message); return; }
    setOpen(false); load();
  };
  const withdraw = async (o) => { await _supabase.from("time_offers").update({ status: "withdrawn" }).eq("id", o.id); load(); };
  const sel = { fontSize: 13, padding: "5px 8px", borderRadius: 8, border: "1px solid rgba(38,41,107,0.2)", color: "#26296b", background: "#fff" };
  return (
    <div className="no-print mt-2" data-testid="offers" style={{fontSize:12.5, color:"#4a4d86"}}>
      {rows.filter(o => o.status !== "withdrawn").slice(0, 3).map(o => { const st = L2_ST[o.status] || L2_ST.sent; return (
        <div key={o.id} className="flex flex-wrap items-center gap-2 mt-1" data-testid="offer-row" data-status={o.status}>
          <span>Offered: <b style={{color:"#26296b"}}>{l2What(o)}</b></span>
          <span style={{fontSize:11, fontWeight:800, letterSpacing:".04em", textTransform:"uppercase", borderRadius:99, padding:"1px 8px", background:st[1], color:st[2]}}>{st[0]}</span>
          {o.status === "sent" ? <button className="underline" style={{fontSize:12, color:"#6d6f9c"}} onClick={() => withdraw(o)} data-testid="offer-withdraw">Withdraw</button> : null}
        </div>); })}
      {!open ? <button onClick={start} className="pb-act mt-1.5" style={{padding:"2px 10px", fontSize:12}} data-testid="offer-open">Offer a new regular time</button> : (
        <div className="mt-2 p-3 rounded-xl" style={{background:"#f6f6fb", border:"1px solid #ecebf3"}} data-testid="offer-form">
          <div className="flex flex-wrap items-center gap-2">
            <select style={sel} value={f.day} onChange={e => setF({ ...f, day: e.target.value })} aria-label="Day" data-testid="offer-day">{L2_DAYS.map(d => <option key={d}>{d}</option>)}</select>
            <select style={sel} value={f.time} onChange={e => setF({ ...f, time: e.target.value })} aria-label="Time" data-testid="offer-time">{l2Times().map(t => <option key={t} value={t}>{l2Clock(t)}</option>)}</select>
            <select style={sel} value={f.minutes} onChange={e => setF({ ...f, minutes: e.target.value })} aria-label="Length">{[30, 45, 60].map(m => <option key={m} value={m}>{m} min</option>)}</select>
            <span>from</span><input type="date" style={sel} value={f.from} onChange={e => setF({ ...f, from: e.target.value })} aria-label="Starts on" data-testid="offer-from"/>
          </div>
          <input className="input mt-2" style={{fontSize:13}} maxLength={300} placeholder="A line for the family (optional)" value={f.note} onChange={e => setF({ ...f, note: e.target.value })}/>
          <p className="mt-1.5" style={{fontSize:11.5, color:"#6d6f9c"}}>The family sees it on their lesson page and taps Yes or No. Their answer comes to your Today tab. Nothing in the schedule changes until you change it in Edit.</p>
          {msg ? <p style={{color:"#b8421f", fontSize:12}}>{msg}</p> : null}
          <div className="flex gap-2 mt-2">
            <button onClick={send} disabled={busy} className="btn-primary text-xs py-2 px-4" data-testid="offer-send">{busy ? "Sending…" : "Offer this time"}</button>
            <button onClick={() => setOpen(false)} className="btn-ghost text-xs py-2 px-3">Cancel</button>
          </div>
        </div>)}
    </div>
  );
}
function OffersInbox({ students, onOpen }) {
  const [rows, setRows] = React.useState([]);
  const load = React.useCallback(() => {
    _supabase.from("time_offers").select("*").in("status", ["yes", "no"]).eq("done", false).order("answered_at", { ascending: false }).limit(30)
      .then(({ data, error }) => setRows(error ? [] : (data || [])), () => setRows([]));
  }, []);
  React.useEffect(() => { load(); window.addEventListener("focus", load); return () => window.removeEventListener("focus", load); }, []);
  if (!rows.length) return null;
  const done = async (o) => { await _supabase.from("time_offers").update({ done: true }).eq("id", o.id); load(); };
  return (
    <div className="card p-5 mb-6 fade-in" data-testid="offers-inbox">
      <h2 className="font-bold mb-1" style={{fontSize:15, color:"#26296b"}}>Answers to new times</h2>
      {rows.map(o => { const s = students.find(x => String(x.id) === String(o.student_id)); const st = L2_ST[o.status]; return (
        <div key={o.id} className="py-3" style={{borderTop:"1px solid #ecebf3"}} data-testid="offers-inbox-row" data-status={o.status}>
          <div className="flex flex-wrap items-center gap-2">
            <b style={{color:"#26296b", cursor: s ? "pointer" : "default"}} onClick={() => s && onOpen && onOpen(s)}>{s ? s.name : "A student"}</b>
            <span style={{fontSize:11, fontWeight:800, letterSpacing:".04em", textTransform:"uppercase", borderRadius:99, padding:"1px 8px", background:st[1], color:st[2]}}>{st[0]}</span>
          </div>
          <div className="text-sm mt-0.5" style={{color:"#4a4d86"}}>{l2What(o)}{o.status === "yes" ? " · change the lesson time in Edit for that date" : " · offer another time if there is one"}</div>
          <button onClick={() => done(o)} className="pb-act mt-2" style={{padding:"3px 11px", fontSize:12.5}} data-testid="offers-inbox-done">Done</button>
        </div>); })}
    </div>
  );
}
</script>
<script type="text/babel">
'''
# put the components at the end of block 1
i = s.index('</script>\n<script type="text/babel">', s.index('<script type="text/babel">'))
s = s[:i] + COMP.lstrip('\n').replace('</script>\n<script type="text/babel">\n', '', 0) + s[i + len('</script>\n<script type="text/babel">'):] if False else s[:i] + COMP.lstrip('\n')[:-len('</script>\n<script type="text/babel">\n')] + s[i:]
rep('''            return { ...s, avail: { cells: r.avail.cells || [], pref: r.avail.pref || [], note: r.avail.note || "", at: theirs, from: "family" } };''',
    '''            return { ...s, avail: { cells: r.avail.cells || [], pref: r.avail.pref || [], note: r.avail.note || "", at: theirs, from: "family", wantFrom: r.avail.from || "" } };''')
rep('''              {student.avail && student.avail.note ? <span data-testid="detail-avail-note" style={{fontStyle:"italic"}}>“{student.avail.note}”</span> : null}''',
    '''              {student.avail && student.avail.note ? <span data-testid="detail-avail-note" style={{fontStyle:"italic"}}>“{student.avail.note}”</span> : null}
              {student.avail && student.avail.wantFrom ? <span data-testid="detail-avail-wantfrom" style={{fontWeight:600, color:"#26296b"}}>wants it from {fmtShort(student.avail.wantFrom)}</span> : null}''')
rep('''            {availEd && onPatch ? <AvailEditor''', '''            <TimeOffers student={student}/>
            {availEd && onPatch ? <AvailEditor''')
rep('''        {tab==="today" && (
          <RequestsInbox userId={userId}''', '''        {tab==="today" && <OffersInbox students={students} onOpen={s=>{setSelected(s);setView("detail");setTab("students");}}/>}
        {tab==="today" && (
          <RequestsInbox userId={userId}''')
open(dst, 'w', encoding='utf-8').write(s); print('ok')
