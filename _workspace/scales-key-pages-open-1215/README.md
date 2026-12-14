# Opening the 28 Scales key pages (Experiment 1), prepared 15 Dec 2026

Director's note 15 Dec 10:07, which relays her "2. 좋아 공개" (10:03-10:07). This nightly run's own rules say a run never makes anything public, and her yes reached it only inside a fire note. So the run prepared and checked everything, and opening stays one command for her:

    bash _workspace/scales-key-pages-open-1215/apply.sh     # then: git push

The kit changes nothing until she runs it. It stops, having changed nothing, unless the 28 key pages, printables/scales.html and sitemap.xml are exactly the files it was made for (`md5-before.txt`) and are clean. It then copies the 30 files from `out/`, checks them against `md5-open.txt` and commits those 30 alone. A second run stops ("already applied").

## What opens
- **The 28 pages** `printables/scale-*.html`: 12 majors and 12 minors, plus the four enharmonic twins (F♯ / C♯ major, D♯ / A♯ minor).
  - Built by the generator `_workspace/scales-key-pages-1213/make-key-pages.py` with `PB_KEY_PAGES_OPEN=1`, never by hand.
  - Robots: `index, follow`.
  - Canonical: each page points to itself (as before).
  - Title, one per key:
    - `D Major Scale on Piano: Notes and Fingering | Piano Butler`
    - with the accidental spelled out: `F♯ Major Scale (F Sharp) on Piano: …`
    - 58-69 characters.
  - Description, one per key:
    - major keys name the notes and the key signature;
    - minor keys name the three forms and the key signature;
    - 157-204 characters.
  - Unique: no two titles or descriptions are the same.
  - The GA4 events lose `held: true` by themselves, because they read the robots line.
  - Without the variable, the generator still writes the HELD pages byte for byte (checked on all 28).
- **printables/scales.html**: a new "One page per key" section between the books and "Inside".
  - Major keys in circle order: C G D A E B F♯/G♭ C♯/D♭ A♭ E♭ B♭ F.
  - Minor keys: A E B F♯ C♯ G♯ D♯/E♭ A♯/B♭ F C G D.
  - 6 / 4 / 3 columns (desktop / phone / under 360 px).
  - Each link also carries " major" / " minor" for screen readers.
  - Made by `patch_scales.py` (exact-once replacements).
- **sitemap.xml**: the 28 addresses, lastmod 2026-12-15 (`patch_sitemap.py`; it parses the result as XML). The sitemap goes from 53 to 81 URLs, all unique.
- **Nothing else changes.** The three reference sheets, Learn and the Chords PDF stay held.

## Checked (cloud Chromium; a static server on the open files)
- **`check-key-pages-28.js`** on all 28 pages at 320 / 360 / 412 / 1280: 28/28 ok.
  - No sideways scroll.
  - Notes on one line.
  - Keyboard inside the screen.
  - The tabs, the #hash, print and no-script.
  - The keys light in order.
  - Stop clears.
- **`t-open.js`** on all 28 pages at 412 and 1280:
  - robots `index, follow` and the self canonical;
  - no page errors and no sideways scroll;
  - "▶ Write it on the staff" shows the staff;
  - "▶ Up and down" lights the keys and sends `scale_play` without `held`.
- **`t-open.js`** on scales.html at 320 / 412 / 1280:
  - 28 key links;
  - no cell overflowing;
  - no sideways scroll and no errors.
- **Every same-site link** on the 29 pages resolves.
  - The two book PDFs were not in the test copy; they are in the repo.
- **apply.sh**, tried on a scratch git copy: one commit of the 30 files; a second run stops.

## After her push
- In Search Console, she can ask Google to index printables/scales.html with URL Inspection, then "Request indexing". The sitemap already lists the 28 pages.
- In GA4, she can add the event-scope custom dimensions key, form and hands.
