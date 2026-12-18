# Mr Bach visits, rewritten: one goal, with a moving picture (18 Dec 2026, HELD)

Why: claude/decision-scene-goal-rule-2026-12-16.md (her 16 Dec 14:59-16:13) and Director queue 16 Dec, run 5. Page: `learn/characters-preview.html` (noindex, nofollow; not linked; not in the sitemap). Clip: `learn/characters/mr-bach-visits.mp3` (70.5 s; replaces the 55 s clip of 15 Dec, which stays in git, b325b85).

**Goal of the scene: Bach wanted the keyboard to sing.** Path: knock, Mr Bach and his book, "What did you want your pieces to teach us?", his own words ("Above all, to arrive at a singing style of playing", 1723), the keys sing like a voice, bar 1 of Invention No. 1, how (hold each note until the next one begins; let go too soon and the singer has hiccups), each hand sings the tune, "Make it sing." Gone: the job title, the ice cream, his son's book, trills. The one joke (hiccups) is on the goal. "Clara" is never said.

Facts: `../characters-1215/SOURCES.md` J1 (name, from his signature) and J2 (the words in his voice are the end of the sentence used before). Notes: `../period-styles/bars/bar1.ly`; the ornament on B is left out; the clip stops on the first note of bar 2, held longer than printed. "Hold each note" is today's playing advice, said by the Butler, not by Bach.

Files: `turns.py` (the gap table of rule 7: USE IT IN EVERY NEW VOICE SCRIPT; lines trimmed, so the written gap is the heard gap; one loudness; `measure()` reads the gaps back from the sound) · `build_clip.py` · `word_times.py` (PocketSphinx) · `scene.js` (14 scenes; times are written in it, so if a line is re-voiced, move them) · `make-page.py` · `t-scene.js`.
Build: put audio.py (book-v3) and turns.py in one folder; `build_clip.py <folder> <mp3> <clip.json>`, `word_times.py <clip.wav> <clip.json>`, then `make-page.py mr-bach-visits.json ../characters-1215/draw-bach.svg ../characters-1215/draw-harpsichord.svg <page> <md5 8 of the mp3>`.

Also on the page: source codes such as [J1] no longer shown; "a made-up question" for the Examiner's source; "That silence is the running joke" out (the ice-cream silence is gone).

Checked: measured gaps 0.29-0.66 s between speakers (0.91 s after Mr Bach's tune, while it rings); Chromium 320 / 412 / 1280: no sideways scroll, no errors, every shape inside the picture; real playback at 412, 279 samples: the right line and scene each time. A fresh reviewer said the goal back from the lines alone; no blocker; its points on timing, wording and label sizes applied. NOT checked: anyone's ear (the reviewer cannot hear), Safari, a real phone.

For the Director: 70 s against "about 40" asked on 15 Dec (the demonstrations need it; rec. keep). Baroque 1 has not had the same one-goal check yet: it belongs to the re-voicing sweep (pronunciation part 2).
