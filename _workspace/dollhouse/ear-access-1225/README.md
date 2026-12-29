# Ear training: what a visitor may use (25 Dec 2026)

Her words: 18:10 "B", 18:12 "1월 말 아니고 1월 6일전에", 18:13 "응".

| Who | How the page knows | What opens |
|---|---|---|
| Visitor | neither of the two below | the ear check, step 1 of each of the 9 skills, Rhythm reading levels 1-2, Ode to Joy |
| Student | their own link on this device, or `/ear-training/#k=<token>` | everything |
| Teacher | the device is signed in to the dashboard | everything |

- A locked step, level or mock exam shows a lock; a tap shows "Opening soon". No price, no sign-up.
- See the visitor's view on any device: `/ear-training/?visitor=1`
- A link that the teacher has switched off is a visitor, with one line that says so. Offline, a kept link still opens everything.
- Soft lock: the code is in the page, and the same drills can be reached at `drills.html` by someone who knows the address (unlisted).
- Google Analytics, counts only (no name, no link): `ear_open {who}`, `ear_check_done {full}`, `ear_locked {what}`.

Files: `p50.py` (drills.src.html), `p50-precompile.py` (tools/precompile.js: open or held from `tools/ear-open.json`),
`open.py` (the opening, and the way back), `tests/` (t50.js who gets what; full.js a student loses nothing).

Opening, on her word only: `python3 _workspace/dollhouse/ear-access-1225/open.py --open`, commit the four files, she pushes.
Closing: `--close`, commit, push. Checked in cloud Chromium at 320, 390, 1280. Not checked: real sound, a real phone, Safari.

## p51: one thing on the screen (25 Dec 2026, her 20:01 and the note she passed on at 20:03)
- Start, a step in a list and a grade's test open the step on its own page: back, five dots, the question. No site header, no list.
- Every step: one big Play, the answers after it, Next at the foot. The ear check uses the same page.
- After five: the result. 4 or 5 right: one big Next, a quiet Go again. Under 4: Go again is the big one.
- A visitor's Next goes to the next free step (step 2 is locked), so a pass never ends at a lock. The lock itself is p50's.
- Rhythm reading has its own page, from its card on the home. The home starts with Next; the three numbers moved down.
- The reward, on ONE step for her look (Rhythm, step 1): `EarRewardRhythm`, the rhythm just heard as a tune of our own over
  C, G7, F, G, C, about 8 seconds; Next stops it. Another step gets one through `EAR_REWARD`.
