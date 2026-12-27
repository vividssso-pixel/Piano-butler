# Studio K3: no parents' link before a lesson time (nightly rooms run, 28 Dec 2026)

Board, For the Studio: "Students imported with no lesson time keep Monday 16:00: no parent link until they have a time."

Why: a student with no lesson time yet (`extra.noSlot`, shown as "Waiting: no lesson time yet") still holds
`lesson_day = Monday`, `lesson_time = 16:00` in the table. lesson.html reads those columns, so the lesson-change page
would offer Monday 4 pm lessons that are not theirs.

What changed (teacher-dashboard.html only, `patch_k3.py`, four exact-once replacements):
- Student page, Student link settings, "Lesson changes (for parents)": for a student with no time, one line
  ("No lesson time yet, so there is no link to send. Give a time in Edit first ...") instead of the address and its
  Copy link / Copy message buttons; pb_lesson_info is not called for that token.
- Fees, the invoice text: the sentence "can be online at the usual time: <link>" is left out for a student with no time.
- Nothing in the database changes. Giving the student a time in Edit brings both back.

Not changed (would need the server, a migration she runs): lesson.html opened with such a student's old link still lists
Monday lessons. Only links already sent before this change can do that.
Seen, not changed (her 26 Dec choice, K2): with "Practice and drills" off (the default) the whole Student link settings
item is hidden, and with it this lesson-change box; new parents' links can then only go out inside an invoice text.

Tests (made-up students, cloud Chromium; `_workspace/studio/f13-tests/`):
- `t-k3.js` 1280 and 390 (FEES_VIEW=cards F19_AUTOTAB=1): ALL OK on the patched file; on the old file the four
  "Zoe (no time)" checks FAIL, so the test catches the fault. Mia (Monday 3:30 pm) keeps her link, box and invoice line.
- `t-k2.js` 1280 / 390 ALL OK; with DRILLS_ON=1: `t-f19.js` 1280 ALL OK (42 OK, same as the old file), `t-j3.js` 1280 ALL OK.
- JSX of all three blocks compiles (`jsx-check.js`).
- harness.js takes `init` (a test's own init scripts; t-k3 uses it to give the fake database an rpc).
