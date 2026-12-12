# Studio F8 (her 12 Dec 14:23-14:30; Director's note 14:32)

No student data in this folder: names, times and fees stay in `private-studio/` (excluded from git).

- `patch_f8.py`: the dashboard change (rates per slot, pays by, no lesson time yet, By month card). Prepared, NOT applied yet: teacher-dashboard.html had a Studio window commit within 24 h (0eb1a0d). `bash _workspace/studio/apply_f8.sh` applies it (stops if the file changed) and commits the one file.
- `make_import_f8.py`: from her sheet (CSV in private-studio/) writes `private-studio/import-students-2027.sql` and `private-studio/import-preview.md`.
  `python3 _workspace/studio/make_import_f8.py private-studio/students-2027.csv private-studio --anchor "<the existing student's exact name>"`
- `_workspace/sql-tests/studioF8-import-sqltest.mjs`: runs an import SQL twice on PGlite with made-up data and checks: no duplicates, the existing student updated (keeps start date, grade, contact), stops with nothing changed when there is no owner, two owners, a doubled name, or a non-text extra column; other teachers untouched.

Order for her: 1) apply_f8.sh and push (the dashboard knows "no lesson time yet"); 2) run the import SQL in Supabase; 3) move the overlaps in the Schedule tab (import-preview.md).

Checks (12 Dec, made-up students): Babel compiles the page script; Chromium 390/1280 with a fake Supabase: By month numbers equal the hand count (Late January 2027: Bank $60, Cash $100, All $160; February 2027: Bank $180, Cash $550, All $730, incl. a two-slot student 4 + 4 at $75 / $50 with a moved lesson, a skipped week and a "from this week" skip on a fortnightly student; April across the term break); the no-time student is under "No lesson day yet" on the Schedule and gets no term invoice lessons; the form saves fee, fee2, payBy and noSlot; no page errors. The page's sideways 10 px at 390 is the header's Lesson materials link, as before.
Open: the TERM invoice still multiplies every lesson by the 1st-lesson rate (feeCalc); a two-slot student with two rates needs two invoice lines (board question).
