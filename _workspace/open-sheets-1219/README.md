# Opening the reference sheets one by one (her 19 Dec 17:03-17:06)

PREPARED, NOT applied. Her step: `bash _workspace/open-sheets-1219/apply.sh`, then push.

- Default: the three she said OK to: The staff and the clefs; Notes, rests and rhythm; Time signatures.
- Next ones, after her OK: the same script with the page's name, e.g. `apply.sh ornaments-chart`. It takes several names.
- It removes the page's noindex line, shows its card on printables.html (the group "Reading music" and its button appear with it), adds it to sitemap.xml.
- "More single pages": a link to a sheet still held is hidden in an open page and comes back when that sheet opens.
- It works on exact texts and checks them all before it writes, so it can run before or after `scales-cards-1219/apply.sh`. It stops while a page has uncommitted changes.
- After opening, a re-run of make-pages.py would hold a page again: run this script after it.
- Tried on a scratch git copy: one commit; second run "Already applied."; a fourth sheet; an uncommitted change stops it.
- t-open.js at 320 / 390 / 1280: no noindex, no visible link to a held page, no sideways scroll, no page errors, 13 cards on the shelf: ALL OK.
- Not checked: Safari, a real phone. Not done: the free-sheet bands on the repertoire lists (`list-bands-1210/make-bands.py . --write`), a step of its own.
