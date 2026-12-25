# Review of p48 (build L51): note-names level 6, "The five Cs"

Fresh reviewer, 25 Dec 2026; nothing changed. Headless Chromium, 320 to 1280 px, both languages, both modes, touch, mouse and keyboard; the generator for 20,000 rounds. Scripts `/root/t/rv48/`, pictures `/tmp/rv48-*.png`. No page errors. **Not checked:** sound (none played), a real phone, the game font (it cannot load here; its letter widths were imitated).

## Clear problems
1. **All widths, both languages: every name can be found by counting, and the count is false at a piano.** The five Cs never move: Low C is the 1st C, Middle C the 3rd; on p. 24 and a piano they are the 2nd and 4th. Nothing shows more Cs exist: the pale ends hold 4 and 3 white keys, no C, and read as "the piano stops here", so the leftmost C passes for Lowest C. "Find Middle C first" and the TRAP are never tested. Fix: all 88 keys as on p. 24, eight dots, the outer three Cs pale with no button; on phones fan the five buttons out below.
2. **The names, the thing taught, are the smallest words on screen:** 11 px English, 10 px Korean (낮은음자리표 and 높은음자리표 differ by one syllable), 8 px in game mode, also on an iPad (768) with 100 px of room each. After a right answer they stay 2 s. Fix: 14 to 15 px from 600 px up, 12 to 13 on phones, the long Korean names on two lines.
3. **320 to 344 px.** At 320 the buttons are ovals, 43.7 x 48 px, 4 px apart. The octave question takes three lines, so keyboard and buttons sit 24 px lower than in a name question (344: "higher" only). "Middle C" breaks as Middle / C; Korean breaks inside the word: 낮은음자리 / 표 도. Game mode at 320 (imitated font): the names touch, "Bass CMiddleTrebleHigh C". Fix: under 350 px use the card's full width and the shorter sentence (Her call 2); break after "Middle" and "낮은음자리표".
4. **Octave question, answered: two or three reds, and the red name is on the wrong C.** The start C's name is red (to the eye, the red of "Not quite"), even beside the green one after a right answer; the tapped C keeps a navy name and a thin red outline, weaker than the solid red start (for Tab users the focus outline is red too). Start and correct fills are almost equally light (1.15 : 1): hard for colour-blind children. Fix: start name navy; ✕ on the tapped button, ✓ on the right one.
5. **Shared round code (levels 4 and 5 do it too):** after a right answer the next question comes by itself with a live "Next →" still under it; pressing it swaps the unanswered question, uncounted.

## Her call
1. Ask "two octaves" too (the spoken lesson does). Now the answer is always the neighbour; from Low C or High C only one exists. Recommend two of the five.
2. Recommend "Tap the C one octave above (below) the red C": no "than", no second "one", no pull from "higher" to High C; it matches the lesson's "above Middle C" and Korean 위 / 아래.
3. Every C's dot is the red of "the red one". Recommend navy dots in the octave question.
4. Recommend: the Cs still play after the answer, and the red C, then the right C, sound when it shows, so an octave is heard. Now the buttons lock.
5. Korean is correct; plainer: 오른쪽으로 다음 도 → 바로 오른쪽 도; 한가운데에 → 건반 한가운데에.

## Viewer's eye
- A child taps the picture first. The C keys answer but are 9 px wide on a phone: let the strip above each button count.
- The red C shows nothing when tapped or clicked, it only sounds. Give the buttons a pressed look.
- At 390 the wrong line leaves "right" alone on a second line, touching Next. Balance it.
- Every level here starts its card about 370 px down: at 375 x 553 the buttons begin at the bottom edge; Next is off screen at 390 x 664 and 1280 x 720.

## Checked and fine
- Names, order and feedback lines agree with p. 24 and the spoken lesson; British terms; no exam board; Korean particles, spacing and names right.
- Each round asks every C once and five different octave moves; none impossible, none twice running, never five one way.
- No leak through the address, labels, colours, hover or order. The red C never counts.
- From 360 px: buttons 48 px, 7.5 px or more apart. No sideways scroll. Nothing above the feedback line moves when the answer appears.
- Green only for correct; "red", never "coral"; wrong answers plain, with the right answer; dark game panel and end screen read well.

## Second pass (L54)
Ran 320, 390, 1280 (English) and 320, 390 (Korean) in lesson mode, game mode at 390, one look at 768. No page errors. Not checked: sound, the pressed look, game mode at 320.

Earlier problems:
1. Picture: **fixed.** All 88 keys, eight dots, the outer three pale; from 768 every button sits under its own C.
2. Names: **half.** 13 px English, 12 px Korean (12 px at 320). Still 13 px at 768 and 1280: the 15 px step never applies, the picture is only 526 px wide. Game mode still 8 px.
3. 320 px: **fixed but one.** Round 44 px buttons, 6.5 px apart; the keyboard stays put, both languages; Korean names whole (three rows). "Middle / C" is still the only two-line name.
4. Reds: **fixed.** ✕ and ✓, start name navy, dots navy, focus outline navy.
5. Next: **fixed** at 320, 390, 1280.

New, most serious first:
1. **Game mode: the joining lines are navy on the navy panel, so invisible** before the answer. On a phone nothing ties a button to its C. Fix: light lines on the dark panel.
2. **Phones: buttons sit under the wrong dots.** Two of five at 390, three at 320, are nearer another C's dot than their own: at 390 the Treble C button is 10 px from High C's dot and the High C button 8 px from the pale Very High C dot; at 320 the Low C button is 10 px from the pale Lowest C dot. The lines are thin, pale and nearly flat; the only upright one is Bass C's. Fix: centre the row on Middle C (its line upright, the fan even), buttons 15 px lower, lines 2 px solid.

## After the second pass: what the builder did (L56, app v=fef419d710)
- Names: 15 px (Korean 14) once the picture is 480 px wide (768 and 1280 screens); 9 px in game mode. On a narrow screen every English name is two lines (Low / C … High / C); Korean and the game's names are one line each, every second name a line lower.
- Game mode: the joining lines are light on the dark panel.
- Phones: the row is centred on Middle C; buttons 44 px, 4 px apart, 30 px under the keys; lines 2 px solid, from each C's dot. Measured: at 390 a button is 0 to 11 px from its own C and 32 px or more from any other dot; at 320 a pale dot would be nearer to the outer buttons than their own C, so the outer three Cs have no dot at that width.
- Checked again by the builder only (t49 at 320, 390, 768, 1280 in English and Korean; g49 game mode, the Learn page's frame at 358 and 288, the other levels; nx50 the round code in four drills). No third pass by the reviewer.
- Not done: two-octave questions (her call); the card's place on the page (every level); the game's 1.2 s after a miss.