- The phone's Back button goes one page back (one history entry).
- GA4: `ear_round {step, right}`.
Tests: flow.js (a round), all.js (all 59 steps), grade.js (a student, grades, mock exam, Back), rw.js (the reward's ten rhythms), t50.js.

## p52: the reward on a second step (her 25 Dec 20:31 "응 좋은 생각이야")
- Sing it back, step 1 (`EarRewardTune`): the four notes heard, a step higher, the four notes again, then E D C with C, G7, C. Test: rt.js.
- Only these two steps have a reward, on purpose.

## p53 and p54: the mock exam on the one page, and only what is needed (her 25 Dec 20:36 and 20:38)
- p53: the mock exam has the same page (a dot a test, Next at the foot, the examiner's words behind the ⓘ). Its end: ✓ / ✗ per
  test and one big button to practise the first one missed. Music, playing twice and marking unchanged. The house keeps its look.
- p54, taken out: the home's three numbers; the nine skill rows and bars (one row, All skills, opens them on their own page);
  the grade page's ready box; "Five questions a step"; the explanation after a right answer; "This step is done."
  No step, game or exam was removed. Home: Next (with the ear check until it is done), the exam grade, three rows.
- Tests: mock.js sits a whole mock exam (nine grades passed); t50.js, all.js, grade.js, rt.js as before.

## p55: no step asks what another step already asks (25 Dec, her 21:20)
59 steps to 53; the 34 exam tests and 9 mock exams all stay. Gone: listen-4:23, 24, 45 (same questions as a neighbour or the grade's
own test), listen-4:34 (joined to 33, which says first which part to sing), and from the ladders only ear-prep:5 and listen-write:3
(still drills in their own chapters). Grade 4's tests now take their steps from the skills, like every other grade.
Source md5 after p55: a8e6701ca61f; drills.app.js 891fa58c7ca6. tests/house4.js opens the house's Grade 4 room.

## p57: three design points (25 Dec, her 23:04 and 23:05; on top of note-reading-1225/p56.py)
EarStage puts the question in the middle of the screen (measured once a question; the room is given back when the answers need it);
EarPic is one small drawing a skill on the Next card; the exam grades are two rows on a phone. tests/ans.js (Next is on the screen
after an answer at 390x664, 320x568, 1280x800), tests/pics.js (the nine drawings). tests/t50.js needs about 110 s at 320.

## p58: one thing to look at (25 Dec, her 23:19 "단순하게 눈이 한곳을 바라볼 수 있도록", "맞춰줘")
Beat 1 is one round pad: My turn, count-in, tapping (green or red ring) and the result are all in it; "Listen first" is a quiet link under
it. The first button of the Grade 5-8 pads is the dark one, and the line that repeated it is gone (ear pages only). tests/drum2.js taps a
whole turn; the pad never moves while it is used. Source md5 8147e129b489; drills.app.js ba800b8ad9e5.

## p59: the site's own header, and "Remember the phrase" one thing at a time (26 Dec, her 00:11 "1,2 응")
`python3 p59.py drills.src.html tools/precompile.js`. The ear pages load /lib/pb-header.css (precompile.js adds the link) and use the same
header markup as every other page: they were the only pages still on the header of before 23 Dec. If the ?v= of that stylesheet changes, change
it in tools/precompile.js too. Grades 7-8 memory steps: button, then music and clock, then boxes and keys, then the result. tests/mem.js.

## p60, p61: plain questions, and the ear map (26 Dec, her 01:19 and 01:23, testing on the iPad)
p60: every question says what you hear, then what to do ("The first note is 1. What number is the second?"). tests/words.js prints every
question before and after listening. p61: the ear check's result is a picture of the ear: what kind of ear, a map of nine skills that grows
with practice, two things to practise next with the reason, all nine folded. The check is nine answers, so the page claims only right or not
yet; the old one said "Dig in here" of a skill whose answer was right. tests/map.js (five results), tests/grow.js (the map after practice).

## p62: Rhythm reading on the shared page, and "Question 2 of 5" everywhere (26 Dec, her 01:39)
Two rows of circles (eight levels, five rhythms) are one row of five dots with the count in words; the levels are a list behind Back; the result
page is the steps' own. The phone's Back goes to the levels, then home (grade.js and t50.js in the cloud were changed to match). The saved levels
(pb_rhythm_read_v1) carry on. tests/rr.js taps a whole round; tests/cnt.js reads the count and checks that the pad stays still.

## p63, p64: Ode to Joy out, and Today (26 Dec, her 20:45 to 20:47)
p63 takes "Play with the music" out (she does not like it; the code is in git at a0a47e8). p64: the app decides what to practise, three rounds a
day: what was missed (one step easier after two misses), what was learnt 3 / 7 / 21 / 60 days ago, the lowest next step, and one more look at
what the ear check took as known. The rules are in p64.py's head and in earPick; the gaps are EAR_GAP. tests/sim.js plays 60 days for four
kinds of player (no step twice a day, nothing locked, no empty day); tests/today.js plays one day in the browser and looks at the next.

## p65: Sing one note, and see it: a TRIAL (26 Dec, her 21:01 and 21:05)
A row on the ear home for the teacher's device and student links only; not in Today, no record, visitors do not see it. The voice's pitch is read
in the page (YIN) and thrown away; the microphone stops at the end, on Back and when the page is hidden. Right = within 50 cents for 0.7 s, any
octave. tests/pitch.js: 2,016 computer-made voices; tests/sing.js: five sung cases. NOT tried with a real voice, a child or an iPad: that is the
trial. If it goes in: first in the Sing it back ladder and Today, a line about the microphone in privacy.html (the Library's), then visitors.

## p66: Sing and see, four levels (26 Dec, her 21:17 "아직 해보지는 않았는데 늘려줘"); still a trial
One note, two, three, five notes home to C; p65's page with a green step for each note. The page waits for the child (0.4 s on the note, or 7 s
and on), says which note was off, and does not judge rhythm. Levels passed: pb_sing_v1. tests/sing2.js (LV=1 to 4) sings each level with one
wrong note; tests/sing.js the odd cases. The five numbers to set after a real voice: SING_BAND 50, 0.7 s, 0.4 s, 7 s, and 0.006 (how quiet).

## p68: the first test of every grade, whole, for a visitor (27 Dec; her 26 Dec 01:10 "b")
The place decides (`earTestOpen`): on the page of a grade's first test every step is open; the later tests are closed rows with a lock in the
grade's list, and a tap opens the "Opening soon" words under the row (GA4 ear_locked "test Grade 3 2"). In the skill ladders a visitor still
has step 1 only, so Today, which asks a visitor only for a ladder's step 1, never meets a lock. One later test is open too: Grade 2, test 3, whose
only step is step 1 of Two notes together, free since p50. Mock exams stay closed. Students and the teacher: pictures equal before and
after (tests/same68.js). open.py's words on the Learn & Practise card say the same. Tests: first.js (nine grades, 400 random histories for
Today), run3.js (a visitor plays Grade 3's first test to its end), t50.js.

## p70: rests, one count-in, and what each part of the home is for (27 Dec, her 18:12)
- Rhythm reading: a rest is marked too: ✓ when it is kept quiet, ✗ when it is tapped ("Do not tap on a rest"); the number counts notes and rests.
  Before, a tap on a rest failed the rhythm but nothing showed which one. Two taps on one note: "One tap for each note".
- One count-in, not two (her 22 Dec "too short" was about one bar): a bar; in two-time four beats. Rhythm reading, the beat steps and the
  house's clap pads. The house's Echo keeps its own two bars.
- The home has three named parts: Every day (the app finds the level), For your exam (choose the grade), Choose for yourself. A grade's page says "Tap a
  test to practise it". No step, lock or record changed.
- p69 (first-test steps open in the skill ladders too) was tried and dropped: Rhythm would have been 6 of 7 free with one hole.
Tests: rest.js (right, on the rests, late on a rest, twice on a note; LV=1 3 7), house70.js (the count-in of six pads), t50.js (brought up to p62-p68).

## p71: sound on a silenced iPhone, and "Free in Grade 3, test 1" (28 Dec, her 14:40 "더 보완할건")
Safari mutes Web Audio while an iPhone is on silent unless the page calls itself playback (WebKit bugs 237322, 251532; Safari 16.4 on). The
ear training pages now do (`earPlayback`); drills.html does not, because playback also stops another app's music under the metronome. A sound
context "interrupted" by a call or a locked screen is started again. A closed step that is free on a grade's first test says so. Tested with a
stand-in for Safari's audio session (tests/loud.js), NOT on an iPhone.

## p72 (28 Dec): see README-p72.md

## p73: the home is one question (28 Dec, her 20:14 "질문으로 시작해서 버튼 누르게")
"What would you like to do?" and three buttons: Test my ear (the ear check; after it, Practise for today), Get ready for an exam (the next page asks
the grade), Choose for myself (Rhythm reading, All nine skills, the Sing and see trial). Each is its own page with a way back. The daily plan, the
locks and the records are unchanged. "Skip it" is gone: who does not want the test takes another button. Tests: home73.js, today73.js; older tests
need tests/lad-p73.txt in the helper.

## p74: See the exam first, a SAMPLE on Grade 3 (28 Dec, her 20:37-20:38 "보여주는 것만으로도 아이디어가 잡힐거란 말이야")
For a child who has never sat the exam and a teacher who does not know it. Each test plays as it goes in the room: the examiner's lane, then yours (a dot is
a clap, a bar is a sung note), the words you say, one line of text at a time; then "Watch test 2", "Try this test", "Now practise". Open to everyone,
the closed tests too. Every line follows the 2026 Manual of Syllabuses, section 21 (played twice; clap, then state; sing, then name). The four little
tunes are ours. Data: EAR_SHOWS, one entry a test; the other eight grades (30 tests) are data in the same form. tests/show.js.

## p75, p76 (28 Dec, her 20:53 to 21:00)
- p75: Choose for myself opens the nine skills at once, each with a few plain words; Rhythm reading and Sing and see (trial) are two rows under them. "Find my
  level" (the ear check) stays on the first screen after it has been taken.
- p76: the rhythms to choose from are hidden until "Show the rhythms" (the exam shows nothing). Every test says its kind: all 34 tests, their order and
  their kinds were checked against the 2026 Manual of Syllabuses, section 21; Grade 3 has four (Rhythm, Melody, Pitch, Pitch). The clap test is named in the exam's
  order, "Clap it back, then two or three?", on the ear pages; the rooms' own data (HB_ROOMS, which the level books read) keep the old name.
Tests: home75.js, hide.js; older tests need a click on [data-wp-show] first.

## p77 (28 Dec, her 21:27 and 21:29)
Interval questions are answered with intervals, written the short way: 2nd, 3rd, 4th, 5th, 8ve (before: bare numbers in one step, "octave" in the higher grades).
The same question everywhere: "Which interval is it?". Grades 4 to 6 keep major, minor and perfect, as the syllabus asks. tests/iv.js.
# p78 (28 Dec 2026): how it goes, before the first try; "?" on every question; see the exam on all nine grades

Her 28 Dec 21:35: a guide before practising, for people doing it for the first time, matched to what is asked; "the help button is good".

- `guides78.js`: 41 guides (EG), one a kind of task, and EAR_GUIDE_OF: which of the 53 steps each belongs to. Two lanes, "You hear" and "You do", one line of words at a time,
  with sound; the last line says how to answer in the app.
- The first time on a kind (nothing played, guide not seen; `pb_ear_guide_v1` on the device) the guide opens before the question: Watch, or "I know this, start".
- "?" at the top right of every question, in Today and in the ear check too. The question leaves the page while the guide is open and a new one comes back; nothing is marked.
  It takes the place of the small "i" there.
- "See the exam first" is on every grade page now (34 tests), from the same scenes in the examiner's words (2026 Manual, section 21), played twice except in Prelim.
- Also: the row under the position answer spells the chord as the keys do (F sharp major has A sharp, not B flat).

Tests: guide78.js (GUIDE=1; PART=exam for the grades), guide78-first.js, pos78.js; lad-p78.txt is the helper (it marks every guide as seen unless GUIDE=1).
Never checked: the sounds by ear, a real iPhone or iPad. Builder's checks only.

# p79 (28 Dec 2026): a mock exam does not ask again what it asked; 72 passages for the Prelim beat test

Her 23:37 "do the questions keep changing, exam practice too?", 23:38 "yes" to the two fixes.

- The mock exam (ear pages and house) draws with earFreshQ, the steps' own rule: what this device has asked in a test is not asked again until the others were.
  Measured (tests/fresh79.js), sittings before the first repeat: before 4 to 35, now 7 to 200; Prelim beat 11 to 71.
- Prelim beat test: six chord orders, blocks or bass and chords, two or three time, three speeds.
- Still thin, new music needed: Grade 8 lower part (6 phrases), Grade 8 memory (8), Grade 7 memory (10), cadences in Grades 6 to 8 (6, 9 and 12, each in six keys).
Not checked: the new chords by ear.

# p80 (28 Dec 2026): the ear check's result says where to start

Her 23:50, on the result page: "so I did the test, and where am I meant to start?"

- First on the page: "Start with two parts", why, which step, Start; then the next two. It is the same choice Start makes (earPick). Before, this was a list of the day's
  rounds, and nothing at all once the day's three were done.
- The map carries the same 1, 2, 3. "An ear for rhythm" is said only when every skill of that kind was right (it was said with Rhythm missed).
- A step passed in practice moves its point even when an easier step is open; "Next" on the skills page is the same choice too.
- The exam button says what it is for: "For an exam: start with Prelim".
Test: tests/start80.js (five results, visitor and student, WS=320 / 390 / 1280).

# p81 (29 Dec 2026): Find my level tells the level

Her 29 Dec 00:22: it is for people who do not know where they are, so the more it can tell them the better.

- `level81.js` takes the place of the ear check and its result. Questions follow the player (right: a higher grade next; wrong: a lower one), 14 at most, about 8 for a beginner.
  A skill that starts far above the player is not asked. A reload goes on where it was (one hour, this browser tab).
- The level is weighed over all answers with the chance of guessing. Simulated (tests/sim81.js, 400 players a grade, a model of a player, not real children): within one grade
  82 to 98 % from before Prelim to Grade 7, 71 % at Grade 8.
- The result: "You are about Grade 3" on a line from Prelim to Grade 8; how many right up to there and above; ahead and behind; what to start with, and Start; then all nine
  skills: how far, "You can ...", "Next: ...". "Not asked this time" where it was not. It fills with practice. The spider map (p64, p80) is gone: these bars say the same with grades.
- A visitor whose first step is closed is sent to their grade's first test, which is open.
- An older check (no v: 2) is not shown as a level: the day page offers Find my level again.
Tests: level81-ui.js (W, WHO=s/v, UI=no/rnd plays it; without UI five levels' results), sim81.js.

# p82 (29 Dec 2026): Find my level is no fourth card

Her 29 Dec 16:17: a button of another design, by itself; among the three it does not belong, it is mostly done once.
Under the three cards, set apart: "Not sure where you are? Find my level". With a level found: "My level: about Grade 3", which opens the result (Find my level again is there).
On a first visit it stays the dark first button: that is the one time it is needed. Tests: pill82.js, home82.js (home73 for the new home).

# p83 (29 Dec 2026, her 16:24 to 16:27)

1. Find my level / My level: filled dark coral ("white, so hard to see").
2. "Why is the start a little slow?": measured from the tap on Play to the first sound (tests/delay.js). All steps 0.01 to 0.2 s but four clap and beat steps, 1.6 to 2.5 s: the
   silent bar left when the clicks were taken out (24 Dec). rqRunS with quiet and no lead clicks now has no lead: 0.18 s. The page itself on her Mac, live: ready in 1.4 s.
3. A test's page has its grade's tests on top, 1 to 4, to go from one to another (she looked for Pitch on the Rhythm test's page). Red is only the step to do next, in both lists.
4. The guide opens by itself once, the very first time. After that a kind not seen yet has "New to this? See how it goes" over the question, and "?" is always there.
Tests: four83.js (GUIDE=1), delay.js (SK=beat,rhythm).
