# Music books room: handover (5 Dec 2026)

From today this room is merged into the **Library**. **Music Box** goes to the **Dollhouse**.

This file says, book by book, what is done, what is in progress, what is not committed, what waits for Sohyun, and what comes next.

Before you build anything, also read:
- `_workspace/feedback-inbox.md` (the open Workbook items are there)
- CLAUDE.md
- In the Project: `claude/decision-plain-books-2026-11-28.md` (each book does one job) and `claude/practice-diary-2026-12-01.md`

Every commit of this room is on GitHub. The newest is `4ab87e9`. This handover and the two level-assemble files are committed with it today; that last commit is not pushed yet.

Most finished PDFs live in `Claude outputs/` (the shelf, the January set), which is not tracked by git. They are the deliverables. The scripts that make them are in `_workspace/`.

---

## Practice Diary (A4 and the mini A5)

### Done
- **Copyright line** now reads `© 2026 Piano Butler.` (`cf8e931`). Changed in:
  - the A4 diary, the mini (A5, booklet, spreads) and every copy of them;
  - the landing page `printables/practice-diary.html`;
  - the sources `_workspace/book-v3/diary.py` and `practice-diary-src-1201.html`.
- **The 12-week A4 cover** says "Twelve weeks of lessons and practice: …" (her 5 Dec: show how many weeks).
- **Two new diaries** (`7f445fb`), built by `_workspace/book-v3/diary-line.py` in the Handbook front-matter look:
  - **This week:** one A4 sheet. The teacher writes the week's list at the lesson; the student ticks it at home.
  - **Year Diary:** 31 pages, undated. A month on two facing pages, a year-at-a-glance grid, my pieces, a look back.
- **Booklet files** (A4, two pages a side, fold and staple; `_workspace/book-v3/diary-booklet.py`) for:
  - the 12-week diary (8 sheets);
  - the Year Diary (8 sheets);
  - the mini (already existed).
- **Covers:** she looked at many cover sets (big number, staff, chess, keys, Piano/Practice Diary on white) and decided to keep **the original Handbook-style covers** (her 5 Dec 14:19: "this goes better with the Handbook and Workbook").
  - The last trial, "Practice Diary" with a big coral number centred on a staff, is saved for another use: `_workspace/book-v3/diary-cover.py` (`4ab87e9`).
- **Files on the shelf** (`Claude outputs/Books - latest/7 Practice diary/`):
  - `practice-diary.pdf` (12 weeks)
  - `Practice Diary 12 weeks (print as booklet on A4).pdf`
  - `Year Diary (A4).pdf` and `Year Diary (print as booklet on A4).pdf`
  - `Practice diary - one week (A4).pdf`
  - The mini files are at the top of `Books - latest/`.
  - **Copies for the site:** `printables/pdf/` holds the 12-week diary and the mini (A5, booklet). `books/practice-diary.pdf` is the same 12-week diary.

### Waiting for Sohyun
She proposed the line-up below on 5 Dec ("독학용도": the 6-month and year diaries are for self-learners). She has **not yet said yes** to the whole plan.

| Diary | Who it is for | Price idea |
|---|---|---|
| **1 week set** | Anyone: one A4 sheet, the week's sheet on the front and a draw page (staves + keyboard) on the back | Free |
| **12 weeks** | A term of lessons with a teacher | Paid |
| **6 months** | Self-study, undated, a month on two pages | Paid |
| **1 year** | Self-study, undated, a month on two pages | Paid |

1. **The line-up:** yes or no to the table above.
2. **Month or week:** do the 6-month and year diaries go a month on two pages (recommended: weekly would be over 100 pages) or a week on two pages?
3. **The mini (children, A5):** keep it free, sell it, or drop it? Not in her list.
4. **The 88 idea for the mini:** a child colours one key per practice day until all 88 keys are done. That would mean redrawing the keys page. Or keep 12 keys for 12 weeks.
5. **Price and marketplace (her call):** she suggested $1 to $2 each. Advice already given: a marketplace's fixed fee per sale eats most of $1, so $2 to $3 each, or a bundle of the three for about $5, is better. Check the real fees when she picks a marketplace.

