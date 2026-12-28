# Studio K4 (her 28 Dec 20:50): with "Practice and drills" off, the student page still has the family's link: make it, copy it,
# and two ready messages (lesson changes with the policy; times that suit you). Fixes 5ff47f2 hiding it.
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
# 1 a times message beside the lesson-change message
rep('function LessonLinkBox({ token, active, noTime }) {',
    'const TIMES_LINK_MSG = (url) => "Hi! To plan next term\'s lessons, please tap every time your child could come each week, mark your best times if you have them, and press Save:\\n" + url + "&times\\nIt does not change your lesson time now. I will confirm a time with you.";   // Studio K4\nfunction LessonLinkBox({ token, active, noTime }) {')
rep('    const text = what === "msg" ? LESSON_LINK_MSG(url) : url;',
    '    const text = what === "msg" ? LESSON_LINK_MSG(url) : what === "times" ? TIMES_LINK_MSG(url) : url;')
rep('''        <button onClick={() => copy("msg")} className="btn-primary text-xs py-2 px-3" data-testid="lesson-link-msg">{copied === "msg" ? "Copied" : "Copy message"}</button>''',
    '''        <button onClick={() => copy("msg")} className="btn-primary text-xs py-2 px-3" data-testid="lesson-link-msg">{copied === "msg" ? "Copied" : "Copy message"}</button>
        <button onClick={() => copy("times")} className="btn-ghost text-xs py-2 px-3" data-testid="lesson-link-times">{copied === "times" ? "Copied" : "Copy times message"}</button>''')
# 2 StudentLinkPanel: parentsOnly shows only what the family's link needs
rep('function StudentLinkPanel({ student, logs, onRow }) {', 'function StudentLinkPanel({ student, logs, onRow, parentsOnly }) {   // Studio K4: parentsOnly = drills off')
rep('''      <SecHead title="Student link" right=''', '''      <SecHead title={parentsOnly ? "Link for parents" : "Student link"} right=''')
i = s.index('<p className="text-sm text-slate-600 mb-4">A private link that opens the drills as')
j = s.index('</p>', i) + 4
s = s[:i] + '{parentsOnly ? <p className="text-sm text-slate-600 mb-4" data-testid="parents-link-intro">One private link for this family: lesson changes and cancellations (the page explains the studio policy every time) and the times that suit them.</p> : ' + s[i:j] + '}' + s[j:]
rep('''            <button onClick={create} disabled={busy} className="btn-primary text-xs py-2 px-4">{busy ? "Creating…" : "Create student link"}</button>''',
    '''            <button onClick={create} disabled={busy} className="btn-primary text-xs py-2 px-4" data-testid="link-create">{busy ? "Creating…" : parentsOnly ? "Make the link" : "Create student link"}</button>''')
rep('''            <div className="flex gap-2 items-center flex-wrap mb-3">
              <input id="student-link-url" readOnly''', '''            {!parentsOnly && <div className="flex gap-2 items-center flex-wrap mb-3">
              <input id="student-link-url" readOnly''')
rep('''              <button onClick={copy} className="btn-primary text-xs py-2 px-4">{copied ? "Copied" : "Copy link"}</button>
            </div>''', '''              <button onClick={copy} className="btn-primary text-xs py-2 px-4">{copied ? "Copied" : "Copy link"}</button>
            </div>}''')
rep('''            <LessonLinkBox token={row.token} active={active} noTime={!student.lessonDay}/>
            <div className="mt-4" style={{display:"grid",gridTemplateColumns:"repeat(auto-fit,minmax(280px,1fr))",gap:12}}>''',
    '''            <LessonLinkBox token={row.token} active={active} noTime={!student.lessonDay}/>
            {!parentsOnly && <div className="mt-4" style={{display:"grid",gridTemplateColumns:"repeat(auto-fit,minmax(280px,1fr))",gap:12}}>''')
# close the tips grid wrapper: the grid div ends just before "</>" of the row block
k = s.index('<p className="font-bold mb-1">Trying it yourself</p>')
end = s.index('</div>\n            </div>\n          </>', k)
s = s[:end] + '</div>\n            </div>}\n          </>' + s[end + len('</div>\n            </div>\n          </>'):]
# 3 the student page: the parents' link stays when drills are off
rep('''      {(() => { const last = lastAttended(studentLogs); return (
        <div className="card p-4 mb-3" data-testid="last-lesson">''',
    '''      {!drillsOn && <StudentLinkPanel student={student} logs={studentLogs} onRow={setLinkRow} parentsOnly/>}
      {(() => { const last = lastAttended(studentLogs); return (
        <div className="card p-4 mb-3" data-testid="last-lesson">''')
open(dst, 'w', encoding='utf-8').write(s); print('ok')
