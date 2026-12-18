# Note Writer rebuild: plan 2 of claude/director-queue-2026-12-18.md (19 Dec 2026)

The plan is the project doc `claude/plan-note-writer-2026-12-19.md`. This folder holds only the sketch behind it.

- `sketch.py`: two sample pages (an interval page; a new line to read and play), drawn with the Note Writer's own `gen.py`
  (`_workspace/note-writer/`, untracked). Run in a folder with `node_modules/@fontsource` (see that folder's README):
  `NW=<folder of gen.py> python3 sketch.py`, then `node r.js` (edit its path) prints `sketch.pdf`.
- The script prints the answers; it counts the 4ths from the notes, and asserts that every bar adds up to three beats.
- No book, shelf or site file was changed.
