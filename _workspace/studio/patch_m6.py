#!/usr/bin/env python3
"""Studio M6 (her 29 Dec 16:41-16:43): Schedule › Confirm. One line per family for the next term:
who keeps their time, who must move, who to contact, what each is waiting for. Exact-once replacements."""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit("expected %d, found %d: %r" % (count, n, old[:80]))
    s = s.replace(old, new)

# 1. the parts: Week · Confirm · New times · Requests; two by two on a phone
rep('''  const P = [["week", "Week", "The lesson calendar"], ["times", "New times", "Families' times · offer one"], ["requests", "Requests", "Changes and cancellations"]];''',
    '''  const P = [["week", "Week", "The lesson calendar"], ["confirm", "Confirm", "Next term · who to contact"], ["times", "New times", "Families' times · offer one"], ["requests", "Requests", "Changes and cancellations"]];''')
rep('''style={{display:"grid", gridTemplateColumns:"repeat(3, minmax(0, 1fr))", gap:8}}>''',
    '''style={{display:"grid", gridTemplateColumns:"repeat(4, minmax(0, 1fr))", gap:8}}>''')
rep('''  @media (max-width: 480px) { .sched-sub { display: none !important; }''',
    '''  @media (max-width: 640px) { [data-testid=sched-parts] { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; } }
  @media (max-width: 480px) { .sched-sub { display: none !important; }''')

