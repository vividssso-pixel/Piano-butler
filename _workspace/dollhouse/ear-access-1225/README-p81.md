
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
