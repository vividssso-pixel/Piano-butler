#!/usr/bin/env python3
"""Studio F19 (her 15 Dec 2026 13:56; Director's note 14:00): Fees & notices in three parts (This month / Lessons by
student / Settings); holidays at once (Close days on the Schedule, weeks outside every term shown as Holidays, Add a term).

A patch on F18's tested teacher-dashboard.html (md5 86e54476...). Exact-once replacements; stops if any is missing.
No database change: closed ranges live in the teacher's account metadata `studio.closed` (beside terms and holidays).
The main text/babel block is at Babel's 500 KB edge, so the Fees view, By month, Studio details and useStudioSettings
move (changed only as listed) into F19's own block before it, with the new code from part_f19.js.

usage: python3 patch_f19.py <in.html> <out.html>
"""
import os, sys

src = open(sys.argv[1], encoding="utf-8").read()
part = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "part_f19.js"), encoding="utf-8").read()


def once(s, old, new, what):
    n = s.count(old)
    if n != 1:
        sys.exit("patch_f19: %s: found %d times (want 1)" % (what, n))
    return s.replace(old, new)


def cut(s, start, end, what):
    """take out the text from `start` (included) up to `end` (not included); both exactly once"""
    if s.count(start) != 1 or s.count(end) != 1:
        sys.exit("patch_f19: cut %s: markers not found once" % what)
    i = s.index(start); j = s.index(end)
    if j <= i:
        sys.exit("patch_f19: cut %s: markers out of order" % what)
    return s[:i] + s[j:], s[i:j]


# ---- 1. move four functions out of the main block -------------------------------------------------------------------
src, uss = cut(src, "// the studio settings (terms, closed days) for views that do not load them themselves\nfunction useStudioSettings() {", "const SxTag = ", "useStudioSettings")
src, fbm = cut(src, "function FeesByMonth({ students, studio, overrides, ym, setYm }) {", "function feeCalc(s, key, studio, logs) {", "FeesByMonth")
src, sdt = cut(src, "function StudioDetails({ studio, onSave, saved }) {", "// Studio F6: one notice to every family.", "StudioDetails")
src, fv = cut(src, "function FeesView({ students, logs, onPatch, overrides }) {", "// Studio F7: what the office needs today", "FeesView")
# useStudioSettings is replaced by part_f19.js's own (the same, plus it hears "pb-studio")

# By month: its month buttons are FeeMonthPick's (the same markup)
fbm = once(fbm, """  const t1 = (Object.values(studio.terms || {}).map(t => t.start).sort()[0] || todayStr()).slice(0, 7);
  const next = (m) => { const d = new Date(m + "-01T12:00:00"); d.setMonth(d.getMonth() + 1); return ymdLocal(d).slice(0, 7); };
  const quick = [t1, next(t1)];
""", "", "FeesByMonth quick")
i = fbm.index('      <div className="flex flex-wrap items-center gap-2 mb-3">\n        <b style={{color:"#26296b",marginRight:6}}>By month</b>')
j = fbm.index("      </div>\n", i) + len("      </div>\n")
fbm = fbm[:i] + '      <FeeMonthPick studio={studio} ym={ym} setYm={setYm} label="By month"/>\n' + fbm[j:]

# Studio details: shown open in Settings; not reset when only the closed ranges change; Add a term; remove an added term
sdt = once(sdt, "  useEffect(() => { setD(studio); }, [studio]);",
           "  const sig = JSON.stringify({ ...studio, closed: 0 });   // Studio F19: a closed range undone below keeps what she is typing\n  useEffect(() => { setD(studio); }, [sig]);", "sd effect")
sdt = once(sdt, '<details className="card p-4 mb-5" data-testid="studio-details" open={!(studio.bsb && studio.account)}>',
           '<details className="card p-4 mb-5" data-testid="studio-details" open>', "sd open")
sdt = once(sdt, """            <input type="date" className="input" style={{padding:"5px 8px",fontSize:12,width:150,flex:"none"}} value={d.terms[k].end} onChange={e=>setTerm(k, "end", e.target.value)} aria-label={feeTermLabel(k) + " last day"}/>
          </div>
        ))}
      </div>""", """            <input type="date" className="input" style={{padding:"5px 8px",fontSize:12,width:150,flex:"none"}} value={d.terms[k].end} onChange={e=>setTerm(k, "end", e.target.value)} aria-label={feeTermLabel(k) + " last day"}/>
            {!STUDIO_DEFAULT.terms[k] ? <button type="button" className="text-xs underline" style={{color:"#9a9cc0"}} onClick={() => setD(x => { const t = { ...x.terms }; delete t[k]; return { ...x, terms: t }; })} data-testid="term-remove">Remove</button> : null}
          </div>
        ))}
        <StAddTerm terms={d.terms} onAdd={(k, t) => setD(x => ({ ...x, terms: { ...x.terms, [k]: t } }))}/>
        <p className="text-xs" style={{color:"#9a9cc0"}}>A lesson outside every term is a holiday on the Schedule and not on the invoice. Save studio details after adding a term.</p>
      </div>""", "sd terms")

