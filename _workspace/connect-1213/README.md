# Connecting everything to the check before the first lesson (preparation, 13 Dec 2026)

Her words 13 Dec 2026 21:04-21:08 (record: claude/director-queue-2026-12-12-evening.md, "a check before the first
lesson"; 21:08 "이거 염두에 두고 다 연결할 수 있도록 준비해줘"). Preparation only: no product file was changed.

| File | What |
|---|---|
| `inventory.md` | Every existing piece per area, read from the files: drills and levels, the placement, diagnose.html, recommend.html, Learn, books and sheets, repertoire lists, Level 0 material; public / held / app; presets |
| `connection-map.md` | The one map: area → how it is checked (drill · level) → result wording → way forward, for the balance check and the first lesson preview, with the rules |
| `connection-map.json` | The same data for later builds (the check, the dashboard card, Learn, the end-of-term re-check) |
| `make-map.py` | Writes both from one source and stops if a drill level does not exist |
| `drills-inventory.json`, `make-drills-inventory.js` | The 177 drills and their levels as today's drills.html has them (re-make after a drills change: put drills.html, drills.app.js and the data_*.js beside the script, `node make-drills-inventory.js`) |
| `gaps.md` | What is missing, with sizes and what needs her |
| `first-build.md` | The first build for her studio (Term 1 2027 enquiries), screens in words, the result page's wording, order of work, questions |

Privacy: no student names, times or fees; the wording examples use [first name].