# 2. the view, at the end of the first babel block (after FitList)
COMP = r'''
/* ═══ Studio M6 (her 29 Dec 16:41): Schedule › Confirm, the next term family by family ═══
   Kept per student in extra.confirm = { "<term key>": { st: "keep" | "move", at, asked, prevNC } }.
   keep -> notConfirmed off; move -> notConfirmed on (dashed on the Week, picked for New times); Undo puts notConfirmed back.
   asked = the day she texted the family or tapped "Asked", so the family moves to "Waiting".
   The time shown is the regular time at the term's first week (a "from this week on" move counts). */
const CF_GROUPS = [
  ["contact", "Contact", "Ask these families for their free times."],
  ["set", "Ready to set", "Their free times or their Yes are in: set it in New times."],
  ["check", "To check", "Does the lesson time still work? Tap Keeps time or Must move."],
  ["wait", "Waiting for families", "Asked already. Tap their answer when it comes."],
  ["ok", "Confirmed", "Keeping their time, or moved to a new one."],
];
const cfLong = (d) => new Date(d + "T12:00:00").toLocaleDateString("en-AU", { weekday: "long", day: "numeric", month: "long" });
const cfAddDays = (ymd, n) => { const d = new Date(ymd + "T12:00:00"); d.setDate(d.getDate() + n); return ymdLocal(d); };
// the term to confirm: the next one, kept for two weeks after its first day while the last answers come in
function cfNextTerm(studio, today) {
  const ts = Object.entries((studio && studio.terms) || {}).filter(([k, t]) => t && t.start && t.end && t.start >= cfAddDays(today, -14)).sort((a, b) => a[1].start.localeCompare(b[1].start));
  return ts.length ? { key: ts[0][0], start: ts[0][1].start, end: ts[0][1].end } : null;
}
const cfTermName = (k) => { const m = /^(\d{4})-T(\d)$/.exec(k || ""); return m ? "Term " + m[2] + ", " + m[1] : (k || "Next term"); };
const cfMonday = (ymd) => { const d = new Date(ymd + "T12:00:00"); d.setDate(d.getDate() - ((d.getDay() + 6) % 7)); return ymdLocal(d); };
// the regular time in the term's first week: a "from this week on" move wins over the saved time
function cfSlot(s, overrides, termStart, idx) {
  const day = idx === 2 ? s.lessonDay2 : s.lessonDay, time = idx === 2 ? s.lessonTime2 : s.lessonTime;
  if (!day) return null;
  const wk = cfMonday(termStart);
  const from = Object.entries(overrides || {}).filter(([k]) => k.startsWith("from/") && k.endsWith("/" + s.id + "/" + idx))
    .map(([k, v]) => ({ fw: k.split("/")[1], ...v })).filter(e => e.fw <= wk).sort((a, b) => b.fw.localeCompare(a.fw))[0];
  if (from && from.skip) return null;
  return from && from.day ? { day: from.day, time: from.time } : { day, time };
}
function cfTimeText(s, overrides, termStart) {
  const a = cfSlot(s, overrides, termStart, 1); if (!a) return "";
  const b = (s.lessonsPerWeek == 2 || s.lessonsPerWeek === "2") ? cfSlot(s, overrides, termStart, 2) : null;
  const one = (x) => x.day + "s at " + l2Clock(x.time);
  return (s.lessonsPerWeek === "fortnightly" ? "every second " + a.day + " at " + l2Clock(a.time) : "on " + one(a)) + (b ? " and " + one(b) : "");
}
const cfShortTime = (s, overrides, termStart) => { const a = cfSlot(s, overrides, termStart, 1); return a ? a.day.slice(0, 3) + " " + l2Clock(a.time) + (s.lessonsPerWeek === "fortnightly" ? ", fortnightly" : "") : "no time yet"; };
const CF_KEEP_MSG = (s, term, url, timeText) => "Hi! " + cfTermName(term.key) + " starts on " + cfLong(term.start) + ". " + firstNameOf(s.name) + "'s lesson stays " + timeText + ". Please reply yes to confirm."
  + (url ? " If that no longer works, please mark the times that suit you here and press Save:\n" + url + "&times" : " If that no longer works, please let me know.");
const CF_MOVE_MSG = (s, term, url) => "Hi! From " + cfTermName(term.key) + " (starts " + cfLong(term.start) + ") " + firstNameOf(s.name) + "'s lesson needs a new time. Please tap every time your child could come each week, mark your best times if you have them, and press Save:\n" + url + "&times\nI will then offer a time on the same page for you to confirm.";
const cfLocalDay = (ts) => { const d = new Date(ts); return isNaN(d) ? "" : ymdLocal(d); };
function cfState(s, tk, offers, since) {
  const c = (s.confirm && s.confirm[tk]) || null;
  const mine = offers.filter(o => String(o.student_id) === String(s.id));
  const recent = (o) => cfLocalDay(o.created_at) >= since;   // offers from the last four months
  const yes = mine.find(o => o.status === "yes" && !o.done && recent(o)), sent = mine.find(o => o.status === "sent" && recent(o));
  const moving = !s.lessonDay || (c && c.st === "move");
  const fam = !!(s.avail && s.avail.from === "family" && (s.avail.cells || []).length);
  const famDay = fam ? cfLocalDay(s.avail.at) : "";
  if (yes) return { g: "set", c, line: "Said yes to " + yes.day + "s " + l2Clock(yes.time) + (yes.from_date ? " from " + fmtShort(yes.from_date) : "") };
  if (sent) return { g: "wait", c, offer: true, line: "Offered " + sent.day + "s " + l2Clock(sent.time) + ": waiting for their answer" };
  if (moving && c && c.st === "move") {   // a Yes set after she marked Must move: moved
    const set = mine.find(o => o.status === "yes" && o.done && cfLocalDay(o.answered_at || o.created_at) >= (c.at || ""));
    if (set && s.lessonDay) return { g: "ok", c, moved: true, line: "Moved to " + set.day + "s " + l2Clock(set.time) + (set.from_date ? " from " + fmtShort(set.from_date) : "") };
  }
  if (moving) {
    const what = !s.lessonDay ? "No lesson time yet" : "Must move";
    const after = c ? (c.asked || c.at || "") : "";
    if (fam && (!s.lessonDay ? (!after || famDay >= after) : famDay >= after)) return { g: "set", c, line: what + " · their free times are in (" + fmtShort(famDay) + ")" };
    if (c && c.asked) return { g: "wait", c, line: what + " · asked for free times on " + fmtShort(c.asked) };
    return { g: "contact", c, line: !s.lessonDay ? "Ask for their free times" : "Must move · ask for their free times" };
  }
  if (c && c.st === "keep") return { g: "ok", c, line: "Keeps this time" };
  if (c && c.asked) return { g: "wait", c, ask: true, line: "Asked on " + fmtShort(c.asked) + " if this time still works" };
  return { g: "check", c, line: s.notConfirmed ? "Marked not confirmed" : "Not checked yet" };
}
const CF_STYLE = { ok: ["#e8f4ee", "1.5px solid #2e8a6e", "#1f6b53"], check: ["#ffffff", "1.5px solid rgba(38,41,107,0.35)", "#26296b"], contact: ["#fdece5", "1.5px solid #e4572e", "#b8421f"],
  set: ["#26296b", "1.5px solid #26296b", "#ffffff"], wait: ["#f2f2f8", "1.5px dashed #9a9cc0", "#4a4d86"] };
const CF_DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];
// the term's first week as a calendar, each lesson coloured by where its family stands
function CfCalendar({ items, pick, onPick }) {
  const days = CF_DAYS.filter(d => items.some(i => i.day === d));
  if (!items.length) return <div className="card p-5 mb-4"><p className="text-sm" style={{color:"#6d6f9c"}}>No lesson times yet.</p></div>;
  const start = Math.floor(Math.min(...items.map(i => i.m)) / 60) * 60, end = Math.ceil(Math.max(...items.map(i => i.m + i.dur)) / 60) * 60;
  const PX = 1.3, H = (end - start) * PX;
  const placed = [];
  days.forEach(d => {   // side by side when two lessons overlap
    const list = items.filter(i => i.day === d).sort((a, b) => a.m - b.m || a.name.localeCompare(b.name));
    let group = [], gEnd = -1;
    const flush = () => { const lanes = []; group.forEach(it => { let k = lanes.findIndex(e => e <= it.m); if (k < 0) { k = lanes.length; lanes.push(0); } lanes[k] = it.m + it.dur; it.lane = k; }); group.forEach(it => { it.lanes = lanes.length; placed.push(it); }); group = []; };
    list.forEach(it => { if (group.length && it.m >= gEnd) flush(); group.push({ ...it }); gEnd = Math.max(gEnd, it.m + it.dur); });
    flush();
  });
  const hours = []; for (let h = start; h < end; h += 60) hours.push(h);
  return (
    <div className="card mb-4" data-testid="cf-cal" style={{padding:"12px 8px 12px 4px", overflowX:"auto"}}>
      <div style={{display:"grid", gridTemplateColumns:"44px repeat(" + days.length + ", minmax(104px, 1fr))", minWidth: 44 + days.length * 104}}>
        <div/>
        {days.map(d => <div key={d} style={{textAlign:"center", fontWeight:800, fontSize:13, color:"#26296b", paddingBottom:6}}>{d.slice(0, 3)}</div>)}
        <div style={{position:"relative", height:H}}>
          {hours.map(h => <div key={h} style={{position:"absolute", top:(h - start) * PX - 6, right:6, fontSize:10.5, color:"#9a9cc0"}}>{l2Clock(fitHHMM(h)).replace(" ", "")}</div>)}
        </div>
        {days.map(d => (
          <div key={d} style={{position:"relative", height:H, borderLeft:"1px solid #ecebf3"}}>
            {hours.map(h => <div key={h} style={{position:"absolute", left:0, right:0, top:(h - start) * PX, borderTop:"1px solid #f2f2f8"}}/>)}
            {placed.filter(it => it.day === d).map(it => { const [bg, bd, fg] = CF_STYLE[it.g] || CF_STYLE.check, h = Math.max(it.dur * PX - 2, 22), on = pick === it.sid; return (
              <button key={it.key} onClick={() => onPick(on ? null : it.sid)} data-testid="cf-cal-block" data-student={it.sid} data-group={it.g} title={it.name + " · " + l2Clock(fitHHMM(it.m))}
                style={{position:"absolute", top:(it.m - start) * PX + 1, height:h, left:"calc(" + (it.lane * 100 / it.lanes) + "% + 2px)", width:"calc(" + (100 / it.lanes) + "% - 4px)",
                  background:bg, border:bd, color:fg, borderRadius:7, padding:"2px 5px", textAlign:"left", overflow:"hidden", cursor:"pointer", lineHeight:1.15,
                  boxShadow: on ? "0 0 0 2.5px #e4572e" : "none", zIndex: on ? 2 : 1}}>
                <b style={{fontSize:12, display:"block", whiteSpace:"nowrap", overflow:"hidden", textOverflow:"ellipsis"}}>{it.name}</b>
                {h >= 34 ? <span style={{fontSize:10.5, opacity:0.85, whiteSpace:"nowrap"}}>{l2Clock(fitHHMM(it.m))}</span> : null}
              </button>); })}
          </div>))}
      </div>
    </div>
  );
}
function ConfirmView({ students, overrides, onPatch }) {
  const studio = useStudioSettings();
  const today = ymdLocal(new Date());
  const term = cfNextTerm(studio, today);
  const [offers, setOffers] = React.useState(null), [links, setLinks] = React.useState({});
  const [copied, setCopied] = React.useState(""), [busy, setBusy] = React.useState(""), [showOk, setShowOk] = React.useState(false), [err, setErr] = React.useState("");
  const [view, setViewRaw] = React.useState(() => { try { return localStorage.getItem("pb_cf_view") || (window.innerWidth < 640 ? "list" : "cal"); } catch (e) { return "cal"; } });
  const setView = (v) => { setViewRaw(v); try { localStorage.setItem("pb_cf_view", v); } catch (e) {} };
  const [pick, setPick] = React.useState(null);
  const load = React.useCallback(() => {
    _supabase.from("time_offers").select("id,student_id,day,time,from_date,status,done,answered_at,created_at").order("created_at", { ascending: false }).limit(500)
      .then(({ data, error }) => setOffers(error ? [] : (data || [])), () => setOffers([]));
    _supabase.from("student_links").select("student_id,token,active").then(({ data }) => {
      const m = {}; (data || []).forEach(r => { if (r.active !== false) m[String(r.student_id)] = r; }); setLinks(m); }, () => {});
  }, []);
  React.useEffect(() => { load(); const f = () => load(); window.addEventListener("focus", f); return () => window.removeEventListener("focus", f); }, []);
  if (!term) return <div className="card p-5" data-testid="cf-noterm"><p className="text-sm" style={{color:"#6d6f9c"}}>No term ahead. Add the next term in Fees › Settings.</p></div>;
  if (offers === null) return <div className="card p-5"><p className="text-sm" style={{color:"#6d6f9c"}}>Loading…</p></div>;
  const tk = term.key, since = cfAddDays(today, -120);
  const people = students.filter(s => !s.paused).slice().sort((a, b) => (a.test ? 1 : 0) - (b.test ? 1 : 0) || a.name.localeCompare(b.name));
  const rows = people.map(s => ({ s, ...cfState(s, tk, offers, since) }));
  const real = rows.filter(r => !r.s.test), by = {}; CF_GROUPS.forEach(([g]) => { by[g] = rows.filter(r => r.g === g); });
  const okN = real.filter(r => r.g === "ok").length;
  const save = async (s, rec, extra) => {
    setBusy(s.id); setErr("");
    const conf = { ...(s.confirm || {}) };
    if (rec) conf[tk] = { ...(conf[tk] || {}), ...rec }; else delete conf[tk];
    try { await onPatch(s, { confirm: conf, ...(extra || {}) }); } catch (e) { setErr("Could not save."); }
    setBusy("");
  };
  const prevNC = (s, c) => (c && c.prevNC !== undefined) ? c.prevNC : !!s.notConfirmed;
  const keep = (s, c) => save(s, { st: "keep", at: today, prevNC: prevNC(s, c) }, { notConfirmed: false });
  const move = (s, c) => save(s, { st: "move", at: today, asked: "", prevNC: prevNC(s, c) }, { notConfirmed: true });
  const undo = (s, c) => save(s, null, { notConfirmed: prevNC(s, c) || undefined });
  const asked = (s) => save(s, { asked: today });
  const copy = (id, text) => {
    const done = () => { setCopied(id); setTimeout(() => setCopied(""), 1500); };
    try { navigator.clipboard.writeText(text).then(done, () => window.prompt("Copy:", text)); } catch (e) { window.prompt("Copy:", text); }
  };
  const makeLink = async (s) => {
    setBusy(s.id); setErr("");
    const { error } = await _supabase.from("student_links").insert([{ student_id: s.id, display_name: firstNameOf(s.name).slice(0, 40), token: makeToken() }]);
    setBusy(""); if (error) { setErr("Could not make the link: " + error.message); return; } load();
  };
  const goTimes = () => window.dispatchEvent(new CustomEvent("pb-go", { detail: { tab: "schedule", part: "times" } }));
  const contactLine = (s) => { const c = [s.payer, s.mobile, s.email].filter(x => x && String(x).trim()); return c.length ? c.join(" · ") : "No mobile or email saved"; };
  const row = (r) => {
    const s = r.s, c = r.c, L = links[String(s.id)], url = L ? lessonLinkUrl(L.token) : "", b = busy === s.id;
    const timeText = cfTimeText(s, overrides, term.start);
    const askMsg = !url ? "" : !s.lessonDay ? TIMES_LINK_MSG(url, true) : CF_MOVE_MSG(s, term, url);
    const keepMsg = s.lessonDay ? CF_KEEP_MSG(s, term, url, timeText) : "";
    const isMove = c && c.st === "move";
    return (
      <div key={s.id} className="cf-row" data-testid="cf-row" data-student={s.id} data-group={r.g} style={{display:"flex", flexWrap:"wrap", alignItems:"center", gap:"6px 10px", padding:"10px 0", borderTop:"1px solid #ecebf3"}}>
        <div style={{flex:"1 1 220px", minWidth:0}}>
          <div style={{fontSize:14.5, color:"#26296b"}}><b>{s.name}</b><span style={{color:"#6d6f9c"}} data-testid="cf-time"> · {cfShortTime(s, overrides, term.start)}</span></div>
          <div data-testid="cf-line" style={{fontSize:12.5, color: r.g === "ok" ? "#2e8a6e" : "#4a4d86", fontWeight:600}}>{r.line}</div>
          {r.g === "contact" || r.g === "check" || r.ask ? <div data-testid="cf-contact" style={{fontSize:11.5, color:"#8a8cb0"}}>{contactLine(s)}</div> : null}
        </div>
        <div className="flex flex-wrap gap-2" style={{alignItems:"center"}}>
          {r.g === "contact" ? (!url ? <button className="pb-act primary" disabled={b} onClick={() => makeLink(s)} data-testid="cf-make">Make their link</button> : <>
            {s.mobile ? <a className="pb-act primary" href={feeSms(s, askMsg)} onClick={() => asked(s)} data-testid="cf-text-times">Text: free times</a> : null}
            <button className={"pb-act" + (s.mobile ? "" : " primary")} onClick={() => copy("t" + s.id, askMsg)} data-testid="cf-copy-times">{copied === "t" + s.id ? "Copied" : "Copy message"}</button>
            <button className="pb-act" disabled={b} onClick={() => asked(s)} data-testid="cf-asked">Asked ✓</button>
          </>) : null}
          {r.g === "set" ? <button className="pb-act primary" onClick={goTimes} data-testid="cf-go-times">Open New times ›</button> : null}
          {r.offer ? <button className="pb-act" onClick={goTimes} data-testid="cf-go-times">See the offer ›</button> : null}
          {r.g === "check" || r.ask ? <>
            <button className="pb-act primary" disabled={b} onClick={() => keep(s, c)} data-testid="cf-keep">Keeps time</button>
            <button className="pb-act" disabled={b} onClick={() => move(s, c)} data-testid="cf-move">Must move</button>
            {s.mobile && !r.ask ? <a className="pb-act" href={feeSms(s, keepMsg)} onClick={() => asked(s)} data-testid="cf-text-keep">Text to ask</a> : null}
            <button className="pb-act" onClick={() => copy("k" + s.id, keepMsg)} data-testid="cf-copy-keep">{copied === "k" + s.id ? "Copied" : "Copy message"}</button>
            {!r.ask ? <button className="pb-act" disabled={b} onClick={() => asked(s)} data-testid="cf-asked">Asked ✓</button> : null}
          </> : null}
          {r.g === "wait" && !r.ask && !r.offer && isMove ? <>
            {url ? <button className="pb-act" onClick={() => copy("t" + s.id, askMsg)} data-testid="cf-copy-again">{copied === "t" + s.id ? "Copied" : "Copy message again"}</button> : null}
            <button className="pb-act" disabled={b} onClick={() => keep(s, c)} data-testid="cf-keep">Keeps time after all</button>
          </> : null}
          {r.g === "contact" && isMove ? <button className="pb-act" disabled={b} onClick={() => keep(s, c)} data-testid="cf-keep">Keeps time after all</button> : null}
          {c && (c.st || c.asked) && !r.moved ? <button className="pb-act quiet" disabled={b} onClick={() => undo(s, c)} data-testid="cf-undo">{c.st === "keep" ? "Undo Keeps time" : c.st === "move" ? "Undo Must move" : "Undo Asked"}</button> : null}
        </div>
      </div>);
  };
  return (
    <div data-testid="confirm">
      <div className="card p-5 mb-5">
        <h2 className="font-bold" style={{fontSize:17, color:"#26296b"}} data-testid="cf-title">{cfTermName(tk)} · starts {cfLong(term.start)}</h2>
        <p className="text-sm mt-1" style={{color:"#4a4d86"}}>Every family once: does their lesson time still work? <b data-testid="cf-progress">{okN} of {real.length}</b> confirmed.</p>
        <div style={{height:8, borderRadius:99, background:"#ecebf3", marginTop:8, overflow:"hidden"}}><div style={{height:"100%", width:(real.length ? Math.round(okN * 100 / real.length) : 0) + "%", background:"#2e8a6e"}}/></div>
        <div className="flex flex-wrap gap-2 mt-3" data-testid="cf-counts">
          {CF_GROUPS.map(([g, label]) => { const k = real.filter(r => r.g === g).length; return <span key={g} data-testid={"cf-count-" + g} style={{fontSize:12.5, fontWeight:700, padding:"3px 10px", borderRadius:99, background: g === "contact" && k ? "#e4572e" : "#f2f2f8", color: g === "contact" && k ? "#fff" : "#26296b"}}>{label} {k}</span>; })}
        </div>
        {err ? <p className="text-sm mt-2" style={{color:"#b8421f"}}>{err}</p> : null}
        <div className="flex flex-wrap items-center gap-2 mt-3">
          <div role="tablist" aria-label="Confirm view" style={{display:"inline-flex", border:"1.5px solid rgba(38,41,107,0.25)", borderRadius:99, overflow:"hidden"}}>
            {[["cal", "Calendar"], ["list", "List"]].map(([k, label]) => <button key={k} role="tab" aria-selected={view === k ? "true" : "false"} onClick={() => setView(k)} data-testid={"cf-view-" + k}
              style={{padding:"6px 16px", fontSize:13, fontWeight:700, border:"none", cursor:"pointer", background: view === k ? "#26296b" : "transparent", color: view === k ? "#fff" : "#26296b"}}>{label}</button>)}
          </div>
          {view === "cal" ? <span className="flex flex-wrap gap-2" data-testid="cf-legend" style={{fontSize:11.5, color:"#4a4d86"}}>
            {CF_GROUPS.map(([g, label]) => <span key={g} style={{display:"inline-flex", alignItems:"center", gap:4}}><span style={{width:12, height:12, borderRadius:3, background:CF_STYLE[g][0], border:CF_STYLE[g][1]}}/>{label}</span>)}
          </span> : null}
        </div>
      </div>
      {view === "cal" ? (() => {
        const items = [];
        rows.forEach(r => [1, 2].forEach(idx => {
          if (r.s.test) return;   // a test student (e.g. at 12 am) would stretch the day; it sits under the calendar
          if (idx === 2 && !(r.s.lessonsPerWeek == 2 || r.s.lessonsPerWeek === "2")) return;
          const a = cfSlot(r.s, overrides, term.start, idx); if (!a || !a.time) return;
          const dur = (idx === 2 ? +r.s.lessonDuration2 : 0) || +r.s.lessonDuration || 45;
          items.push({ key: r.s.id + "/" + idx, sid: r.s.id, name: r.s.name, day: a.day, m: fitMin(a.time), dur, g: r.g });
        }));
        const noTime = rows.filter(r => !r.s.lessonDay || r.s.test), picked = rows.find(r => r.s.id === pick);
        return <>
          <p className="text-xs mb-2" style={{color:"#6d6f9c"}}>The first week of {cfTermName(tk)}. Tap a lesson to confirm it or mark it to move.</p>
          <CfCalendar items={items} pick={pick} onPick={setPick}/>
          {noTime.length ? <div className="card p-4 mb-4" data-testid="cf-notime"><b style={{fontSize:13.5, color:"#26296b"}}>Not on the calendar ({noTime.length})</b><span style={{fontSize:12, color:"#6d6f9c"}}> · no lesson time yet, or a test student</span>
            <div className="flex flex-wrap gap-2 mt-2">{noTime.map(r => <button key={r.s.id} className="pb-act" onClick={() => setPick(r.s.id)} data-testid="cf-notime-chip" style={{borderColor: CF_STYLE[r.g][1].split(" ").slice(2).join(" ")}}>{firstNameOf(r.s.name)}</button>)}</div></div> : null}
          {picked ? <div className="card p-4" data-testid="cf-picked" style={{position:"sticky", bottom:12, zIndex:5, boxShadow:"0 6px 24px rgba(38,41,107,0.18)"}}>
            <div className="flex items-center"><b style={{fontSize:13, color:"#6d6f9c"}}>{(CF_GROUPS.find(x => x[0] === picked.g) || [])[1]}</b>
              <button className="pb-act quiet" style={{marginLeft:"auto", padding:"2px 10px"}} onClick={() => setPick(null)} data-testid="cf-picked-close" aria-label="Close">✕</button></div>
            {row(picked)}</div> : null}
        </>;
      })() : null}
      {view === "list" && CF_GROUPS.map(([g, label, help]) => {
        const list = by[g]; if (!list.length) return null;
        const folded = g === "ok" && !showOk;
        return (
          <div key={g} className="card p-5 mb-4" data-testid={"cf-group-" + g}>
            <div className="flex items-center gap-2" style={{flexWrap:"wrap"}}>
              <h3 className="font-bold" style={{fontSize:15.5, color: g === "contact" ? "#b8421f" : "#26296b", margin:0}}>{label} <span style={{fontWeight:600, color:"#8a8cb0"}}>({list.length})</span></h3>
              {g === "ok" ? <button className="pb-act" style={{marginLeft:"auto"}} onClick={() => setShowOk(x => !x)} data-testid="cf-ok-toggle">{showOk ? "Hide" : "Show"}</button> : null}
            </div>
            <p className="text-xs mt-1 mb-1" style={{color:"#6d6f9c"}}>{help}</p>
            {folded ? null : list.map(row)}
          </div>);
      })}
    </div>
  );
}
'''
anchor = '''      <p style={{fontSize:11.5, color:"#9a9cc0", margin:"6px 0 8px"}}>Crossed out: you have a lesson then. Filled: their 1st, 2nd or 3rd choice.</p>
    </div>
  );
}
'''
rep(anchor, anchor + COMP)

# 3. the App: render it; the calendar only for Week and New times
rep('''        {tab==="schedule" && schedPart==="requests" && (''',
    '''        {tab==="schedule" && schedPart==="confirm" && <ConfirmView students={students} overrides={overrides} onPatch={patchStudent}/>}
        {tab==="schedule" && schedPart==="requests" && (''')
rep('''        {tab==="schedule" && schedPart!=="requests" && (''',
    '''        {tab==="schedule" && (schedPart==="week" || schedPart==="times") && (''')
open(dst, "w", encoding="utf-8").write(s)
print("ok", len(s))
