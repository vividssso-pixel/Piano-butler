# Studio job 3 (her 22 Dec 23:58, 23 Dec 00:03, 00:19 "ok"): age and NSW school year, kept in students.extra.
# Exact-once replacements on teacher-dashboard.html (after patch_j2.py).
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "teacher-dashboard.html"
s = open(P, encoding="utf-8").read()
HELPERS = r'''
// Studio job 3 (her 22 Dec 23:58, 23 Dec 00:03): age from the birth month and year (no day), and the NSW school year.
// NSW rule (education.nsw.gov.au, Primary school enrolment, read 23 Dec 2026): a child can start Kindergarten at the
// beginning of the school year if they turn 5 on or before 31 July that year. So the SUGGESTED Kindergarten year is
// birth year + 5 (born January to July) or + 6 (August to December); she can correct it. A corrected year is kept with
// the calendar year it means (schoolYear, schoolYearFor) and moves up each 1 January. 0 = Kindergarten.
// Nothing here reaches a student's or parent's link: the pb_* functions never return students.extra (only its 'avail').
const SY_MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
const syYear = (d) => (d || new Date()).getFullYear();
const syBirth = (s) => { const m = +(s && s.birthMonth), y = +(s && s.birthYear); return m >= 1 && m <= 12 && y > 1900 ? { m, y } : null; };
// In the birth month the birthday counts as passed (no day is kept).
const ageOf = (s, d) => { const b = syBirth(s); if (!b) return null; d = d || new Date(); return d.getFullYear() - b.y - ((d.getMonth() + 1) < b.m ? 1 : 0); };
const nswKinderYear = (b) => b.y + (b.m <= 7 ? 5 : 6);
const schoolYearSuggested = (s, d) => { const b = syBirth(s); return b ? syYear(d) - nswKinderYear(b) : null; };
const schoolYearSet = (s) => s && s.schoolYear !== "" && s.schoolYear != null && !isNaN(+s.schoolYear) && +s.schoolYearFor > 1900;
const schoolYearOf = (s, d) => schoolYearSet(s) ? +s.schoolYear + (syYear(d) - +s.schoolYearFor) : schoolYearSuggested(s, d);
// Before Kindergarten: no school year (the age alone shows); after Year 12: "Adult" (ageSchoolLabel)
const schoolYearName = (n) => n == null || n < 0 || n > 12 ? "" : n === 0 ? "Kindergarten" : "Year " + n;
const ageSchoolLabel = (s, d) => {
  if (!s) return "";
  if (s.adult) return "Adult";
  const a = ageOf(s, d), sy = schoolYearOf(s, d);
  if (sy != null && sy > 12) return "Adult";   // her 23 Dec 01:00: after Year 12 shows Adult
  const age = a != null ? String(a) : (s.age ? String(s.age) : "");   // the old fixed age only without a birth month and year
  return metaJoin([age, schoolYearName(sy)]);
};
'''
R = [
 ('const metaJoin = (parts, sep = " · ") => parts.filter(Boolean).join(sep);\n',
  'const metaJoin = (parts, sep = " · ") => parts.filter(Boolean).join(sep);\n' + HELPERS),
 # card, Today, student page
 ('{metaJoin([student.age ? "Age " + student.age : "", gradeLabel(student), student.lessonDuration + "m"])}</p>',
  '{metaJoin([ageSchoolLabel(student), gradeLabel(student), student.lessonDuration + "m"])}</p>'),
 ('const meta = [gradeLabel(s)].filter(Boolean);   // Dashboard D1: the plan phase is on the student page',
  'const meta = [ageSchoolLabel(s), gradeLabel(s)].filter(Boolean);   // Dashboard D1: the plan phase is on the student page; job 3: age and school year'),
 ('<p className="text-sm text-slate-400">{[gradeLabel(student), isExamStudent(student)',
  '<p className="text-sm text-slate-400" data-testid="detail-meta">{[ageSchoolLabel(student), gradeLabel(student), isExamStudent(student)'),
 # form state
 ('    name:"", age:"", grade:"", level:"",\n',
  '    name:"", age:"", grade:"", level:"",\n    birthMonth:"", birthYear:"", adult:false, schoolYear:"", schoolYearFor:"",\n'),
 ('    if (!initial) return blank;\n    return { ...blank, ...initial };\n  });',
  '    if (!initial) return blank;\n    const g = { ...blank, ...initial };\n    // job 3: a corrected school year is shown (and saved again) as this calendar year\'s\n    if (schoolYearSet(g)) { g.schoolYear = schoolYearOf(g); g.schoolYearFor = syYear(); } else { g.schoolYear = ""; g.schoolYearFor = ""; }\n    return g;\n  });'),
 # the Age field becomes Age and school year
 ('''          {/* Age */}
          <div>
            <label className="field-label text-slate-500">Age <span className="font-normal text-slate-400 normal-case">(optional)</span></label>
            <input type="number" min="1" max="99" inputMode="numeric" className="input" style={{maxWidth:"110px"}} value={f.age ?? ""}
              onChange={e=>{ const v = e.target.value; set("age", v === "" ? "" : Math.max(1, Math.min(99, parseInt(v) || 1))); }} placeholder="e.g. 9"/>
          </div>''',
  '''          {/* Studio job 3: age and school year (her 22 Dec 23:58, 23 Dec 00:03): birth month and year, or Adult; all optional */}
          <AgeSchoolFields f={f} set={set} setF={setF}/>'''),
]
for a, b in R:
    n = s.count(a)
    if n != 1: sys.exit(f"expected once, found {n}: {a[:80]}")
    s = s.replace(a, b)
