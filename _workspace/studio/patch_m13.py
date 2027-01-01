#!/usr/bin/env python3
"""Studio M13 (her 1 Jan 2027 19:43-19:48): the terms follow the NSW public school terms (Term 1 2027 from Wed 3 Feb,
the students' first day), and the school holidays are teaching weeks: a lesson between two terms is a lesson (on the
Schedule, on the month's invoice); a student who is away for those holidays is marked on the Week ("Who is away?"),
which takes each of their lessons in those weeks off (a skip per week, as "Take off the schedule" does).
Closed ranges (Close days) and Settings days are unchanged. Term invoices (By term) are unchanged.
Usage: python3 patch_m13.py <in.html> <out.html>   (each replacement must match exactly once)"""
import sys

src = open(sys.argv[1], encoding="utf-8").read()


def rep(old, new, label):
    global src
    n = src.count(old)
    if n != 1:
        sys.exit(f"{label}: expected 1 match, found {n}")
    src = src.replace(old, new)


# 1. Term 1 2027 from Wed 3 Feb (NSW public schools, Eastern division; education.nsw.gov.au/schooling/calendars/2027, read 1 Jan 2027)
rep("""  // Her own terms, close to the NSW public school terms (education.nsw.gov.au, read 9 Dec 2026). Term 1 starts Thu 28 Jan 2027 (her 11 Dec: schools differ).
  terms: { "2027-T1": { start: "2027-01-28", end: "2027-04-09" },""",
    """  // The NSW public school terms, Eastern division, first to last day for students (education.nsw.gov.au/schooling/calendars/2027,
  // read 1 Jan 2027; her 1 Jan 2027 19:43: public schools, since private schools all differ). Studio M13: Term 1 from Wed 3 Feb.
  terms: { "2027-T1": { start: "2027-02-03", end: "2027-04-09" },""", "default terms")

# 2. a day between terms is not a reason for no lesson
rep("""if ((studio && studio.holidays || []).includes(ymd)) return "A closed day (Settings)"; return stOutTerm(studio, ymd) ? "Outside your terms" : ""; };""",
    """if ((studio && studio.holidays || []).includes(ymd)) return "A closed day (Settings)"; return ""; };   // Studio M13: days between terms are lessons""",
    "stOffWhy")

# 3. the Week: only closed days are off
rep("""closed = sxClosed(studio, date) || stOutTerm(studio, date);   // Studio F19: outside every term""",
    """closed = sxClosed(studio, date);   // Studio M13: the school holidays are lessons (F19 greyed every day outside the terms)""",
    "week closed")
rep("""for (let i = 0; i < 30 && (sxClosed(studio, ymdLocal(d)) || stOutTerm(studio, ymdLocal(d))); i++) d.setDate(d.getDate() + 7);""",
    """for (let i = 0; i < 30 && sxClosed(studio, ymdLocal(d)); i++) d.setDate(d.getDate() + 7);""",
    "new time first lesson")

# 4. the month's invoice counts every week, the school holidays too (closed days and skips stay out)
rep("""    if (!inTerm(regYmd) && !(stOutTerm(studio, regYmd) && (sxW(s, wk, slot) || {}).st === "anyway")) continue;   // Studio F19: outside the terms, unless "Lesson anyway"
""", """    // Studio M13: no term test here any more; the school holidays are lessons unless the student is marked away (a skip)
""", "month invoice")

