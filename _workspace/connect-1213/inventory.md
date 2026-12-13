# Inventory: what already exists for each area (read from the files, 13 Dec 2026 21:30 Sydney)

Status words: **public** = open on the site (index, or no robots line, and linked); **held** = `noindex`, reachable by its
address, linked from no open page; **app** = inside drills.html (noindex, follow; the full app, not a site view);
**local** = on her Mac only (gitignored). "Preset" = can be opened straight at the right place by its address.

## 1. The drills (drills.html, compiled from drills.src.html)
- 177 drill ids read from today's drills.html in a browser (`DRILLS`, `chkConcept(id).levels`): `drills-inventory.json`
  (re-made by `make-drills-inventory.js`). 69 teaching drills with levels, 15 `hb-*` chapter drills (1-3 levels),
  92 `hbr-*` Handbook rooms (no levels: reading rooms) and the clock. Every level has a number and an English name.
- **Preset:** `drills.html?drill=<id>&tab=drill&level=<n>` opens a drill at a level (Learn uses it: p1-p10, t1-t12,
  b1-b3, s1-preview). This opens the whole app (no site view). `&site=1` gives the clean site view **only** for the ten
  ear-training drills (`EAR_SITE`: ear-prep, listen-sing, listen-write, listen-23, listen-3 … listen-8) and for two tools
  (`?tool=scale-finder&site=1&key=D&mode=minor`, `?tool=metronome&site=1`). 293 small tools open by `?tool=<id>`.
- The skill of each drill for the placement (`PLACE_SKILL`): ear / rhythm / reading / keys.
- Drills by area (the ones the map uses; full list in `drills-inventory.json`):

| Area | Drills (levels) |
|---|---|
| Reading (treble, bass) | note-names (5), staff (7), whole-staff (7), ledger-lines (7), reading-steps (9), accidentals (9) |
| Rhythm | pulse (5), note-values (9), time-signatures (10), rhythm (9), six-eight (6), tempo (9); rhythm-2/-3/-4 (2/4/4) |
| Keys, scales, intervals | first-steps (8), tones (7), scales (11), minor-scales (6), key-signatures (9), intervals (11), chords (10); keys-4/-5, harmony-2…-6, scales-1/-23/-3…-8, arps-6/-7/-8 |
| Ear | ear-prep (5), listen-sing (3), listen-write (4), listen-23 (3), listen-3 … listen-8 (5 each); sound levels inside intervals 7, minor-scales 2, chords 5, scales 7 |
| Playing, technique | posture-hands (3), hand-positions (5), scale-play (5); tools sit-check, hand-shape, arm-moves, posture-check, finger-numbers, arm-alignment, practice-timer, perfect-counter, sight-reading; The Butler's Metronome |
| Expression (not one of the five areas) | dynamics (10), signs (9), terms (9) |

