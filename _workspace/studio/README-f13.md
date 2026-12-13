# Studio F13: fitting times, part B (prepared, NOT applied)

Her words 12 Dec 2026, 22:00 (Director's queue, "fitting times"): families mark THEIR available times, a blank week grid to
paint plus a 1st, 2nd and 3rd preferred time, for current students on the lesson-request page (their link), nothing of her
timetable visible. Part A (F12, applied 73005e3) gave the dashboard side; this is the family's side.

Prepared by the nightly rooms run of 13 Dec (evening) as patches, because teacher-dashboard.html had 73005e3 within 24 hours
and lesson.html is a page families already use.

## What she does
1. Supabase > SQL Editor > New query, name it "H family times", paste all of
   `migrations/2026-12-13_phaseH_family-times.sql`, Run. Safe to run again.
2. `bash _workspace/studio/apply_f13.sh` (stops unless lesson.html is fc33d7c's, md5 0480ec2b…, and teacher-dashboard.html is
   73005e3's, md5 64fc80e5…, both clean; checks the tested md5s 821890c4… and 1f0d960a…; commits those two files alone).
3. `git push`.
Either order of 1 and 2 works: before the migration the new section on lesson.html stays hidden and the dashboard reads
nothing new, so both pages behave exactly as now.
4. To ask a family: send their usual lesson link with `&times` at the end (`lesson.html#k=<their link>&times`): the page opens
   at "Times that suit you". The same section is also at the foot of their usual lesson page, with a link near the top.

## What it does
- **Database (phaseH):** a new table `student_avail` (one row per student: cells, up to 3 preferred times, a note of up to 300
  characters, when it was saved). Row level security: the teacher reads and may delete her own students' rows; nobody writes it
  directly. Two functions for the family's link:
  - `pb_avail_get(token)`: their own saved times (or, if they never saved, the times she marked for them on the dashboard), and
    nothing else: no fee, phone, surname, timetable or other student.
  - `pb_save_avail(token, avail)`: the server keeps only well-formed half-hour cells ("Tuesday 16:00"), up to 3 preferred
    times, and the note; at most 20 saves a day for one link.
  - Kept in its own table, not in students.extra (as the F12 README first proposed), because the dashboard writes a student's
    whole extra when she saves anything: an open dashboard could otherwise wipe what a family has just sent.
- **lesson.html:** "Times that suit you": Monday to Sunday, 7 am to 9 pm in half-hours (as the dashboard), tap to mark (on a
  computer, press and drag); "Best times, if you have them" 1st / 2nd / 3rd (day and time); a note; Save these times; "Saved,
  Sun 13 Dec, 7:06 pm. Thank you: I will use these when I plan the term." Words: "This does not change your lesson time now.
  Only I see it." Taller cells on touch screens; the page still scrolls with a finger on the grid. `lesson.html#demo` shows
  sample times and sends nothing.
- **teacher-dashboard.html:** after the students load it reads `student_avail`. Where a family's save is newer than her own
  marking, it becomes that student's available times everywhere (student page, Fitting times, "Who could take this time"),
  with "from the family's page, 25 Feb" in green on the student page; the note shows in italics. When she edits the times
  herself, her save wins (her marking now keeps the time of day). The dashboard never writes `student_avail`.

## Checked
- `_workspace/sql-tests/phaseH-sqltest.mjs` (PGlite; ids uuid and bigint, extra as text and jsonb): **102 passed, 0 failed**.
  Get: nothing marked → none; the teacher's marking cleaned; no mobile, surname or fee in any answer; wrong or short token.
  Save: cells cleaned, de-duplicated and sorted; bad preferred times and unknown keys dropped; note trimmed; clearing allowed;
  wrong shapes, 337 cells, 4 preferred times, a 301-character note, null, wrong or inactive link refused; a family save wins
  over her marking. Security: anon cannot read or insert the table or call the helper; teacher B sees and deletes none of A's;
  no teacher can insert or rewrite a family's times; the 21st save in a day is refused, the next day works; deleting a student
  deletes the row. Migration runs twice. phaseF's own test still 38 passed.
- `f13-tests/t-lesson.js lesson.f13.html` (Chromium, stubbed server, made-up child "Mia"): **32 passed, 0 failed**. Before the
  migration (404) the section and link stay hidden and the lessons list as before; saved times, 1st choice and note shown;
  mouse drag paints, click unpaints, Enter paints; Save sends only cells, two whole choices and the trimmed note; Saved line;
  the server's too_many / note / link answers shown; 320 and 390 touch: tap paints and unpaints, `&times` opens at the
  section, cells ≥ 28 px wide, no sideways scroll; 1280 no sideways scroll; a lesson change still sends; #demo sends nothing.
- `f13-tests/t-f13-dash.js new.html 1280` and `… 390`: ALL OK (family's newer save used; her newer marking kept; a student
  with no marking gains the family's; Who could take Fri 4:30 → Zoe; the student page line; her edit stores an ISO time,
  keeps the fee, drops "from the family's page"; the dashboard never writes student_avail; without the table nothing changes;
  no page errors). F12's t-f12.js 1280/390 ALL OK; F11's t-f11.js 1280 ALL OK, 390 the same single "sideways scroll 10 px"
  as on 73005e3 itself; t-same.js: 144 sums identical; JSX compiles.
- apply_f13.sh on a scratch git copy: one commit of the two files, a second run stops.
- Pictures: `Claude outputs/_nightly-1213h/for-her/`.

## For the Director
- Own table instead of students.extra (reason above). Rec. keep.
- The family page shows Monday first (her dashboard grid starts on Sunday). Rec. keep (families read Monday first).
- No notice to her when a family saves (it shows the next time she opens the dashboard). Rec. later, with the enquiry part.
