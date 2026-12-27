#!/usr/bin/env python3
"""Studio K3 (rooms board, For the Studio: "Students imported with no lesson time keep Monday 16:00: no parent link
until they have a time"). Nightly rooms run, 28 Dec 2026.

A student with no lesson time yet (extra.noSlot) still has lesson_day 'Monday' / lesson_time '16:00' in the table, and
lesson.html reads those columns, so the parents' lesson-change page would offer Monday lessons that do not exist.
Until the student has a time:
  1. the "Lesson changes (for parents)" box on the student page shows a line instead of the link and its Copy buttons;
  2. the invoice message (Fees) leaves out the "can be online at the usual time: <link>" sentence.
Nothing in the database changes; giving the student a time in Edit brings both back.

Usage: python3 _workspace/studio/no-time-link-1228/patch_k3.py [teacher-dashboard.html]
Every replacement must match exactly once, or nothing is written.
"""
import sys, pathlib

F = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "teacher-dashboard.html")
s = F.read_text(encoding="utf-8")

EDITS = [
    # 1a. the box takes noTime
    ("function LessonLinkBox({ token, active }) {",
     "function LessonLinkBox({ token, active, noTime }) {   // Studio K3: noTime = no lesson time yet, so no link"),
    # 1b. no RPC call for a student without a time; after the hooks, the box shows one line instead of the link
    ("""    _supabase.rpc("pb_lesson_info", { p_token: token }).then(({ error }) => { if (!off) setReady(!error); }, () => { if (!off) setReady(false); });
    return () => { off = true; };
  }, [token]);
  const url = lessonLinkUrl(token);""",
     """    if (noTime) return () => { off = true; };
    _supabase.rpc("pb_lesson_info", { p_token: token }).then(({ error }) => { if (!off) setReady(!error); }, () => { if (!off) setReady(false); });
    return () => { off = true; };
  }, [token, noTime]);
  if (noTime) return (
    <div className="mt-4 pt-4" style={{borderTop:"1px solid #ecebf3"}} data-testid="lesson-link">
      <p className="text-sm font-bold mb-1" style={{color:"#26296b"}}>Lesson changes (for parents)</p>
      <p className="text-xs rounded-lg p-2" style={{background:"#faf6ec",border:"1px solid #efe9d9",color:"#62649a"}} data-testid="lesson-link-notime">No lesson time yet, so there is no link to send. Give a time in Edit first: until then the page would offer lessons at a time that is not theirs.</p>
    </div>
  );
  const url = lessonLinkUrl(token);"""),
    # 1c. the student page passes it (lessonDay is "" while extra.noSlot is set)
    ("<LessonLinkBox token={row.token} active={active}/>",
     "<LessonLinkBox token={row.token} active={active} noTime={!student.lessonDay}/>"),
    # 2. the invoice message: no lesson-change link for a student with no time
    ('const link = links[s.id] ? lessonLinkUrl(links[s.id]) : "";',
     'const link = links[s.id] && s.lessonDay ? lessonLinkUrl(links[s.id]) : "";   // Studio K3: no link before a lesson time'),
]

for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        sys.exit(f"STOP: expected 1 match, found {n}: {old[:70]!r}")
    s = s.replace(old, new)
F.write_text(s, encoding="utf-8")
print("patched", F)