## 2. "Where should you start?" (the placement, inside drills.html)
- Online, on the Handbook house (`HB_HOUSE = true`, so `PlaceHB` is the live one): four levels Beginner, Prelim,
  Grade 1, Grade 2 (`PLACE_PAPER`), six set drill levels each (e.g. Beginner: note-names 1, whole-staff 1,
  hand-positions 1, note-values 2, time-signatures 2, dynamics 1), fresh questions from the same levels each time;
  **5 or 6 right climbs, 4 or fewer stops**; "I don't know" button (CheckRun `dunno`). Result: a level ("My start:
  Prelim") and that level's Handbook rooms; kept only in the browser (`localStorage pb_place_v1`), nothing sent.
- The older two-ladder version (`Placement`: piano ladder + theory ladder, asks the last exams passed, round-robin over
  four skills, a one-skill miss still climbs and marks rooms to review) is still in the file but not used (`HB_HOUSE`).
- On paper: `drills.html?print=place` (the January PDFs, EN and KO).
- Reached from the map's chip "Where should you start? ▸" in the app: **app**; no address opens it directly.
- What it does not do: no area-by-area result, no ear or playing part in the live version beyond the drills named,
  no result leaves the device.

## 3. diagnose.html (Piano Diagnosis) — **public** (index, follow; linked once from index.html)
- 8 self-report questions, 2 in each of 4 domains (technique, ear, theory, sight-reading), 4 answers scored 3-0.
  Output: strengths and weak spots per domain, tips per domain, and pieces from the AMEB Prelim-G5, ABRSM Initial-G4 and
  Trinity Initial-G3 lists (YouTube, sheet and search links).
- **Not in line with today's site:** its own head (Recommend, Search), not the three rooms; colours outside navy + coral
  (#7c9fd4, #84c484, #c084d4); nothing links to drills, Learn or the free sheets; it measures nothing (self-report).
  Useful as wording for a playing self-check only.

## 4. recommend.html (Piece recommender) — linked once from index.html; no robots line
- Two steps (level, style) over the AMEB G1-G8 lists (exam and leisure) and the other boards: pieces to try. Not a check.
  Can serve "the way forward" for playing (pieces at the right level).

## 5. Learn (learn/*.html) — all **held**
- No Learn page is open: none in sitemap.xml, `OPEN_CHAPTERS = set()` in `_workspace/learn-gen-1203.py`,
  learn/index.html noindex.
- **Built (25 + 1):** p1-p10 (reading, keys, intervals), t1-t12 (rhythm), b1-b3 (bar lines, repeats, D.C./Coda), each
  with its drill preset; `learn/s1-preview.html` (major scales, scales level 3).
- **Locked placeholders (no lesson yet, noindex, follow):** e1-e10, f1-f7, g1, h1-h10, l1-l7, m1-m7, s1-s6.
  Linking them gives a title only.

## 6. Books and sheets
- **Public:** printables/scales.html (the free Scales book: Major, Minor, whole), scale-fingering-chart,
  one-key-a-day, staff-and-keyboard-paper, weekly-practice-sheet, circle-of-fifths-to-colour, big-grand-staff,
  grand-staff-paper, manuscript-paper-large/-medium/-small.
- **Held:** chords.html (Chords book, 49 pp.), scale-c-major.html and scale-d-minor.html (the two key-page samples,
  e6b91c5), the nine technical-work checklists (closed by her 11 Dec), diploma planners, 21 reference topic sheets,
  practice-diary.html, game pages.
- **Preset:** the key pages are one address per key; the Scale finder opens on a key (`key=`, `mode=minor`).

## 7. Repertoire lists — **public**
- AMEB: Prelim/piano-repertoire_prelim.html, G1 … G8 (piano-repertoire_g1 … _g8), CertP, AMusA, LMusA; ABRSM and
  Trinity lists in ABRSM/, Trinity/. They carry the measuring kit (who_am_i) and the Scales band.

## 8. Level 0 / Beginner material
- **Level book Beginner** (`Claude outputs/Level books …/levelbook-beginner.pdf`, **local**): 12 rooms; Room 1 =
  posture and hand shape (story page, then three steps). A good "first lesson preview" source.
- **Level 0 song book, lesson 1:** **모름: 데이터 없음** — `_workspace/songbook` is off limits to runs; CLAUDE.md names
  only the sample Lesson 5 (Mary had a little lamb) and the frame (listen and sing, say and clap, read it, four ways,
  move it, check).
- Note: Learn **B1** is "Where every bar begins" (bar lines), not a first lesson; the Handbook's Beginner floor starts
  with the rooms hbr-B1, hbr-P1 … (`HB_GRADE_FLOORS`).

## 9. The Studio side (read only)
- teacher-dashboard.html: students, lesson links (`student_links` tokens), lesson requests (Phase F/G), F12-F15
  prepared. **No enquiry record yet**: enquiries arrive by email; "fitting times" part 2 (enquiry paste, reply
  templates) is not built. lesson.html: a family's page by token (pb_get, requests; F13 adds pb_save_avail).