# 5. helpers: the stretches between terms, and a student's lessons in one
rep("""// why a lesson is off (the lesson menu's note)
""", """// Studio M13 (her 1 Jan 2027): the stretches between two terms (the school holidays), which are teaching weeks
function stGaps(studio) {
  const ts = stTerms(studio).slice().sort((a, b) => a.start.localeCompare(b.start)), out = [];
  for (let i = 0; i + 1 < ts.length; i++) {
    const a = new Date(ts[i].end + "T12:00:00"), b = new Date(ts[i + 1].start + "T12:00:00");
    a.setDate(a.getDate() + 1); b.setDate(b.getDate() - 1);
    const from = ymdLocal(a), to = ymdLocal(b);
    if (to < from) continue;
    const mid = new Date((a.getTime() + b.getTime()) / 2).getMonth();
    out.push({ from, to, season: [11, 0, 1].includes(mid) ? "Summer" : mid <= 4 ? "Autumn" : mid <= 7 ? "Winter" : "Spring" });
  }
  return out;
}
// a student's regular lessons in a stretch of days, week by week (Monday keys; the Week's Sunday-to-Saturday weeks):
// [{ wk, slot, date, moved, skipped, key }]
function stGapLessons(s, gap, studio, overrides) {
  const out = [], o = overrides || {}, DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  const mon0 = new Date(gap.from + "T12:00:00"); mon0.setDate(mon0.getDate() - ((mon0.getDay() + 6) % 7) - 7);
  const startMon = s.startDate ? ymdLocal(feeMonday(new Date(s.startDate + "T12:00:00"))) : null;
  for (let n = 0; n < 60; n++) {
    const mon = new Date(mon0); mon.setDate(mon0.getDate() + 7 * n);
    const wk = ymdLocal(mon); if (ymdLocal(new Date(mon.getTime() - 864e5)) > gap.to) break;
    [1, 2].forEach(slot => {
      const reg = slot === 2 ? s.lessonDay2 : s.lessonDay;
      if (!reg || (slot === 2 && !(s.lessonsPerWeek == 2))) return;
      if (slot === 1 && s.lessonsPerWeek === "fortnightly" && startMon && Math.round((new Date(wk + "T12:00:00") - new Date(startMon + "T12:00:00")) / 6048e5) % 2 !== 0) return;
      const ov = feeOverride(o, s.id, slot, wk), day = ov && !ov.skip && DAYS.includes(ov.day) ? ov.day : reg;
      const d = new Date(mon); d.setDate(mon.getDate() - 1 + DAYS.indexOf(day));
      const date = ymdLocal(d);
      if (date < gap.from || date > gap.to || (s.startDate && date < s.startDate) || leftAfter(s, date) || sxClosed(studio, date)) return;
      const key = wk + "/" + s.id + "/" + slot, ex = o[key];
      if (ov && ov.skip && !ex) return;   // taken off from a week on (stopped): no lesson here
      // moved: an exact one-week move (she arranged that week: left as it is); key: a skip this band made ("away"), the only kind it takes back
      out.push({ wk, slot, date, moved: !!(ex && !ex.skip), skipped: !!(ex && ex.skip), key: ex && ex.skip && ex.tag === "away" ? key : null });
    });
  }
  return out;
}
// why a lesson is off (the lesson menu's note)
""", "helpers")

# 6. the week's bands: closed ranges as before; a school-holiday week says lessons go ahead and opens "Who is away?"
old_band_head = """// the shown week's bands: a closed range that touches it (with Undo), or "Holidays" when the week is outside every term
function StWeekBands({ studio, dates, lessonDates }) {
  const [busy, setBusy] = useState(null);
  const rs = stRanges(studio).filter(r => dates.some(d => d >= r.from && d <= r.to));
  // the whole week outside every term; or, in a term's first or last week, only the days that have a lesson
  const out0 = dates.filter(d => stOutTerm(studio, d)), out = out0.length === dates.length ? out0 : out0.filter(d => (lessonDates || []).includes(d)), allOut = out.length === dates.length;
"""
new_band_head = """// the shown week's bands: a closed range that touches it (with Undo); in the school holidays (between two terms) a band
// that says the lessons go ahead, with "Who is away?" (Studio M13)
function StWeekBands({ studio, dates, lessonDates, students, overrides, onSave, onDelete }) {
  const [busy, setBusy] = useState(null);
  const rs = stRanges(studio).filter(r => dates.some(d => d >= r.from && d <= r.to));
  const gaps = stGaps(studio).filter(g => dates.some(d => d >= g.from && d <= g.to));
  const out = [];
"""
rep(old_band_head, new_band_head, "bands head")

rep("""  if (!rs.length && !out.length) return null;
  return <div className="no-print" data-testid="week-bands">""",
    """  if (!rs.length && !gaps.length) return null;
  return <div className="no-print" data-testid="week-bands">""", "bands empty")

