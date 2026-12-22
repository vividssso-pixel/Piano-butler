# Studio job 2 (her 22 Dec 23:57): no default grade. Exact-once replacements on teacher-dashboard.html.
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "teacher-dashboard.html"
s = open(P, encoding="utf-8").read()
R = [
 # gradeLabel: nothing when there is no grade (no level, no "General")
 ('const gradeLabel = (s) => s && s.grade ? s.grade + (s.gradeDone ? " · finished" : " · in progress") : (s && s.level) || "General";',
  'const gradeLabel = (s) => s && s.grade ? s.grade + (s.gradeDone ? " · finished" : " · in progress") : "";   // her 22 Dec 23:57: no grade shows nothing\nconst metaJoin = (parts, sep = " · ") => parts.filter(Boolean).join(sep);'),
 # student card
 ('{student.age ? "Age " + student.age + " · " : ""}{gradeLabel(student)} · {student.lessonDuration}m</p>',
  '{metaJoin([student.age ? "Age " + student.age : "", gradeLabel(student), student.lessonDuration + "m"])}</p>'),
 # monthly report header
 ('{student.grade} · {currentMonth} · {student.lessonDuration} min lesson</p>',
  '{metaJoin([student.grade, currentMonth, student.lessonDuration + " min lesson"])}</p>'),
 # printed teacher plan
 ('{gradeLabel(student)} · {student.lessonDuration}min lessons\n',
  '{metaJoin([gradeLabel(student), student.lessonDuration + "min lessons"])}\n'),
 # Today rows: no leading comma when there is no grade
 ('const meta = [gradeLabel(s)];   // Dashboard D1: the plan phase is on the student page',
  'const meta = [gradeLabel(s)].filter(Boolean);   // Dashboard D1: the plan phase is on the student page'),
 ('<span className={examDays <= 14 ? "pb-hot" : ""}>{", exam in " + examDays',
  '<span className={examDays <= 14 ? "pb-hot" : ""}>{(meta.length ? ", " : "") + "exam in " + examDays'),
 ('{status === "absent" && todayLog?.makeupDate ? <span>{", makeup " + fmtDate(todayLog.makeupDate)}</span> : null}',
  '{status === "absent" && todayLog?.makeupDate ? <span>{(meta.length || (examDays !== null && examDays >= 0) ? ", " : "") + "makeup " + fmtDate(todayLog.makeupDate)}</span> : null}'),
 # new-slot form: starts on "Not set"
 ('const [newGrade,   setNewGrade]   = React.useState("Grade 3");',
  'const [newGrade,   setNewGrade]   = React.useState("");'),
 ('              {["Preliminary","Grade 1","Grade 2","Grade 3","Grade 4","Grade 5","Grade 6","Grade 7","Grade 8"].map(g =>\n                <option key={g} value={g}>{g}</option>\n              )}',
  '              <option value="">Grade: not set</option>\n              {["Preliminary","Grade 1","Grade 2","Grade 3","Grade 4","Grade 5","Grade 6","Grade 7","Grade 8"].map(g =>\n                <option key={g} value={g}>{g}</option>\n              )}'),
 ('{s.name} · {s.grade}</option>', '{metaJoin([s.name, s.grade])}</option>'),
 ('      grade: grade || "Grade 3",', '      grade: grade || "",'),
 # list filter and sort
 ('      const matchGrade  = filterGrade === "All" || s.grade === filterGrade;',
  '      const matchGrade  = filterGrade === "All" || (filterGrade === "__none" ? !s.grade : s.grade === filterGrade);'),
 ('      if (sortBy === "grade")      return GRADES.indexOf(a.grade) - GRADES.indexOf(b.grade);',
  '      if (sortBy === "grade")      { const gi = (g) => { const i = GRADES.indexOf(g); return i < 0 ? (g ? GRADES.length : GRADES.length + 1) : i; }; return gi(a.grade) - gi(b.grade); }   // no grade last'),
 ('                  <option value="All">All grades</option>\n                  {GRADES.map(g=><option key={g} value={g}>{g}</option>)}',
  '                  <option value="All">All grades</option>\n                  {GRADES.map(g=><option key={g} value={g}>{g}</option>)}\n                  <option value="__none">No grade</option>'),
 # CSV export: no "General" for a missing grade
 ('        "Grade/Level":      s.grade || s.level || "General",', '        "Grade/Level":      s.grade || "",'),
]
for a, b in R:
    n = s.count(a)
    if n != 1: sys.exit(f"expected once, found {n}: {a[:70]}")
    s = s.replace(a, b)
open(P, "w", encoding="utf-8").write(s); print("ok", len(R))
# (applied after the list above) search with an empty grade: (s.grade || "").toLowerCase()
