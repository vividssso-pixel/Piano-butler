# Studio F12: fitting times, part A (prepared, NOT applied)

Her words 12 Dec 2026, 22:00-22:06 (Director's queue, "fitting times": families mark THEIR available times, never hers; on the
dashboard a student's or enquiry's available areas over her Schedule, preferences numbered, overlap with her free time shown
strongly; tap an empty slot to list who could take it; several people at once for planning a term). Order of the Studio bundles:
(1) month invoices + GST (F10, applied), (2) ease of use (F11, applied dd3c086), **(3) fitting times**, (4) money.

Built on teacher-dashboard.html as committed in dd3c086 (F11 applied; md5 ad8f2452…). Tested result md5 64fc80e5….
Apply: `bash _workspace/studio/apply_f12.sh` (stops unless the file is dd3c086's and clean; patches with patch_f12.py and
part_fit.js; checks the tested md5; commits teacher-dashboard.html alone). Then push.

## What part A does (dashboard only)
1. **Available times** for any student (an enquiry goes in as a new student with no lesson time, so it shows as Waiting, F11):
   a week grid Sunday to Saturday, 7 am to 9 pm in half-hours, tap a cell or press and drag to mark the times the family can
   come; **1st, 2nd, 3rd preferred time** (day and time); a note. Opened from the student's page ("Mark times" / "Edit times"
   under the lesson line, which now also reads "Available: Tue 4:00 PM to 6:00 PM, … · 1st Thu 3:00 PM · …") and from the
   Schedule's panel ("Edit times").
2. **Fitting times** (button above the week on the Schedule): a panel of every student as chips, Waiting first, then Not
   confirmed, then the rest; it opens with the Waiting and Not confirmed students who have times already chosen. Each chosen
   person gets a colour and a lane in every day column: **solid** where they can come and she has no lesson, **pale and dashed**
   where she already has one (her own lesson for that student does not count against them; closed days and can't-comes count as
   free). Their 1st / 2nd / 3rd choices show as numbered dots at those times. The grid grows to cover the chosen people's times.
3. **Tap an empty time** while Fitting times is on: "Who could take this time": everyone with marked times (not only the chosen)
   whose times cover that start plus their lesson length; those who would run into one of her lessons are listed last with
   "Clashes with Leo 5:00 PM"; a preferred time shows "1st choice". Open goes to the student's page; **Add a lesson here** opens
   the usual new-lesson box at that time (existing student / one-off / new student, as before). Close Fitting times and an empty
   time opens the usual box again.
4. **Storage, no migration**: `students.extra.avail = { cells: ["Tuesday 16:00", …], pref: [{ day, time }] (≤ 3), note, at }`.
   Nothing else is changed; fees, months and terms do not read it (144 month and term sums identical before and after).

## Not in part A (the rest of the bundle)
- **The family's own grid on lesson.html** (their link): needs a new database function and a migration (she runs it), then the
  same grid on the page with nothing of her timetable shown. Next Studio run, as a migration file with PGlite tests.
- **Paste an enquiry email**: the parser needs her present enquiry form's field names (모름: 데이터 없음; one pasted enquiry with
  names removed is enough).
- **The four reply templates and "no reply after 5 days"**: the Director drafts them first (in her voice), or from one or two of
  her past replies.
- **"Make student" from an enquiry**: covered for now by adding the enquiry as a new student with no lesson time (Waiting) and
  Not confirmed (F11), then marking their times.

## Checked (Chromium, made-up students only; f12-tests/)
- `node f12-tests/t-f12.js new.html 1280` and `… 390` (node_modules as in f11-tests): 35 checks each, ALL OK, no page errors. Fixed clock Mon 1 Mar 2027.
  Zoe (Waiting, 45 min) Tue 4-6 pm, Thu 3-5 pm, 1st Thu 3:00, 2nd Tue 5:00; Noah (Not confirmed, Mon 5:00, 30 min) Mon 5-6 pm,
  Wed 4-5:30 pm. Lanes: Zoe Tue 4-5 solid, 5-5:30 pale (Leo), 5:30-6 solid; Noah Wed 4-4:30 solid, 4:30-5:30 pale (Ava); Noah's
  own Monday lesson does not count against him. Thu 3:00 → Zoe, 1st choice; Tue 4:30 → Zoe, clashes with Leo 5:00; Tue 4:15 →
  Zoe fits; Fri 3:00 → no one. Add a lesson here → the usual box. Editor: drag paints, tap unpaints, Cancel saves nothing, Save
  writes extra.avail (Ivy's fee kept beside it); the week grows to 9 am for a Wed 9-10 time; the student page line.
- F11's own test `t-f11.js` on the patched file: 1280 ALL OK; 390 the same single "sideways scroll 10 px" as before the patch
  (the header's Lesson materials button in the test's Tailwind build; not changed here). `t-same.js`: 144 sums identical.
- JSX compiles (jsx-check.js). apply_f12.sh tried on a scratch git copy: one commit of the one file, the tested md5, a second run
  stops.

## For the Director
- Lanes side by side: with four or more chosen people each lane is narrow (a quarter of a day column). Recommendation: keep; she
  plans a few at a time.
- Colours: navy, coral, then green, plum, amber, blue for the 3rd-6th person (coral is a person's colour here, not an alert).
  Recommendation: keep.
- The grid runs 7 am to 9 pm in half-hours. Recommendation: keep unless her studio opens earlier or later.
