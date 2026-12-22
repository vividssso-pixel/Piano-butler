# Listen: a shared list of found videos (her 22 Dec 2026, 23:00-23:14)

Why: the YouTube search behind Listen has one daily limit for the whole site (about 100 searches; it starts
again at midnight Pacific time, about 19:00 Sydney in summer). When it is used up, every Listen shows
"Watch on YouTube" until then. Measured 22 Dec 23:15 Sydney in her Chrome: one search answered (limit not out
at that moment). How often the limit runs out: not measured (Google Cloud console, or GA4 video_open how = none).

What changed (patch.py): lib/pb-video.js looks in (1) this browser's memory, (2) lib/pb-videos.json, (3) YouTube.
A list hit costs no search and works when the limit is out. A video YouTube finds is sent to GA4:
video_open {how: 'found', vq: the query in lower case (100 characters at most), vid: the video id}.

Filling the list (not automatic):
1. GA4 needs two event-scoped custom dimensions, `vq` and `vid` (as from_page, key, form, hands on 21 Dec).
   Reports hold them only from the day they are added.
2. Export video_open where how = found with vq and vid as a CSV; `python3 _workspace/listen-videos-1222/merge.py file.csv`
   from the repo root; commit lib/pb-videos.json. An entry already in the list is kept.
The list starts with one entry (the search of the 23:15 check). All pieces: about 4,500 queries; at 100 searches
a day shared with visitors, a full fill by searching alone would take weeks and leave visitors none, so the list
grows from what visitors find.

Not done: the pages' ?v= stamp (1221a) was not changed; the site's files are cached about 10 minutes.
Test: cloud Chromium, API mocked, G7 at 390 and 1280: list hit without a search (also with the limit out and by a
real click on the card), search + vq / vid, limit out button, list file missing: all OK.
