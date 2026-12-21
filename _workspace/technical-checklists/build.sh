#!/bin/bash
# The ten technical work sheets (nine graded + the blank one) and their pages, the whole chain (21 Dec 2026, her 22:04-22:06).
#   bash build.sh <repo root> <work dir>
# Cloud workspace: Playwright (Chromium), PyMuPDF, qrcode, uharfbuzz, pypdf, pyzbar not needed; pdftoppm; Inter installed for the sheets' own
# fonts (they carry @font-face from the fingering chart source). FS=<folder with @fontsource/inter 5.3.2 inter-latin-<w>-normal.woff2>.
# Steps: sheets -> print.js (fit, one A4 page) -> the shared frame (sheet-frame-1215/frame.js) -> compose.py place
#        -> fix-viewer-band (weekly-sheet-1219) -> no-number (one-kit-1219) -> patch_fonts title (ref-polish-1221) -> set_titles (pdf-titles-1221)
#        -> pictures (as printables-doors/make-pictures.sh) -> pages -> check-rows.py. Then node check.js on a served copy.
set -e
R="$(cd "$1" && pwd)"; O="$2"; H="$(cd "$(dirname "$0")" && pwd)"; W="$R/_workspace"; FS="${FS:?FS=<folder with inter-latin-*-normal.woff2>}"
rm -rf "$O"; mkdir -p "$O/srv/fs"; cp "$FS"/inter-latin-*-normal.woff2 "$O/srv/fs/"
: > "$O/fonts.css"; for w in 400 500 600 700 800 900; do echo "@font-face{font-family:'Inter';font-style:normal;font-weight:$w;src:url(/fs/inter-latin-$w-normal.woff2) format('woff2')}" >> "$O/fonts.css"; done
# The title's font is NOT given to the frame: as on 15 Dec it prints in the fallback serif, and patch_fonts.py sets it in Playfair Display ExtraBold.
(cd "$O/srv" && exec python3 -m http.server 8766 >/dev/null 2>&1) & SRV=$!; trap 'kill $SRV 2>/dev/null' EXIT; sleep 1
python3 "$H/make-sheets.py" "$R" "$O"
node "$H/print.js" "$O" "$O/src-pdf"
python3 "$H/compose.py" specs "$O"
node "$W/sheet-frame-1215/frame.js" "$W/reference-sheets-1214/src/keys.html" "$O/specs.json" "$O/fonts.css" "$O/frames"
python3 "$H/compose.py" place "$O" "$O/frames"
mkdir -p "$O/fin" "$O/nn" "$O/final"; cp "$O"/new/technical-work-*.pdf "$O/fin/"
python3 "$W/weekly-sheet-1219/fix-viewer-band.py" "$O"/fin/*.pdf
python3 "$W/one-kit-1219/no-number.py" "$O/fin" "$O/nn"
for f in "$O"/nn/*.pdf; do python3 "$W/ref-polish-1221/patch_fonts.py" title "$f" "$O/final/$(basename "$f")"; done
cp "$O"/final/technical-work-*.pdf "$R/printables/pdf/sheets/"
python3 "$W/pdf-titles-1221/set_titles.py" "$R" --write | grep -v '^already' || true
for f in "$O"/final/technical-work-*.pdf; do n=$(basename "$f" .pdf); p=technical-work-checklist-${n#technical-work-}
  pdftoppm -r 110 -f 1 -l 1 -jpeg -jpegopt quality=82 -singlefile "$R/printables/pdf/sheets/$n.pdf" "$R/printables/img/sheets/$n-page-1"
  pdftoppm -r 73.3 -f 1 -l 1 -jpeg -jpegopt quality=85 -singlefile "$R/printables/pdf/sheets/$n.pdf" "$R/printables/img/sheets/$n"; done
python3 "$H/make-pages.py" "$R" "$O/made.json"
python3 "$H/check-rows.py" "$R"
