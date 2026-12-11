# Blank-paper single sheets (her 11 Dec 00:33, relayed in the Director's 01:07 fire note), HELD

(a) **Staff and keyboard paper**, the lead one: built 11 Dec (nightly run). The 12-week Practice Diary's own Draw it page
(grand staff, keyboard, grand staff, keyboard; her 00:31) on its own: head "STAFF AND KEYBOARD PAPER", kick "Free to print",
title "Staff and keyboard", one line ("Write notes on the grand staff, then find the same notes on the keyboard below it."),
and a foot with the sheet page's address (`printables/staff-and-keyboard-paper.html?from=pdf`, QR) and "© 2026 Piano Butler" (D22).

- `python3 make-blank.py ../book-v3/practice-diary-src-1211.html blank-a.html`
- `node r.js blank-a.html ../../printables/pdf/sheets/staff-and-keyboard-paper.pdf` (Chromium, A4, printBackground)
- pictures: `pdftoppm -r 110 … staff-and-keyboard-paper-page-1.jpg`, `-r 73.3 … staff-and-keyboard-paper.jpg` (as make-pictures.sh)

Checked: A4, one page, fonts embedded (Atkinson, Playfair, Figtree's zero), QR decodes to the address above, looked at as a picture.

Not done yet (held): its page `printables/staff-and-keyboard-paper.html` from the single-page template and its inventory entry
(the printables-doors pipeline had a window commit within 24 h: 133cf29 / 567cd54), and a hidden card on printables.html.
(b) large staves for young children and (c) plain grand-staff manuscript paper: after her look at (a), in the same look.

11 Dec 2026 (nightly run, after the 24 hours): its page `printables/staff-and-keyboard-paper.html` (noindex) by `python3 make-page.py <repo>`
(made from the weekly sheet's make-page.py, same template; every line read off the sheet), and a hidden card on printables.html
(`hidden data-held`, shown with `?preview=1`). No inventory.json entry: like the weekly sheet, it is not one of the 22 app sheets
(make-sheet-pdfs.js / make-pages.py would try to print it from the app). Checked: Chromium 390/1280, no errors, no sideways scroll,
one `download` per click.