rep("""    {out.length ? <div style={band} data-testid="hol-band">
      <b style={{color:ST_INK}}>{allOut ? "Holidays" : "Holidays, part of this week"}</b>
      <span>{allOut ? "This week is outside your terms" : out.map(stShort).join(", ") + (out.length === 1 ? " is" : " are") + " outside your terms"}: lessons are off and not on the invoice. Tap a lesson for “Lesson anyway”.</span>
    </div> : null}
  </div>;
}""", """    {gaps.map(g => <StHolidayBand key={g.from} gap={g} studio={studio} students={students || []} overrides={overrides} onSave={onSave} onDelete={onDelete}/>)}
  </div>;
}
// Studio M13: one school-holiday stretch: lessons go ahead; tick who is away (their lessons in it come off, each week a skip)
function StHolidayBand({ gap, studio, students, overrides, onSave, onDelete }) {
  const [open, setOpen] = useState(false), [busy, setBusy] = useState({}), [err, setErr] = useState("");
  // a week moved for one week stays as it is (she arranged it); away = every other lesson in these holidays is off
  const rows = students.filter(s => !s.test).map(s => ({ s, ls: stGapLessons(s, gap, studio, overrides) })).filter(r => r.ls.length)
    .map(r => { const plain = r.ls.filter(l => !l.moved); return { ...r, plain, away: plain.length > 0 && plain.every(l => l.skipped), some: plain.some(l => l.skipped) }; })
    .sort((a, b) => a.s.name.localeCompare(b.s.name));
  const away = rows.filter(r => r.away).length;
  const flip = async (r) => {
    if (!onSave || !onDelete || busy[r.s.id]) return;
    setBusy(b => ({ ...b, [r.s.id]: true })); setErr("");
    try {
      if (r.away) { for (const l of r.plain) if (l.key) { if ((await onDelete(l.key)) === false) throw new Error("not deleted"); } }
      else { for (const l of r.plain) if (!l.skipped) { const res = await onSave({ weekKey: l.wk, studentId: r.s.id, slotIdx: l.slot, skip: true, tag: "away" }); if (res === false) throw new Error("not saved"); } }
    } catch (e) { setErr("Could not save " + firstNameOf(r.s.name) + ". Try again."); }
    setBusy(b => { const n = { ...b }; delete n[r.s.id]; return n; });
  };
  const band = { background: "#f3f4fa", borderLeft: "4px solid #26296b", borderRadius: 10, padding: "8px 12px", marginBottom: 8, fontSize: 13, color: "#5c5e86" };
  const when = (l) => { const d = new Date(l.date + "T12:00:00"); return ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"][d.getDay()] + " " + d.getDate() + " " + ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][d.getMonth()]; };
  return <div style={band} data-testid="hol-band">
    <div style={{display:"flex", flexWrap:"wrap", alignItems:"center", gap:"4px 12px"}}>
      <b style={{color:ST_INK}}>{gap.season} school holidays</b>
      <span>{stShort(gap.from)} to {stShort(gap.to)} · lessons go ahead · <span data-testid="hol-away-n">{away}</span> away</span>
      <button className="pb-act quiet" style={{marginLeft:"auto",fontSize:12}} aria-expanded={open ? "true" : "false"} onClick={() => setOpen(x => !x)} data-testid="hol-who">{open ? "Close" : "Who is away?"}</button>
    </div>
    {open ? <div style={{marginTop:8}} data-testid="hol-list">
      <p style={{fontSize:12, margin:"0 0 6px"}}>Tick a student who is away for these holidays: their lessons in them come off the Week, the invoice and their family's page. Untick to bring them back.</p>
      {rows.length ? rows.map(r => <label key={r.s.id} style={{display:"flex", alignItems:"center", gap:10, padding:"6px 0", borderTop:"1px solid #e4e5ef", cursor:"pointer"}} data-testid="hol-row">
        <input type="checkbox" checked={r.away} ref={el => { if (el) el.indeterminate = !r.away && r.some; }} disabled={!!busy[r.s.id] || !r.plain.length} onChange={() => flip(r)} style={{width:18, height:18}} data-testid="hol-tick"/>
        <span style={{flex:"1 1 auto", minWidth:0}}><b style={{color:ST_INK}}>{r.s.name}</b> <span style={{fontSize:12}}>· {r.ls.length} lesson{r.ls.length === 1 ? "" : "s"}: {r.ls.map(l => when(l) + (l.moved ? " (moved)" : l.skipped && !l.key ? " (off)" : "")).join(", ")}</span></span>
        {busy[r.s.id] ? <span style={{fontSize:12}}>Saving…</span> : r.away ? <span style={{fontSize:12, fontWeight:700, color:"#b8421f"}}>Away</span> : r.some ? <span style={{fontSize:12}}>Some off</span> : null}
      </label>) : <p style={{fontSize:12}}>No lessons in these holidays.</p>}
      {err ? <p style={{fontSize:12, color:"#b8421f", margin:"6px 0 0"}}>{err}</p> : null}
    </div> : null}
  </div>;
}""", "bands body")

