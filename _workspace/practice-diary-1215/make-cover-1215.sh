#!/bin/bash
# The diary page's top picture: the PDF's cover (p. 1) at 1240 px wide (sharp at 2x in the 471 px top column at 1280).
# Run from the repo root: bash _workspace/practice-diary-1215/make-cover-1215.sh
set -e
pdftoppm -r 150 -f 1 -l 1 -jpeg -jpegopt quality=88 printables/pdf/practice-diary.pdf /tmp/pd-cover
mv /tmp/pd-cover-01.jpg printables/img/practice-diary-cover-1240.jpg
echo ok
