# Studio live check, for her signed-in session (prepared 21 Dec 2026, 13:15-13:45 Sydney, scheduled rooms run)

Board priority 1 (her 21 Dec 13:11: "Studio check FIRST"). This sheet replaces the 5 Dec list in
claude/studio-lesson-requests-2026-12-04.md, which predates F8-F19 and migration H. Nothing in the product was changed
to make it. Do every step on the test student, never on a real child; undo what is left over at the end.

## Measured before her session (21 Dec 2026, 13:15-13:40 Sydney)
| What | Result | Source |
|---|---|---|
| Live files = the Mac's HEAD | teacher-dashboard.html (553,246 B), lesson.html (29,022 B), login.html (9,295 B): SHA-256 equal to HEAD (F19, 6b2c1ce; lesson.html 9bc0664) | fetch from thepianobutler.com in her Chrome vs sha256sum on the HEAD files |
| Tests on HEAD's dashboard (made-up students, fake database, Chromium) | ALL OK at 1280 and 412: t-f19, t-f18, t-f17, t-f13-dash (each run alone); t-f16 (39), t-f16-split (5), t-f14-on18 (31), t-f15-on18 (32) with `F19_AUTOTAB=1 FEES_VIEW=cards` as README-f17/f19 say (without the Cards setting t-f16 and t-f14-on18 fail: they read the cards, a test setting, not a page fault) | `_workspace/studio/f13-tests/` |
| lesson.html tests (stubbed database) | 32 passed, 0 failed | `f13-tests/t-lesson.js` |
| lesson.html live, no link | "This page needs your link" card, no console errors | her Chrome |
| Her sign-in | already signed in in her Chrome: login.html goes straight to the dashboard; tabs Today, Students, Schedule, Fees & notices; no console errors, no sideways scroll at 1535 px | her Chrome, read only |
| Term 4, 2026 in Settings | **not added**: the saved terms are Term 1-4, 2027 only (so December 2026 shows no Holidays band and is $0 in By term) | Fees & notices > Settings, text only |
| Closed day ranges | none | same |
| "Test (me)" student on Today | not seen on Today's text (may exist on Students) | Today text only |
| Migrations F, G, H run in Supabase | **모름: 데이터 없음** (the dashboard hides the requests box both when the table is missing and when it is empty; no room can reach the database) | — |

Only text was read in her dashboard; no screenshot, no names, nothing saved. The Fees part button was left on "This month".

## Her steps first (only she can)
1. Supabase > SQL Editor: run, if not yet run, `migrations/2026-12-04_phaseF_lesson-requests.sql`, `2026-12-05_phaseG_learn-done.sql`,
   `2026-12-13_phaseH_family-times.sql` (each safe to run twice; tests 38 / 104 / 102 passed). To know: in Table Editor,
   `lesson_requests`, `student_avail` exist?
2. Fees & notices > Settings > Add a term > Term 4, 2026 with her real first and last day > Save studio details (README-f19).

## The check (desktop in her Chrome, then the same on her phone)
| # | Day-one job | Do | Expect |
|---|---|---|---|
| 1 | Sign in | open teacher-dashboard.html on her phone | dashboard, not the sign-in page (desktop already measured) |
| 2 | Test student | Students > "+ A test student for you" | "Test (me)" appears with a lesson day and time |
| 3 | Student page (F11, F18) | open Test (me); Edit day/time/length; GST choice; Extra charges: one line $10 every lesson | the top shows the new time; the line is listed |
| 4 | Schedule | move this week's lesson; skip next week; Undo both | moved / greyed, then back |
| 5 | Close days (F19) | Close days: two days in January, label "Test" | band "Closed: Test …" with Undo; Undo removes it |
| 6 | Today: log a lesson | Log lesson: one piece, one scale, homework; End lesson | it shows in the student's history |
| 7 | Missed lesson | "No lesson" on one lesson, fee counted, make-up date | make-up shows on Today and Schedule |
| 8 | Fees (F10, F15-F17) | By month: the month with the test lessons | Test (me) row: lessons x rate + $10 lines, GST as chosen; This month / Lessons by student totals agree |
| 9 | Drills link | Student page > Settings > Student link: create, copy | link opens drills in a private window as the student |
| 10 | Start floor | Progress > Start and checks: set a floor | the student's house starts there |
| 11 | Lesson changes (needs F) | the link with lesson.html#k=…: send a request for the next lesson | the policy answer shows; the request appears on Today > Lesson change requests; Done clears it |
| 12 | Times that suit you (needs H) | on lesson.html mark two times, 1st best | Fitting times on the dashboard shows them |
| 13 | Undo | remove the test request, the log, the charge; pause or delete Test (me) | the real students untouched |

Record each row here with the date and pass / fail; a fail goes on the board for the Studio with the step.