# 7. the Schedule passes what the band needs
rep("""<StWeekBands studio={studio} dates={DAYS_ORDER.map(d => ymdLocal(weekDates[d]))} lessonDates={Object.values(byDay).flat().filter(x => x.kind === "regular").map(x => x.date)}/>""",
    """<StWeekBands studio={studio} dates={DAYS_ORDER.map(d => ymdLocal(weekDates[d]))} lessonDates={Object.values(byDay).flat().filter(x => x.kind === "regular").map(x => x.date)}
        students={students} overrides={overrides} onSave={onSaveOverride} onDelete={onDeleteOverride}/>""", "bands call")

# 8. deleteOverride says whether it worked (the band waits for each)
rep("""    if (error) { alert("Could not delete override: " + error.message); return; }
    setOverrides(prev => { const n = {...prev}; delete n[key]; return n; });
  };""", """    if (error) { alert("Could not delete override: " + error.message); return false; }
    setOverrides(prev => { const n = {...prev}; delete n[key]; return n; });
    return true;
  };""", "deleteOverride")

# 9. a skip made by "Who is away?" is marked (time "away") so unticking takes back only those, never a skip made another way
rep("""  const saveOverride = async ({ weekKey, studentId, slotIdx, day, time, skip, fromWeek }) => {
    const dbDay  = skip ? "__skip__" : day;
    const dbTime = skip ? null : time;""", """  const saveOverride = async ({ weekKey, studentId, slotIdx, day, time, skip, fromWeek, tag }) => {
    const dbDay  = skip ? "__skip__" : day;
    const dbTime = skip ? (tag === "away" ? "away" : null) : time;   // Studio M13: "away" marks a skip made by the holidays band""", "saveOverride tag")
rep("""      const localVal = skip ? { skip: true } : { day, time };
      if (existing) {""", """      const localVal = skip ? { skip: true, ...(tag === "away" ? { tag } : {}) } : { day, time };
      if (existing) {""", "saveOverride local tag")
rep("""            if (!(moved && map[key])) map[key] = r.day === "__skip__" ? { skip: true, id: r.id }""",
    """            if (!(moved && map[key])) map[key] = r.day === "__skip__" ? { skip: true, id: r.id, ...(r.time === "away" ? { tag: "away" } : {}) }""", "load tag")

# 10. the month invoice puts a Sunday lesson where the Week and the family page put it: the day before the Monday key
rep("""    const reg = new Date(mon); reg.setDate(mon.getDate() + ((FEE_DAYS.indexOf(day) + 6) % 7));
    const regYmd = ymdLocal(reg);""", """    const reg = new Date(mon); reg.setDate(mon.getDate() - 1 + FEE_DAYS.indexOf(day));   // Studio M13: Sunday = the day before the Monday key (the Week, pb_sessions); was the Sunday after
    const regYmd = ymdLocal(reg);""", "month sunday")
rep("""    if (fort && startMon && Math.round((feeMonday(reg) - startMon) / 6048e5) % 2 !== 0) continue;""",
    """    if (fort && startMon && Math.round((mon - startMon) / 6048e5) % 2 !== 0) continue;   // Studio M13: by the week key""", "month fort")
rep("""    if (ov && ov.day && FEE_DAYS.includes(ov.day)) { const m = new Date(mon); m.setDate(mon.getDate() + ((FEE_DAYS.indexOf(ov.day) + 6) % 7)); at = ymdLocal(m); }""",
    """    if (ov && ov.day && FEE_DAYS.includes(ov.day)) { const m = new Date(mon); m.setDate(mon.getDate() - 1 + FEE_DAYS.indexOf(ov.day)); at = ymdLocal(m); }""", "month moved sunday")
rep("""each student's weekly lessons in this month inside your terms (public holidays out, weeks skipped on the Schedule out)""",
    """each student's weekly lessons in this month, school holidays included (closed days and public holidays out, weeks skipped on the Schedule out)""", "caption")

open(sys.argv[2], "w", encoding="utf-8").write(src)
print("ok")
