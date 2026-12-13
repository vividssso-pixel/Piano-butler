#!/usr/bin/env python3
"""Studio F13: fitting times, part B, the dashboard side. Exact-once replacements on teacher-dashboard.html as committed in
73005e3 (F12 applied; md5 64fc80e5...). The families' own times (table student_avail, migrations/2026-12-13_phaseH_family-times.sql)
are read after the students load; where a family's save is newer than her own marking, it is the student's avail (so the
student page, Fitting times and "Who could take this time" use it), marked "from the family's page". Before the migration
the read fails quietly and nothing changes. Her own marking now keeps the time of day (ISO), so a later edit of hers wins.
Usage: python3 patch_f13_dash.py <in.html> <out.html>"""
import sys
src = open(sys.argv[1], encoding='utf-8').read()
R = []
def rep(old, new, tag): R.append((old, new, tag))
rep("""  const save = () => onSave({ cells: [...cells].sort(), pref: pref.filter(p => p.day && p.time), note: note.trim(), at: todayStr() });""",
    """  const save = () => onSave({ cells: [...cells].sort(), pref: pref.filter(p => p.day && p.time), note: note.trim(), at: new Date().toISOString() });   // F13: time of day kept, to compare with a family's save""", 'at')
rep("""        setStudents((sData || []).map(rowToStudent));
""", """        setStudents((sData || []).map(rowToStudent));
        // Studio F13: the families' own times from their lesson page (phaseH). Newer than her own marking -> used. No table yet -> nothing.
        _supabase.from("student_avail").select("student_id,avail,updated_at").then(({ data, error }) => {
          if (error || !data || !data.length) return;
          const fam = {}; data.forEach(r => { if (r && r.avail && typeof r.avail === "object") fam[String(r.student_id)] = r; });
          setStudents(prev => prev.map(s => {
            const r = fam[String(s.id)]; if (!r) return s;
            const mine = (s.avail && s.avail.at) || "", theirs = String(r.updated_at || "");
            if (!theirs || theirs <= String(mine)) return s;
            return { ...s, avail: { cells: r.avail.cells || [], pref: r.avail.pref || [], note: r.avail.note || "", at: theirs, from: "family" } };
          }));
        }, () => {});
""", 'load')
rep("""                : <span>Available times: not marked</span>}
""", """                : <span>Available times: not marked</span>}
              {student.avail && student.avail.from === "family" && fitHas(student) ? <span data-testid="detail-avail-family" style={{color:"#2e8a6e", fontWeight:600}}>from the family's page{student.avail.at ? ", " + fmtShort(String(student.avail.at).slice(0, 10)) : ""}</span> : null}
              {student.avail && student.avail.note ? <span data-testid="detail-avail-note" style={{fontStyle:"italic"}}>“{student.avail.note}”</span> : null}
""", 'label')
for old, new, tag in R:
    n = src.count(old)
    if n != 1: sys.exit('patch %s: found %d times' % (tag, n))
    src = src.replace(old, new)
open(sys.argv[2], 'w', encoding='utf-8').write(src)
print('ok', len(R), 'replacements')
