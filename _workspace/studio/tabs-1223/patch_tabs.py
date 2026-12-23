# Studio 23 Dec: on phones (<=640 px) the "Materials" link leaves the tab row (it pushed the row 10-80 px past the screen
# at 390-320 px) and sits with the header buttons; tab words never break mid-word. Exact-once replacements.
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "teacher-dashboard.html"
s = open(P, encoding="utf-8").read()
R = [
 ('    .pb-mat:focus-visible { outline:2px solid var(--coral); outline-offset:2px; }\n',
  '    .pb-mat:focus-visible { outline:2px solid var(--coral); outline-offset:2px; }\n    .pb-mat-m { display:none; text-decoration:none; }\n'),
 ('      .pb-mat { font-size:12.5px; padding:5px 10px; }\n',
  '      .pb-mat { display:none; }\n      .pb-mat-m { display:inline-block; }\n      .pb-tab { white-space:nowrap; }\n'),
 ('            {" "}<button onClick={()=>setShowAdd(true)} className="pb-act primary">+ Add student</button>{" "}',
  '            {" "}<a href="drills.html?teacher=1" className="pb-act quiet pb-mat-m" data-pb="materials" title="Chapters, toolbox, printable books and cut-outs">Materials ↗</a>{" "}<button onClick={()=>setShowAdd(true)} className="pb-act primary">+ Add student</button>{" "}'),
]
R.append(('    @media print { .pb-rule, .pb-tabs { display:none !important; } }\n',
  '    @media (max-width:360px) { .pb-tab { font-size:14.5px; padding:10px 7px 7px; } }\n    @media print { .pb-rule, .pb-tabs { display:none !important; } }\n'))
for a, b in R:
    n = s.count(a)
    if n != 1: sys.exit(f"expected once, found {n}: {a[:70]}")
    s = s.replace(a, b)
open(P, "w", encoding="utf-8").write(s); print("ok", len(R))
