# Studio F11: ease of use (prepared, NOT applied)

Her words 12 Dec 2026: 21:18-21:27 (where to change a lesson time; make it easy), 21:28 (options to move, can't come, colours),
21:38 (moved yellow, can't come red, make-up green), 21:42 (not confirmed, waiting, that week only), 21:54 (public holidays out;
a lesson only for those who want it). Director's note 23:43 (Studio, ease of use; claude/director-queue-2026-12-12-evening.md).

Built on teacher-dashboard.html as committed in 6dbd7b6 (F10 + F9 applied; md5 0350b8b7…). Tested result md5 ad8f2452….
Apply: `bash _workspace/studio/apply_f11.sh` (stops unless the file is 6dbd7b6's and clean; patches with patch_f11.py,
part_helpers.js and part_schedule.py; checks the tested md5; commits teacher-dashboard.html alone). Then push.

## What changes
1. **Student page**: lesson day(s), time(s) and this week's length(s) at the top under the name, with an **Edit** button there
   (Edit student under More stays). No time: "Waiting: no lesson time yet".
2. **Name chips** (Today, Students) and the Studio office's names: the first name, or the whole name as stored when two
   students share a first name ("Mia R", "Mia T"); never two the same (a number is added if two stored names are identical).
   Today's chips follow this week's real lessons (moves, make-ups, one-offs; closed days and can't-comes left out).
3. **Reschedule popover** (drag, the pencil, or the menu's Move): **Length** 15 / 30 / 45 / 60 / 75 / 90 or any number;
   "This week only" (that week), "From this week onwards" (from that week on), "All weeks" (the usual length).
   A length change alone does not mark the lesson moved.
4. **One lesson menu** (tap a lesson on the Schedule; "Change ▾" on Today): open the student's page; Move or change length;
   Undo move; Undo length change; Can't come this week / Undo; Make-up lesson (date, time, minutes) / Remove; Lesson anyway
   (only on a closed day) / Undo; for an added lesson: Change date or time, Remove. **One-off lesson** from an empty time on
   the Schedule (the add popover's second button, was "This week only", which never showed for students who already had a
   lesson day). Status is a soft tint, a solid border and a word: Moved (yellow), No lesson (red, name struck through),
   Make-up (green), One-off (lavender), Holiday (grey), Lesson anyway (navy line).
5. **Not confirmed**: a tick in the student form; the slot has a dashed outline and the words "Not confirmed"; By month shows
   "Confirmed $… · Not confirmed $…" and "Not confirmed" under the name.
6. **Waiting**: students with no lesson time are listed under "Waiting" on Students (and on the Schedule and in By month);
   giving one a time in Edit moves them up.
7. **Closed days** (Studio details, public holidays): the slot is grey "Holiday", not counted, cannot be dragged; "Lesson
   anyway" counts that one lesson for that student. The day head says "Holiday" when every lesson that day is.
8. **Storage, no migration**: moves and the teacher's own skips stay in lesson_overrides as before; the rest in
   students.extra: `notConfirmed`, `sched.w["<week>/<slot>"]` {st: cant | anyway, dur}, `sched.durFrom`, `sched.add`
   [{kind: makeup | oneoff, date, time, dur, for}].

## How the month counts them (By month and the invoice cards)
- Moved: counted once, in the month of the day it moved to (as before).
- Can't come: **still counted** (the family's absence; her 2027 policy has no make-up credit). Director question.
- Make-up: not counted (it replaces a lesson).
- Lesson anyway: counted. One-off: counted at the 1st rate. Length change: no change to the fee (the rate is per lesson).
- Closed days are now judged on the lesson's real date: a lesson moved off a closed day counts; one moved onto it does not.
  With no F11 data, 144 month and term sums (9 made-up students, 12 months, 4 terms, a move, a skip, a from-week move) are
  identical before and after (f11-tests/t-same.js).

## Checked (Chromium, made-up students only; f11-tests/)
- The full dashboard with an in-memory stand-in for the database and a fixed clock (Mon 1 Mar 2027), at 390 and 1280 px:
  t-f11.js, 58 checks each, ALL OK at both widths, no page errors. March 2027 (5 Mondays with Easter Monday out, 5 Tuesdays,
  5 Wednesdays, Good Friday out): baseline, then a move (Wed 31 Mar → Thu 1 Apr: March 5 → 4, April 2), a can't-come
  (still 5), a make-up (not counted), a lesson anyway on Easter Monday (4 → 5, $240 → $300), a one-off for a Waiting student
  ($50), a length change; By month and the invoice cards agree; then every one undone and the sums back to the baseline;
  lesson_overrides holds only the move. Length from a week on; Not confirmed by the form; Waiting leaves when a time is given;
  Today's menu (can't come from Today; the chip leaves Today).
- Sideways scroll at 390: 10 px, the same before the patch (the header's "Lesson materials" button with the test's Tailwind
  build); not changed here.

## Not done / for the Director
- The **By term** view does not yet count Lesson anyway or one-offs (By month is her default).
- Can't come counted, make-up not: confirm.
- Green: Make-up is green as she chose; elsewhere green means logged / done ("✓ Logged", the logged slot's left line).
  The word "Make-up" on every green slot keeps them apart; not changed.
- The older make-up of the No lesson form (amber "Makeup · name" chip in the day head) still works beside the new one.
- Sunday lessons: the Schedule shows the Sunday before Monday while the fees count the Sunday after (as before F11).
- The Studio office box still counts term invoices (question on the board).
