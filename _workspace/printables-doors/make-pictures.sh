#!/bin/bash
# Page pictures for the item pages and the shelf, from the PDFs: bash make-pictures.sh <pdf dir> <img dir>   (needs pdftoppm, python3)
PDF="$1"; IMG="$2"; mkdir -p "$IMG"; HERE="$(cd "$(dirname "$0")" && pwd)"
python3 - "$HERE/inventory.json" <<'P' | while read slug page; do
import json,sys
for s in json.load(open(sys.argv[1]))['singles']: print(s['slug'],s['page'])
P
  n=$(pdfinfo "$PDF/$slug.pdf" | awk '/^Pages/{print $2}')
  for i in $(seq 1 $n); do pdftoppm -r 110 -f $i -l $i -jpeg -jpegopt quality=82 -singlefile "$PDF/$slug.pdf" "$IMG/$page-page-$i" 2>/dev/null; done
  pdftoppm -r 73.3 -f 1 -l 1 -jpeg -jpegopt quality=85 -singlefile "$PDF/$slug.pdf" "$IMG/$slug" 2>/dev/null
done
