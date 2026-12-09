#!/usr/bin/env python3
# Studio F4 (9 Dec 2026): the parents' lesson-change link on the student's Settings > Student link card.
# Replaces the "Lesson changes" link in the drills app: she sends this link herself.
import sys
p = sys.argv[1] if len(sys.argv) > 1 else 'teacher-dashboard.html'
s = open(p, encoding='utf-8').read()

def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        sys.exit('expected 1, found %d: %r' % (n, old[:80]))
    s = s.replace(old, new)

COMP = r'''// Studio F4: the parents' lesson-change page, lesson.html#k=<the same token> (migrations/2026-12-04_phaseF_lesson-requests.sql)
const lessonLinkUrl = (token) => new URL("lesson.html", window.location.href).href.split("#")[0] + "#k=" + token;
const LESSON_LINK_MSG = (url) => "Hi! For lesson changes or cancellations, please use this link instead of texting:\n" + url + "\nIt shows the studio policy (2 days' notice) for each lesson straight away and keeps a record for both of us.";
function LessonLinkBox({ token, active }) {
  const [ready, setReady] = useState(undefined);   // undefined checking, true the page works, false the migration is not run
  const [copied, setCopied] = useState("");
  useEffect(() => {
    let off = false;
    _supabase.rpc("pb_lesson_info", { p_token: token }).then(({ error }) => { if (!off) setReady(!error); }, () => { if (!off) setReady(false); });
    return () => { off = true; };
  }, [token]);
  const url = lessonLinkUrl(token);
  const copy = (what) => {
    const text = what === "msg" ? LESSON_LINK_MSG(url) : url;
    const done = () => { setCopied(what); setTimeout(() => setCopied(""), 1600); };
    try { navigator.clipboard.writeText(text).then(done, () => window.prompt("Copy:", text)); } catch (e) { window.prompt("Copy:", text); }
  };
  return (
    <div className="mt-4 pt-4" style={{borderTop:"1px solid #ecebf3"}} data-testid="lesson-link">
      <p className="text-sm font-bold mb-1" style={{color:"#26296b"}}>Lesson changes (for parents)</p>
      <p className="text-xs text-slate-500 mb-2">Parents send changes and cancellations here instead of texting. It explains the 2-day policy for each lesson and the request lands on your Today tab.</p>
      {ready === false && <p className="text-xs rounded-lg p-2 mb-2" style={{background:"#fdece5",color:"#b8421f"}} data-testid="lesson-link-off">Not switched on yet: run migrations/2026-12-04_phaseF_lesson-requests.sql once in Supabase (SQL Editor). Don't send this link before then.</p>}
      <div className="flex gap-2 items-center flex-wrap">
        <input readOnly className="input" style={{flex:"1 1 280px",fontSize:12,opacity:active && ready ? 1 : 0.55}} value={url} onFocus={e=>e.target.select()} aria-label="Lesson changes link"/>
        <button onClick={() => copy("url")} className="btn-ghost text-xs py-2 px-3" data-testid="lesson-link-copy">{copied === "url" ? "Copied" : "Copy link"}</button>
        <button onClick={() => copy("msg")} className="btn-primary text-xs py-2 px-3" data-testid="lesson-link-msg">{copied === "msg" ? "Copied" : "Copy message"}</button>
      </div>
      {!active && <p className="text-xs mt-2" style={{color:"#9a9cc0"}}>The student link is paused, so this page is paused too.</p>}
    </div>
  );
}

'''

# 1. helper and component next to studentLinkUrl
rep('const studentLinkUrl = (token) => new URL("drills.html", window.location.href).href.split("#")[0] + "#k=" + token;',
    'const studentLinkUrl = (token) => new URL("drills.html", window.location.href).href.split("#")[0] + "#k=" + token;\n' + COMP)

# 2. the box under the link's buttons, before the two info panels
rep('''            <div className="mt-4" style={{display:"grid",gridTemplateColumns:"repeat(auto-fit,minmax(280px,1fr))",gap:12}}>
              <div className="rounded-xl p-3 text-xs leading-relaxed" style={{background:"#faf6ec",border:"1px solid rgba(228,87,46,0.35)",color:"#26296b"}}>
                <p className="font-bold mb-1" style={{color:"#c0431f"}}>Keep it private</p>''',
    '''            <LessonLinkBox token={row.token} active={active}/>
            <div className="mt-4" style={{display:"grid",gridTemplateColumns:"repeat(auto-fit,minmax(280px,1fr))",gap:12}}>
              <div className="rounded-xl p-3 text-xs leading-relaxed" style={{background:"#faf6ec",border:"1px solid rgba(228,87,46,0.35)",color:"#26296b"}}>
                <p className="font-bold mb-1" style={{color:"#c0431f"}}>Keep it private</p>''')

open(p, 'w', encoding='utf-8').write(s)
print('ok')
