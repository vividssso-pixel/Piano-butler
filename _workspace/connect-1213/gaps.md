# Gaps: what is missing, per area and for the whole check (13 Dec 2026)

Size: **small** = one run, one file; **medium** = one or two runs, a few files, tests; **large** = several runs and her
decisions. "Her" = what only Sohyun can do.

## For the whole check
| # | Gap | Size | Needs her |
|---|---|---|---|
| G1 | **A check runner outside the app.** Drills open as a site view only for ear training; any other drill opens the whole app. Needed: `drills.html?check=balance` / `?check=preview` (site view, no login): asks the map's drill levels (from `connection-map.json`), climbs by the map's rules, shows the result page. Reuses CheckRun (with "I don't know") and the placement's code. Dollhouse; drills.src.html is free after 14 Dec 19:13 Sydney. | medium | her look at the screens |
| G2 | **Results to her dashboard.** Today a result stays in the browser. Needed: a table `check_results` (enquiry or student, kind, answers per area, bands, at), row level security (teacher reads her own), and one function the check calls without a login, tied to a one-time token (as pb_save_avail in F13: server cleans every field, a few saves a day per token). PGlite tests first (`_workspace/sql-tests/`). | medium | an SQL file to run in Supabase (migration "I") |
| G3 | **An enquiry to hang it on.** The card "on the enquiry" needs an enquiry record; none exists (enquiries are emails). Comes with fitting times part 2: enquiry paste → an enquiry card (or a Waiting / Not confirmed student, as now) with a check link. | medium | one real enquiry, names removed, for the paste parser (already asked on the board) |
| G4 | **The dashboard card.** On the enquiry's (or student's) page: five bars "roughly Level …", strengths, two or three to raise, each with its link; later the end-of-term pair (then / now). Studio; teacher-dashboard.html free after 14 Dec 18:21 Sydney, and F13-F15 to be applied first. | medium | — |
| G5 | **The reply template that carries the link** (her mail app opens with the text; she sends). Part of fitting times part 2's four templates. | small | wording to approve (her voice) |
| G6 | **End-of-term re-check.** Same drill levels as the first check (fixed list, as the paper placement), the result saved as a second row, the card shows then / now. Small once G1, G2, G4 exist. | small | when to send it (week 9 or 10?) |
| G7 | **Ways forward that are held.** Every Learn link in the map is held (no Learn page is open; e/f/g/h/l/m/s chapters are empty placeholders). For her own studio, held pages work by their address; for a public "Where am I?" they must open first (Learn S1 waits on her iPad check). | — | her yes per chapter (as planned) |

## Per area
| Area | Gap | Size | Needs her |
|---|---|---|---|
| Reading | Fine as is (drills cover Level 0 to 3+). A "read a short tune" step at Level 1-2 would be closer to real reading than single notes: reading-steps 3 "Name the next note" or a sight-reading card. | small | — |
| Rhythm | Fine as is; the tapping levels (pulse 2-3, note-values 4, rhythm 7) need sound and good timing on a phone, so the check uses the looking levels; an optional "tap along" at the end. | small | — |
| Keys, scales, intervals | Level 3+ has drills (keys-4/-5, harmony-4…) but no Learn chapter written (h*, m*, s* are placeholders). | — | — |
| Ear | Drills exist from Beginner to Grade 8 (site view works). Sound is needed: the check must say "sound on" and offer "can't use sound now: skip" (the area then shows "not checked"). The Ear training card is still held (her look). | small | her look at the Ear training card |
| Playing, technique | **Nothing measures playing.** (a) Self-check lines (in the map; marked "from what you told us", never as a measured level): small. (b) **A 30-second recording**: a private Supabase storage bucket (`check-audio`), upload only through a signed upload address handed out by a function for one token (size and length limit, audio types only), her read only, deleted after the first lesson or 60 days; recording in the browser (MediaRecorder, mic permission; iPhone Safari gives mp4/aac); the privacy page and the sign-up text must say it (children's voices). | (a) small · (b) large | (b): yes or no first; then the storage SQL, the privacy wording, a parent's consent tick |
| Beginner preview | The drills exist (first-steps 1-2, ear-prep 1-3, pulse 1, note-values 2, posture-hands 3) but their words are written for a child alone. Needed: a parent line on each step ("Ask your child …"), big pictures, sound, nothing scored as failed, and a short "lesson 1" page: from Level book Beginner Room 1 (posture and hand shape; local PDF) and/or the Level 0 song book's lesson 1 (not read: off limits to runs). | medium | which lesson 1 (the Level book room or the song book) and her wording |

## Smaller notes
- diagnose.html (public) asks 8 self-report questions with old colours and its own head; it does not connect to drills
  or Learn. Rec.: leave it for now; when the public "Where am I?" comes, it replaces or redirects it (her call).
- The live placement (PlaceHB) and this check should share one list: the map's drill levels can become the
  placement's `PLACE_PAPER` later, so a family's check and the app's "My start" agree.
- Level names: the app says Beginner / Prelim / Grade 1; CLAUDE.md's rule (her 1 Nov) says Level 0, Level ½, Level 1-8
  for families, "≈ Grade" for the teacher only. The map keeps both; the result page should use one (Director question).
