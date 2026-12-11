#!/usr/bin/env python3
# Studio F6 (11 Dec 2026): a notice to all families from the Fees tab. Write it once; "Email all" opens her own Mail
# with every parent in Bcc; the text queue opens Messages family by family with the notice filled in.
# No database change. Run from the repo root.
import sys
p = sys.argv[1] if len(sys.argv) > 1 else 'teacher-dashboard.html'
s = open(p, encoding='utf-8').read()

def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        sys.exit('expected 1, found %d: %r' % (n, old[:90]))
    s = s.replace(old, new)

NOTICE = r'''// Studio F6: one notice to every family. Email goes once, to all parents in Bcc (nobody sees another family's address).
// Texts go one family at a time (one group text would show every number and send replies to all).
function NoticeBox({ students, studio }) {
  const KEY = "pb_studio_notice_v1";
  const [subject, setSubject] = useState(() => { try { return JSON.parse(localStorage.getItem(KEY) || "{}").subject || ""; } catch (e) { return ""; } });
  const [body, setBody] = useState(() => { try { return JSON.parse(localStorage.getItem(KEY) || "{}").body || ""; } catch (e) { return ""; } });
  const [sent, setSent] = useState({});
  const [copied, setCopied] = useState("");
  useEffect(() => { try { localStorage.setItem(KEY, JSON.stringify({ subject, body })); } catch (e) {} }, [subject, body]);
  useEffect(() => { setSent({}); }, [body]);
  const fams = students.filter(s => !s.test);
  const emails = Array.from(new Set(fams.map(s => (s.email || "").trim().toLowerCase()).filter(Boolean)));
  const seen = {}, texts = [];
  fams.forEach(s => { const m = String(s.mobile || "").replace(/[^\d+]/g, ""); if (!m) return; if (seen[m]) { seen[m].names.push(firstNameOf(s.name)); return; } seen[m] = { s, mobile: m, names: [firstNameOf(s.name)], noEmail: !(s.email || "").trim() }; texts.push(seen[m]); });
  texts.sort((a, b) => (b.noEmail ? 1 : 0) - (a.noEmail ? 1 : 0));
  const none = fams.filter(s => !(s.email || "").trim() && !String(s.mobile || "").replace(/[^\d+]/g, ""));
  const sign = "\n\n" + studio.business;
  const mailBody = "Dear families,\n\n" + body.trim() + sign;
  const textFor = (t) => "Hi" + (t.s.payer ? " " + firstNameOf(t.s.payer) : "") + ",\n" + body.trim() + sign;
  const mailHref = "mailto:?bcc=" + emails.map(encodeURIComponent).join(",") + "&subject=" + encodeURIComponent(subject.trim() || "A note from " + studio.business) + "&body=" + encodeURIComponent(mailBody);
  const copy = (id, text) => { const done = () => { setCopied(id); setTimeout(() => setCopied(""), 1500); }; try { navigator.clipboard.writeText(text).then(done, () => window.prompt("Copy:", text)); } catch (e) { window.prompt("Copy:", text); } };
  const ready = body.trim().length > 0, lab = "block text-xs font-bold text-slate-500 mb-1 uppercase tracking-wide";
  return (
    <details className="card p-4 mb-5" data-testid="notice">
      <summary className="font-bold cursor-pointer" style={{color:"#26296b"}}>Notice to all families <span className="text-xs font-normal" style={{color:"#6d6f9c"}}>· {emails.length} by email, {texts.length} by text</span></summary>
      <div className="mt-3">
        <label className={lab} htmlFor="notice-subject">Subject (email)</label>
        <input id="notice-subject" className="input w-full" value={subject} onChange={e => setSubject(e.target.value)} placeholder={"A note from " + studio.business} data-testid="notice-subject"/>
        <label className={lab + " mt-3"} htmlFor="notice-body">Notice</label>
        <textarea id="notice-body" className="input w-full" style={{minHeight:130}} value={body} onChange={e => setBody(e.target.value)} placeholder="Write it once. The greeting and your studio name are added for you." data-testid="notice-body"/>
        <p className="text-xs mt-1" style={{color:"#9a9cc0"}}>Email starts “Dear families,”; a text starts “Hi” with the parent’s first name. Both end with {studio.business}. Your draft stays on this device.</p>
        <div className="flex flex-wrap items-center gap-2 mt-3">
          {ready && emails.length ? <a className="pb-act primary" href={mailHref} data-testid="notice-email">Email all {emails.length} (Bcc)</a> : <span className="pb-act" style={{opacity:.5,cursor:"default"}}>Email all {emails.length} (Bcc)</span>}
          <button className="pb-act quiet" disabled={!ready} onClick={() => copy("n", mailBody)} data-testid="notice-copy">{copied === "n" ? "Copied" : "Copy notice"}</button>
          <button className="pb-act quiet" disabled={!emails.length} onClick={() => copy("e", emails.join(", "))} data-testid="notice-copy-emails">{copied === "e" ? "Copied" : "Copy all emails"}</button>
        </div>
        <p className="text-xs mt-1" style={{color:"#9a9cc0"}}>If your mail app opens empty (a very long notice), use the two Copy buttons and paste the emails into Bcc.</p>
        {texts.length ? (
          <div className="mt-4" data-testid="notice-texts">
            <p className={lab}>By text, one family at a time ({Object.keys(sent).length} of {texts.length} opened)</p>
            {texts.map(t => (
              <div key={t.mobile} className="flex flex-wrap items-center gap-2 py-1.5" style={{borderTop:"1px solid #ecebf3"}} data-testid="notice-text-row">
                <span className="text-sm" style={{color:"#26296b",flex:"1 1 150px"}}><b>{t.names.join(" & ")}</b>{t.s.payer ? " · " + t.s.payer : ""}</span>
                {t.noEmail ? <span className="text-xs px-2 rounded-full" style={{background:"#fdece5",color:"#b8421f"}}>no email</span> : null}
                {ready ? <a className={"pb-act" + (sent[t.mobile] ? " quiet" : "")} href={feeSms(t.s, textFor(t))} onClick={() => setSent(x => ({ ...x, [t.mobile]: true }))} data-testid="notice-text">{sent[t.mobile] ? "✓ Opened" : "Text"}</a> : <span className="pb-act" style={{opacity:.5,cursor:"default"}}>Text</span>}
              </div>
            ))}
          </div>
        ) : null}
        {none.length ? <p className="text-xs mt-3" style={{color:"#b8421f"}} data-testid="notice-none">No email or mobile yet: {none.map(s => s.name).join(", ")}. Add them under Contact below.</p> : null}
      </div>
    </details>
  );
}
'''

rep('function FeesView({ students, logs, onPatch }) {', NOTICE + 'function FeesView({ students, logs, onPatch }) {')
rep('      <StudioDetails studio={studio} onSave={saveStudio} saved={saved}/>\n',
    '      <StudioDetails studio={studio} onSave={saveStudio} saved={saved}/>\n      <NoticeBox students={list} studio={studio}/>\n')
rep('["schedule","Schedule"],["fees","Fees"]]', '["schedule","Schedule"],["fees","Fees & notices"]]')

open(p, 'w', encoding='utf-8').write(s)
print('ok')