# Fees view: three parts; studio details keep the newest closed ranges; hear "pb-studio"
fv = once(fv, "  const pickView = (v) => { setTView(v); setTOpen(null); try { localStorage.setItem(FT_VIEW_KEY, v); } catch (e) {} };",
          """  const pickView = (v) => { setTView(v); setTOpen(null); try { localStorage.setItem(FT_VIEW_KEY, v); } catch (e) {} };
  // Studio F19: one part at a time; the last one opened is kept on this device
  const [fTab, setFTab] = useState(() => { try { const v = localStorage.getItem(FEES_TAB_KEY); return v === "lessons" || v === "settings" ? v : "month"; } catch (e) { return "month"; } });
  const pickTab = (v) => { setFTab(v); try { localStorage.setItem(FEES_TAB_KEY, v); } catch (e) {} };
  useEffect(() => { const f = (e) => setStudio(x => x ? { ...x, closed: (e.detail || {}).closed } : x); window.addEventListener("pb-studio", f); return () => window.removeEventListener("pb-studio", f); }, []);""", "fv state")
fv = once(fv, "  const saveStudio = async (next) => {\n    setStudio(next);",
          "  const saveStudio = async (next0) => {\n    const next = { ...next0, closed: studio.closed };   // Studio F19: the closed ranges are saved where they are made\n    setStudio(next);", "fv save")
fv = once(fv, """    setSaved(error ? "Could not save: " + error.message : "Saved"); setTimeout(() => setSaved(""), 2500);""",
          """    setSaved(error ? "Could not save: " + error.message : "Saved"); setTimeout(() => setSaved(""), 2500);
    if (!error) { try { window.dispatchEvent(new CustomEvent("pb-studio", { detail: next })); } catch (e) {} }""", "fv save event")
fv = once(fv, "Add your bank details in Studio details before sending.", "Add your bank details in Settings (Studio details) before sending.", "fv bank line")
# the return: mode on top, the three buttons, one part
fv = once(fv, """    <div data-testid="fees">
      <FeesByMonth students={students} studio={studio} overrides={overrides} ym={curYm} setYm={setYm}/>
      <div className="flex flex-wrap items-center gap-3 mb-3">""", """    <div data-testid="fees">
      <div className="flex flex-wrap items-center gap-3 mb-3">""", "fv top")
fv = once(fv, """      </div>
      {byMonth ? (
      <div className="flex flex-wrap items-center justify-between gap-3 mb-4" data-testid="fees-month-head">
        <span className="text-sm" style={{color:"#26296b"}}><b>{feeTermLabel(cur)}</b> <span className="text-xs" style={{color:"#6d6f9c"}}>· the month chosen in By month above</span></span>
      </div>
      ) : (""", """      </div>
      <FeesTabs tab={fTab} setTab={pickTab} byMonth={byMonth}/>
      {fTab === "lessons" ? <FeesByMonth students={students} studio={studio} overrides={overrides} ym={curYm} setYm={setYm}/> : null}
      {fTab === "settings" ? <>
      <StudioDetails studio={studio} onSave={saveStudio} saved={saved}/>
      <div className="card p-4 mb-5" data-testid="closed-card"><b style={{color:"#26296b"}}>Closed days</b> <span className="text-xs" style={{color:"#6d6f9c"}}>· made with Close days on the Schedule; every lesson in them is off and not on any invoice</span><StClosedRanges studio={studio}/></div>
      <NoticeBox students={list} studio={studio}/>
      </> : null}
      {fTab === "month" ? <>
      {byMonth ? (
      <div className="mb-1" data-testid="fees-month-head">
        <FeeMonthPick studio={studio} ym={curYm} setYm={setYm} label="Month"/>
      </div>
      ) : (""", "fv head")
fv = once(fv, """      <StudioDetails studio={studio} onSave={saveStudio} saved={saved}/>
      <NoticeBox students={list} studio={studio}/>
      {rows.length === 0 && <p className="text-sm text-slate-400">No students yet.</p>}""",
          """      {rows.length === 0 && <p className="text-sm text-slate-400">No students yet.</p>}""", "fv middle")
fv = once(fv, """ Change a count by hand when it should differ.</p>
    </div>""", """ Change a count by hand when it should differ.</p>
      </> : null}
    </div>""", "fv foot")

