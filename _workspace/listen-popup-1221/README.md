# Listen opens a popup on every repertoire list page (21 Dec 2026, Library room window)

Her 17:54: "페이지에서 동영상 누르면 바로 팝업창으로 뜨게 해줘."

Measured first: 19 list pages (AMEB Prelim-G8, G8 preview, ABRSM Initial-G8) already had a popup (6a8fd99, May 2026),
found live on G7 at 17:55 working. It searches YouTube's Data API (shared daily limit, about 100 searches a day) and on
any failure silently opened a new tab. The 17 others (Trinity Initial-G8, ATCL/LTCL/FTCL, LRSM/FRSM, AMusA, LMusA,
CertP) had no popup: Listen was a link to YouTube's search page in a new tab.

Now: one shared `lib/pb-video.js` (`window.pbVideo.open(query, label)`), loaded by all 36 pages (`patch.py`, exact-once).
- The 19 hook pages hand the search to it (same query: surname + title + " piano"); their old code stays as the fallback.
- On the 17 link pages it catches the YouTube search link (not Ctrl/Cmd/Shift/middle clicks) and uses the link's own query.
- A found video is remembered in the browser (localStorage `pbv1:<query>`): a second Listen needs no search.
- A failed search keeps the popup open with "Watch on YouTube"; after an API error no more searches this visit.
- Esc, ✕ and a click outside close it; focus goes back to the button. GA4 `video_open` {page, how: saved|found|none}.
Checks: cloud Chromium, all 36 pages at 390 and 1280, the API mocked: found (iframe embed, title), failed (in-popup
button), second Listen (no new search), no new tab, no sideways scroll, no page errors: 144 of 144 OK.
Not checked: the live YouTube answer on the new pages (after her push), Safari, a real phone.
Not changed: index.html / home-preview.html search cards (their own popup code).
