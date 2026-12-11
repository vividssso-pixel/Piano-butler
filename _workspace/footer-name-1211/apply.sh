#!/bin/bash
echo "cancelled by D22, 11 Dec 2026: the site footer stays '© 2026 Piano Butler'. Do not run."; exit 1
# Run from anywhere: bash "_workspace/footer-name-1211/apply.sh". Writes the footer line with her name, shows the word diff, commits only those files.
set -e
cd "$(dirname "$0")/../.."
python3 _workspace/footer-name-1211/apply.py . --go
git diff --word-diff=porcelain --stat
FILES=$(git diff --name-only -- '*.html' _workspace/printables-doors/make-pages.py)
git add $FILES
git commit -m "Footer line carries her name on every page that has it: © 2026 Clara Sohyun Park · Piano Butler (D21, her 10 Dec 23:58, 11 Dec 00:00); one line per page"
echo "Done. Push when ready: git push"
