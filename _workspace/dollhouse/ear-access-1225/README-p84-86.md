# p84, p85, p86 (29 Dec 2026, her 16:49 "fix what needs fixing" and 16:50 "raise it to where you would publish it yourself")

Order: p84, p85, p86 on the p83 source (md5 3ff228d4e2be), then precompile.

## p84: a grade's page says what to do next
"1 of 4 ready." and one big button, "Go on: Melody / Test 2, step 1 of 2", once a grade is begun. "See the exam first" is the dark button only before that. Red is only the next test's number.

## p85: after a wrong answer (all 53 steps played wrong and right)
- The question sounds again by itself, one second after a wrong answer, on every step (HearPick did it before; the steps with named answers were silent).
- The answers can be tapped to hear them and compare: the 7 interval steps, the three-sounds steps, the rhythm choices, triads (kind and position), cadences.
- One message, at the foot: "Not right. Tap the answers to compare." / "Not right. Listen once more." / "Not right this time." The page itself only says what it was, in navy.
- Notes are spelt by their key (D flat F A flat, not C sharp F G sharp): earSpell. Right keys are green, never coral.
- Interval answers are two short lines ("major" over "3rd"), four or five to a row, so the explanation stands above the foot at 390 x 664.
- The Grade 8 phrase to remember is two lines on a phone, cut at a bar line.
- Only on a round's page (`earFoot`): the mock exam and the level test keep their own words.

## p86: the pages around the questions, walked through as a newcomer
- Find my level: "I don't know" goes straight on (a second tap within half a second does nothing).
- Today's list: what each round is, with the reason in a word at the end of the row (not yet, new, 3 days ago).
- The level test has one name everywhere, "Find my level"; "the ear check" is gone from the screen.
- A step's grade is on its own line. On a 320 x 568 phone the foot's message is one line and the titles are smaller.

## Tests
wrong85.js (W, PART/OF, ONLY; every step answered wrong), grade84.js, tour.js (WHO=v/s; every page that is not a question, as pictures), house86.js (A=, B=: the house's ear rooms, English and
Korean, before and after), and the old ones: mock.js (nine grades), home82, today73, t50, first72, four83, level81, pill82, deep.js.

## Why (what research there is)
- Hearing the right answer again after an error is what the one controlled study at hand did (220 adults, intervals; mixed order beat blocked order, d = .34). Our rounds already mix the intervals.
- Short daily sessions with days between them: teachers' practice and general learning research; there is no randomised trial of ear-training teaching itself.
Not checked: real sound by ear, a real iPhone or iPad, a real child.

# p87 (29 Dec 2026, her 18:16 to 18:21), on p86 (md5 31c28d8ad4cb)

1. "Can I see this again later?" (the result page): My level on the home opens it any time; it moves with practice. New: each skill's level stands in Choose for myself too.
   Her own result was wrong: Grade 2 and 3 answers right, one Prelim slip, and "You are at the start". The weighing allowed for a slip in 3 % of answers and took the one highest point; now 8 % and
   the middle of what is likely, and the level shown is the middle of the skills met so far (the check, or practice since). A level found before is weighed again from its own answers.
   Simulated players (tests/sim87.js), within one grade: even players 85 to 88 %, players whose skills differ 76 to 80 %; no real child yet.
2. "Always show me what is next and what to work on": two lines under the cards, Next and Work on (or Then); after the three rounds, Tomorrow; Tomorrow on the last page too.
3. "Upright buttons, like the site's first page / like Learn": three cards side by side in the Learn card's own look (cream, double line, number in the corner); today's three notes turn red as rounds are done.
4. "Why does this not work?" (Sing and see): her Mac listens to "External Microphone", the headphone socket (seen in Chrome's device list; the microphone was not opened). The page now shows a bar that
   moves with the voice, says "I cannot hear you yet" after 3.5 s, names the microphone and lets another be chosen; quiet microphones are read (gain control on, floor 0.006 to 0.0015).
Tests: deck87.js (five states, four widths, the real Playfair), sing87.js (silence, then a quiet voice from another microphone), sim87.js; lad.js now loads the real title font.

# p88 (29 Dec 2026, her 18:50 "an option to put what I checked back to default?"), on p87 (md5 fd3b519d7f65)

Start over, a quiet line at the foot of My level, asked once more before it clears. Teacher or visitor: the level, the exam grade and every ear round in this browser (other drills stay). A student's own
link: the level only; the practice is saved with the link and would come back anyway. The cleared level leaves its date behind, so another device cannot bring the old one back; between two devices the later
level wins (before, the older could). Figures in the serif titles are lining (the "1" of Grade 1 looked like a small letter). One sentence no longer pushes the 320 px page sideways (p87's).
Test: over88.js.

# p89 (29 Dec 2026, her 22:22 yes to layout B), on p88 (md5 742185e80ae3)

The home's cards: on a phone Practise for today (or Find my level) is wide on top, the other two under it (before, three cards of 114 px); on a computer the three upright cards stay. "Next: Rhythm / 1 to go"
stands inside the card that starts it, so the lines under the cards are Work on (or Then, or Tomorrow) and My level. No numbers in the corners: they read as an order. Test: deck87.js (changed).

# p90 (30 Dec 2026, her 16:52 "what do these mean?"), on p89 (md5 fa8823922194)

The small words of the ear home: "Practising as Mina" is "Hello, Mina" (home only, in the middle); "Then: ..." is gone (the card says what is next, its page lists the three); "Work on" is "Needs practice";
"My level" is "My ear level" (it is not the piano grade). Her own Chrome holds the student link of "Test", so what she practises there is kept as Test's.

# p91 (30 Dec 2026, her 16:55 "a long note does not sustain, it is cut off"), on p90 (md5 fa3f47871378)

Rhythm reading: a tap sounded for 0.3 s whatever the note; now a caught tap rings to the end of the written note (a minim at 72: 1.55 s), the next tap ends it, a tap on nothing is short.
Every piano sound of the app (pianoNote): the files from F sharp 4 up die away far faster than a piano (G4 26 dB down after one second, C4 11 dB). A note longer than 0.45 s is now held up along a curve
measured from its own file, so that it fades like the files round middle C; at most 20 dB, never above its own start; notes of 0.45 s and less are unchanged. G4, a minim: 30 dB down at its end before, 13 now.
Test: hold91.js (12 pitches, 4 lengths, the real files rendered offline; four rhythms tapped). Measured, not heard by a person yet.
