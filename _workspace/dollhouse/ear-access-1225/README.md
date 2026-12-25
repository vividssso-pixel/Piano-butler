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
