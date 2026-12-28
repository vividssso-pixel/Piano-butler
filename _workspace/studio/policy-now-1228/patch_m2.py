# Studio M2 (her 28 Dec 23:56): a Families tab, everything that goes to parents in one place:
# each family's link (make, copy, the lesson-change message, the times message), all links at once, and the notice
# (moved here from Fees › Settings; Settings keeps a line pointing here). Layout only; links are made as before.
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:80]); s = s.replace(a, b)
COMP = r'''
/* ═══ Studio M2: Families ═══ */
function FamiliesView({ students }) {
  const studio = useStudioSettings();
  const [links, setLinks] = React.useState(null);   // student_id -> row
  const [busy, setBusy] = React.useState(""), [copied, setCopied] = React.useState(""), [msg, setMsg] = React.useState("");
  const load = React.useCallback(() => {
    _supabase.from("student_links").select("*").then(({ data, error }) => {
      if (error) { setLinks({}); setMsg("Could not load the links: " + error.message); return; }
      const m = {}; (data || []).forEach(r => { m[String(r.student_id)] = r; }); setLinks(m);
    }, () => setLinks({}));
  }, []);
  React.useEffect(() => { load(); }, []);
  const people = students.filter(s => !s.paused).slice().sort((a, b) => (a.test ? 1 : 0) - (b.test ? 1 : 0) || a.name.localeCompare(b.name));
  const copy = (id, text) => { const done = () => { setCopied(id); setTimeout(() => setCopied(""), 1500); }; try { navigator.clipboard.writeText(text).then(done, () => window.prompt("Copy:", text)); } catch (e) { window.prompt("Copy:", text); } };
  const make = async (list) => {
    setBusy("make"); setMsg("");
    const rows = list.map(s => ({ student_id: s.id, display_name: firstNameOf(s.name).slice(0, 40), token: makeToken() }));
    const { error } = await _supabase.from("student_links").insert(rows);
    setBusy("");
    if (error) { setMsg("Could not make the links: " + error.message); return; }
    load();
  };
  if (links === null) return <div className="card p-5"><p className="text-sm" style={{color:"#6d6f9c"}}>Loading…</p></div>;
  const withTime = people.filter(s => s.lessonDay), noLink = withTime.filter(s => !links[String(s.id)]);
  const activeRows = withTime.filter(s => links[String(s.id)] && links[String(s.id)].active !== false);
  const allText = activeRows.map(s => s.name + ": " + lessonLinkUrl(links[String(s.id)].token)).join("\n");
  const fam = people.filter(s => !s.test);
  return (
    <div data-testid="families">
      <div className="card p-5 mb-5">
        <h2 className="font-bold" style={{fontSize:17, color:"#26296b"}}>Links for parents</h2>
        <p className="text-sm mt-1" style={{color:"#4a4d86"}}>One private link per family. On it they ask for lesson changes and cancellations (the page explains the studio policy each time) and mark the times that suit them. What they send comes to Schedule › Requests and Schedule › New times.</p>
        <div className="flex flex-wrap gap-2 mt-3">
          {noLink.length ? <button className="pb-act primary" disabled={busy === "make"} onClick={() => make(noLink)} data-testid="fam-make-all">{busy === "make" ? "Making…" : "Make links for " + noLink.length + " without one"}</button> : null}
          <button className="pb-act" disabled={!activeRows.length} onClick={() => copy("all", allText)} data-testid="fam-copy-all">{copied === "all" ? "Copied" : (activeRows.length === 1 ? "Copy the 1 link" : "Copy all " + activeRows.length + " links")}</button>
        </div>
        {msg ? <p className="text-sm mt-2" style={{color:"#b8421f"}}>{msg}</p> : null}
        <div className="mt-4">
          {people.map(s => { const r = links[String(s.id)], url = r ? lessonLinkUrl(r.token) : ""; return (
            <div key={s.id} className="flex flex-wrap items-center gap-2 py-2" style={{borderTop:"1px solid #ecebf3"}} data-testid="fam-row" data-student={s.id}>
              <span className="text-sm" style={{flex:"1 1 180px", minWidth:0, color:"#26296b"}}><b>{s.name}</b>
                <span style={{color:"#6d6f9c"}}> · {s.lessonDay ? s.lessonDay.slice(0, 3) + " " + fmtTime(s.lessonTime) : "no lesson time yet"}{s.notConfirmed ? " · not confirmed" : ""}</span></span>
              {!s.lessonDay ? <span className="text-xs" style={{color:"#9a9cc0"}} data-testid="fam-notime">Give a lesson time in Edit first</span>
                : !r ? <button className="pb-act" disabled={busy === "make"} onClick={() => make([s])} data-testid="fam-make">Make the link</button>
                  : r.active === false ? <span className="text-xs" style={{color:"#b8421f"}}>Link paused</span> : <>
                  <button className="pb-act quiet" onClick={() => copy("m" + s.id, LESSON_LINK_MSG(url))} data-testid="fam-copy-msg">{copied === "m" + s.id ? "Copied" : "Copy message"}</button>
                  <button className="pb-act quiet" onClick={() => copy("t" + s.id, TIMES_LINK_MSG(url))} data-testid="fam-copy-times">{copied === "t" + s.id ? "Copied" : "Copy times message"}</button>
                  <button className="pb-act quiet" onClick={() => copy("l" + s.id, url)} data-testid="fam-copy-link">{copied === "l" + s.id ? "Copied" : "Copy link"}</button>
                </>}
            </div>); })}
        </div>
      </div>
      <NoticeBox students={fam} studio={studio} open/>
    </div>
  );
}
</script>
<script type="text/babel">
'''
i = s.index('</script>\n<script type="text/babel">', s.index('<script type="text/babel">'))
s = s[:i] + COMP.lstrip('\n')[:-len('</script>\n<script type="text/babel">\n')] + s[i:]
rep('''{[["today","Today"],["students","Students"],["schedule","Schedule"],["fees","Fees & notices"]].map(''',
    '''{[["today","Today"],["students","Students"],["schedule","Schedule"],["families","Families"],["fees","Fees"]].map(''')
rep('''        {/* Fees tab (Studio F5) */}''', '''        {/* Families tab (Studio M2) */}
        {tab==="families" && <FamiliesView students={students}/>}

        {/* Fees tab (Studio F5) */}''')
rep('''      <NoticeBox students={list} studio={studio}/>
      </> : null}''', '''      <p className="text-sm mb-5" style={{color:"#6d6f9c"}} data-testid="notice-moved">Notice to all families and the parents' links are in the <b style={{color:"#26296b"}}>Families</b> tab.</p>
      </> : null}''')
rep('''function NoticeBox({ students, studio }) {''', '''function NoticeBox({ students, studio, open }) {''')
rep('''    <details className="card p-4 mb-5" data-testid="notice">''', '''    <details className="card p-4 mb-5" data-testid="notice" open={!!open}>''')
open(dst, 'w', encoding='utf-8').write(s); print('ok')
s = open(dst, encoding='utf-8').read()
s = s.replace('data-testid="office-open">Open Fees & notices</button>', 'data-testid="office-open">Open Fees</button>')
open(dst, 'w', encoding='utf-8').write(s); print('ok2')