### Next (once she says yes)
- **1 week set:** add the draw page (staves + keyboard, like the 12-week diary's right-hand page) as page 2 of the sheet.
- **6 months:** build it from `diary-line.py`, the year diary's month layout with 6 months.
- **Self-study pages** for the 6-month and year diaries:
  - how to plan a practice session (an example 20 minutes);
  - a monthly self-check (Not yet / Nearly / Got it);
  - the steps for learning a new piece;
  - a monthly recording log.
- **Value pages** for every paid diary, taken from the drills Reference tables (`?book=reference`, 15 A4 pages):
  - 12 weeks: note values, keys and the circle of fifths, speed and dynamic words, signs;
  - 6 months: those, plus intervals, chords, time signatures;
  - 1 year: all the tables.
  - Check every fact against the AMEB 2026 PDF.
- **Checks before calling a PDF done:** run `pdffonts` on every PDF (the circle of fifths fell back to a substitute font on 4 Dec), and look at every page as a picture.
- **Sale files** go in `Claude outputs/Sale files/`. `listings.md` there still says "Author: Piano Butler (Clara Music Pty Ltd)"; asked her whether to change it to Piano Butler only, no answer yet.
- **Printables list** (`printables.html`): held since 17 Nov by her decision. Open it only when she says so. When it opens, add the Practice Diary card and tell the Library so Learn's Print menu can point to the list.

---

## The books shelf (`Claude outputs/Books - latest/index.html`, not tracked by git)

### Done today
- **Covers:** back to the plain book covers. The card covers and the illustrated covers were rejected; backups are `index.html.bak-cards` and `.bak-art`.
- **Shelves:** the top books sit on four labelled shelves: For print / Songs and drills / On screen / Put away.
- **January print set:** its cover is coral.
- **Diary tile:** the label reads "Practice" (was "Free").
- **Diary section:** four cards (This week, 12 weeks, Year, Mini). Each card shows its cover, with A4 / A5 / Booklet buttons. The mini's cover opens the spreads.
- **Backups:** every step is kept as `index.html.bak-*` beside the page.

### Waiting for Sohyun (previews only, NOT applied)
1. **Centre the cover text** like the diary covers. Order: THE PIANO BUTLER, bow tie, kind, title, short coral rule, line. Preview: `/mnt/user-data/outputs/shelf-covers-centred.png`.
2. **One family, coloured by job**, her latest colours:

| Colour | Books |
|---|---|
| Navy | Handbook |
| Coral | Workbook (and Note Writer?) |
| Cream | Scales & Chords, Music Box |
| White | Diary |

   - The six would sit on one shelf with a small colour legend. Preview: `shelf-one-family-2.png`.
   - When applying, also fix:
     - the pink "TECHNIQUE" label on Scales & Chords (make it coral);
     - January: give it a look of its own, so it no longer matches the white diary.
   - She also asked how to group the shelf; the proposal was Read / Write / Play / Keep track.

   **The CSS used for the previews**, to re-apply:

   Centring:
   ```
   .cv .fr{align-items:center;justify-content:center;text-align:center;padding:10% 8%}
   .cv .fr .bw{order:1;margin:9% 0 3%}
   .cv .fr .ki{order:2;margin-top:0}
   .cv .fr .ti{order:3;white-space:normal}
   .cv .fr .dv{order:4;width:16%;height:0;border:0;border-top:2px solid #e4572e;margin:7% auto}
   .cv .fr .bl{order:5;min-height:0;font-size:4.6cqw}
   ```

   Colours: one class per colour on `.cv` (`u-read` navy, `u-track` coral, `u-write` cream, `u-play` white), with the frame and text colours of the matching existing `.cv.hb` / `.cv.wb` / `.cv.mbx`. Also add `.bw svg path{stroke:currentColor}`, so the bow tie shows on every colour.

### Leave alone
- The Learn and Ear training tiles belong to the Library and the Dollhouse.
- Another window also edited the page today: the Scales and Chords tile ("Scales and Chords, and more") and the Music Box tile. Re-stage the page before editing it.

---

## Workbook

### Done (4 Dec)
- **Source:** the Workbook was fixed at the source and rebuilt to follow the Handbook on all 144 pages (67 fixes, 59 pages changed). The source and scripts are in `_workspace/wb-jan-src-1204.tgz`. **Always rebuild from this tgz**, or the fixes are lost.
- **Shelf PDFs:** all 91 PDFs in `Books - latest/2 Workbook/` were replaced.

### Open (in `_workspace/feedback-inbox.md`)
- Pages with a large empty area: 29, 37, 86, 90, 108.
- p. 43 uses 2/4 before Handbook p. 48 shows it: explain it in the how-line, or add 2/4 to the Handbook page.
- Staves still small: pp. 58, 114, 23, 25, 76, 79, 73, 86.
- Word choices waiting: mezzo-forte "half loud" or "quite loud"; "tail" or "flag".
- Story-question boxes not printed anywhere.
- The six warm-ups on p. 6 are not shown on paper.
- Answer-table order.

## Handbook
- **Done:** the Beginner room order changed (her 4 Dec "추천대로": the beat, then notes, rests, bar lines). Prelim road signs now come before repeats, Grade 1 tones and semitones before sharps, Grade 2 triplets before upbeats. These match `HB_GRADE_FLOORS` in drills (`defcbb7`, `97dbebf`).
- **Open:** the Workbook items above that need a Handbook line (2/4, the accent sign `>`, the dotted minim at Beginner).

## January print set (`Claude outputs/Print - January/`)
- **Done:** for each level (Beginner, Prelim, Grade 1, Grade 2):
  - a student bundle (Handbook and Workbook pages in room order, the latest Workbook);
  - a teacher bundle with only the answer pages that bundle needs.
- **Done:** placement test (EN and KO), print test page, start guide.
- **Scripts:** `_workspace/level-assemble/` (`bundle2.py`, `post.py`, `start-guide.html`, `hbrooms.json`, `hbfloors.json`). Two small edits there are committed with this handover.
- **Waiting for Sohyun:** listen on the iPad (12 Dec), final OK (27 Dec), print test (3 to 4 Jan), last push 5 Jan.
- **Next:** Week 4 final check of all bundles, page by page. Then tick `_workspace/plan-january.md` and update the Decision board.

## Level books
- **Done:** set aside in `Claude outputs/Level books (after January, not in the bundles)/` (her choice: drop them from the bundles; everything follows the Handbook).
- **Next:** polish after January.

## Music Box → now the Dollhouse
- **This room:** touched only its shelf tile. The proposal is cream in the one-family colours, and the small bar picture would be dropped from its cover if the family design is applied.
- **The books themselves** (Music Box 4 and 5, `eb47650`, `f1e2165`) were made in another window. Ask the Dollhouse.

## Note Writer, Scales and Chords
- Shelf tile only in this room (colours above). No content changes here.

## Not committed (on purpose)
- **Everything under `Claude outputs/`:** PDFs, shelf page, thumbs, previews. That folder is not tracked.
- **Cover previews in the cloud workspace:** `diary-cover-*.png`, `shelf-*.png`, `practice-diary-*.png`. They stay in the chat; there is no need to keep them.
- **A folder of ~430 MB, "shelf-upload":** deleting it was asked about but **not approved**. Do not delete it without her clear "지워". It is no longer at `Claude outputs/shelf-upload`; find it before asking.

## Not books
- She asked this room for a one-off invoice: `Invoice - Ian 2026.pdf` (Numbers layout, website www.claramusic.com.au). It was sent in the chat only and is not saved in the folder. Open questions to her: the invoice number (H00061226 was a guess) and whether "Wei Hsuan Ho" is still the right name.
