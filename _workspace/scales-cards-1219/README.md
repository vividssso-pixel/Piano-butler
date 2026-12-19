# The two Scales cards on two lines (her 19 Dec 16:43; item 8 of claude/director-queue-2026-12-18.md)

PREPARED, NOT applied: printables.html and printables/scales.html are open pages. Her step: `bash _workspace/scales-cards-1219/apply.sh`, then push.

- "Five fingers · chromatic" / "all 12 majors"; "Natural · harmonic · melodic" / "all 12 minors". On scales.html the page count stays on line 2.
- Three pages: printables.html, printables/scales.html, printables-groups-preview.html.
- No generator writes this text: it stands in printables.html by hand, and make-groups.py keeps every card line as it is there.
- patch.py replaces the card text (found exactly once, or it stops), not a whole file with an md5 guard, because another run is
  still editing printables.html for the reference sheets. apply.sh stops while one of the pages has uncommitted changes.
- t.js (cloud Chromium, the site's fonts from @fontsource): the three pages at 320 / 390 / 412 / 1280: two lines on each card, no other element moves,
  no sideways scroll, no page errors: ALL OK. apply.sh tried on a scratch git copy: one commit, second run "Already applied.", a dirty page stops it.
- Not checked: Safari, a real phone.