# the fields component, placed before StudentModal's function
COMP = r'''// Studio job 3: the Age and school year fields of Edit student
function AgeSchoolFields({ f, set, setF }) {
  const now = new Date(), thisY = now.getFullYear();
  const b = syBirth(f), age = ageOf(f), sug = schoolYearSuggested(f);
  const cur = f.schoolYear === "" || f.schoolYear == null ? "" : String(f.schoolYear);
  const shown = cur !== "" ? +cur : sug;
  const nextName = shown != null ? schoolYearName(shown + 1) : "";
  const years = []; for (let y = thisY; y >= thisY - 90; y--) years.push(y);
  const pickYear = (v) => setF(p => v === "" ? { ...p, schoolYear: "", schoolYearFor: "" } : { ...p, schoolYear: +v, schoolYearFor: thisY });
  return (
    <div data-testid="age-school">
      <label className="field-label text-slate-500">Age and school year <span className="font-normal text-slate-400 normal-case">(optional)</span></label>
      <label className="flex items-center gap-2 text-sm text-slate-600" style={{margin:"2px 0 8px"}}>
        <input type="checkbox" checked={!!f.adult} onChange={e=>set("adult", e.target.checked)} data-testid="adult"/> Adult
      </label>
      {!f.adult && <>
        <div className="flex gap-2 items-center flex-wrap">
          <select className="input" style={{width:"auto"}} value={f.birthMonth || ""} onChange={e=>set("birthMonth", e.target.value === "" ? "" : +e.target.value)} aria-label="Birth month" data-testid="birth-month">
            <option value="">Birth month</option>
            {SY_MONTHS.map((m, i) => <option key={m} value={i + 1}>{m}</option>)}
          </select>
          <select className="input" style={{width:"auto"}} value={f.birthYear || ""} onChange={e=>set("birthYear", e.target.value === "" ? "" : +e.target.value)} aria-label="Birth year" data-testid="birth-year">
            <option value="">Birth year</option>
            {years.map(y => <option key={y} value={y}>{y}</option>)}
          </select>
          {age != null && <span className="text-sm text-slate-600" data-testid="age-now">Age {age}</span>}
        </div>
        <div className="flex gap-2 items-center flex-wrap" style={{marginTop:8}}>
          <select className="input" style={{width:"auto", maxWidth:"100%"}} value={cur} onChange={e=>pickYear(e.target.value)} aria-label={"School year in " + thisY} data-testid="school-year">
            <option value="">{sug != null && schoolYearName(sug) ? schoolYearName(sug) + " in " + thisY + " (suggested)" : "School year: not set"}</option>
            {Array.from({ length: 13 }, (_, n) => <option key={n} value={n}>{schoolYearName(n) + " in " + thisY}</option>)}
          </select>
        </div>
        <p className="text-xs text-slate-400" style={{marginTop:6}} data-testid="age-school-note">
          {shown != null && schoolYearName(shown) ? schoolYearName(shown) + " in " + thisY + (nextName ? ", " + nextName + " from 1 January " + (thisY + 1) : ", finished school after " + thisY) + "." : ""}
          {b ? " Suggested from the NSW rule: Kindergarten the year a child turns 5 by 31 July. Change it if the school year is different." : ""}
          {!b && f.age ? " Age " + f.age + " was typed before; it shows until a birth month and year are set." : ""}
        </p>
      </>}
    </div>
  );
}
'''
anchor = "function StudentModal("
if s.count(anchor) != 1: sys.exit("StudentModal anchor: " + str(s.count(anchor)))
s = s.replace(anchor, COMP + anchor)
open(P, "w", encoding="utf-8").write(s); print("ok", len(R) + 1)