# ---- 2. small changes inside the main block ---------------------------------------------------------------------------
src = once(src, "const sxClosed = (studio, ymd) => !!(studio && ymd && (studio.holidays || []).includes(ymd));",
           "const sxClosed = (studio, ymd) => !!(studio && ymd && stClosedDays(studio).includes(ymd));   // Studio F19: closed ranges too", "sxClosed")
src = once(src, "      const date = dateOf(day), w = sxW(s, weekKey, slot), closed = sxClosed(studio, date);",
           "      const date = dateOf(day), w = sxW(s, weekKey, slot), closed = sxClosed(studio, date) || stOutTerm(studio, date);   // Studio F19: outside every term", "week closed")
src = once(src, "        st, notConf: !!s.notConfirmed, durSet: !!(w && +w.dur), wk: weekKey,",
           "        st, why: closed ? stOffWhy(studio, date) : \"\", notConf: !!s.notConfirmed, durSet: !!(w && +w.dur), wk: weekKey,", "week why")
src = once(src, "  const terms = Object.values(studio.terms || {}), hol = studio.holidays || [];",
           "  const terms = Object.values(studio.terms || {}), hol = stClosedDays(studio);   // Studio F19: closed ranges too", "month hol")
src = once(src, "    if (!inTerm(regYmd)) continue;\n",
           "    if (!inTerm(regYmd) && !(stOutTerm(studio, regYmd) && (sxW(s, wk, slot) || {}).st === \"anyway\")) continue;   // Studio F19: outside the terms, unless \"Lesson anyway\"\n", "month term")
src = once(src, "  const dates = feeLessonDates(s, term, studio.holidays);", "  const dates = feeLessonDates(s, term, stClosedDays(studio));", "term dates")
src = once(src, "  const chT = chgTermLines(s, term, studio.holidays);   // Studio F18", "  const chT = chgTermLines(s, term, stClosedDays(studio));   // Studio F18", "term charges")
src = once(src, "    const [d1, d2] = feeSlotDates(s, term, studio.holidays);", "    const [d1, d2] = feeSlotDates(s, term, stClosedDays(studio));", "term slots")
src = once(src, """  const note = item.st === "holiday" ? "A closed day (Studio details): not on the invoice." :""",
           """  const note = item.st === "holiday" ? (item.why || "A closed day") + ": not on the invoice." :""", "menu note")
src = once(src, """item.st === "anyway" ? "A closed day, taught anyway: on the invoice." : "";""",
           """item.st === "anyway" ? (item.why || "A closed day") + ", taught anyway: on the invoice." : "";""", "menu note 2")
# the Schedule: Close days beside Fitting times; the week's bands above the grid
src = once(src, "  const studio = useStudioSettings();   // Studio F11: closed days\n  const [menu, setMenu] = React.useState(null);",
           "  const studio = useStudioSettings();   // Studio F11: closed days\n  const [closeOn, setCloseOn] = React.useState(false);   // Studio F19\n  const [menu, setMenu] = React.useState(null);", "sched state")
src = once(src, """      <div style={{display:"flex", justifyContent:"flex-end", marginBottom:10}} className="no-print">
        <button className="pb-act" data-testid="fit-toggle\"""", """      <div style={{display:"flex", justifyContent:"flex-end", flexWrap:"wrap", gap:8, marginBottom:10}} className="no-print">
        <button className="pb-act" data-testid="cd-toggle" aria-pressed={closeOn ? "true" : "false"} style={closeOn ? {background:"#26296b", color:"#fff", borderColor:"#26296b"} : null} onClick={() => setCloseOn(x => !x)}>Close days</button>
        <button className="pb-act" data-testid="fit-toggle\"""", "sched button")
src = once(src, """      {fitOn ? <FitPanel students={students} ids={fitIds} setIds={setFitIds} onEdit={setAvailFor}/> : null}
""", """      {fitOn ? <FitPanel students={students} ids={fitIds} setIds={setFitIds} onEdit={setAvailFor}/> : null}
      {closeOn ? <StClosePanel studio={studio} onClose={() => setCloseOn(false)}/> : null}
      <StWeekBands studio={studio} dates={DAYS_ORDER.map(d => ymdLocal(weekDates[d]))} lessonDates={Object.values(byDay).flat().filter(x => x.kind === "regular").map(x => x.date)}/>
""", "sched bands")

# ---- 3. F19's own block, after F18's ----------------------------------------------------------------------------------
block = part + "\n" + fbm + sdt + fv
src = once(src, "</script>\n<script type=\"text/babel\">\nconst { useState, useEffect, useMemo, useCallback } = React;",
           "</script>\n<script type=\"text/babel\">\n" + block + "</script>\n<script type=\"text/babel\">\nconst { useState, useEffect, useMemo, useCallback } = React;", "block")

open(sys.argv[2], "w", encoding="utf-8").write(src)
print("patch_f19: ok")
