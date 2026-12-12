#!/bin/bash
# Studio F10 (Director's note 12 Dec 2026 21:55; her 21:35-21:37, 21:36, 21:53): invoices BY MONTH as the default,
# GST per student, "Sent" marked by hand (and Sent / Paid undoable). Built on F9 (the two-rate term invoice): if F9 is not
# in yet, this puts F9 in first, then F10, and commits teacher-dashboard.html alone (no push). Prepared and checked by the
# 12 Dec 22:05 run on a copy with made-up students; not applied by the run.
# Run: bash _workspace/studio/apply_f10.sh
set -e
cd "$(git rev-parse --show-toplevel)"
md5of() { (md5 -q "$1" 2>/dev/null) || md5sum "$1" | cut -d' ' -f1; }
eda=611771a9d12af28e2f214ab7156d258a; f9=c874baa27cb9e014762281169b1032c3; f10=0350b8b7477f8eeeb92e2c25375168d6
have=$(md5of teacher-dashboard.html)
tmp=$(mktemp); cp teacher-dashboard.html "$tmp"
if [ "$have" = "$eda" ]; then python3 _workspace/studio/patch_f9.py "$tmp" >/dev/null; withf9=" (and F9, the two-rate term invoice)";
elif [ "$have" = "$f9" ]; then withf9="";
else echo "teacher-dashboard.html is neither eda614d's nor eda614d + F9: stopped, nothing changed"; rm -f "$tmp"; exit 1; fi
python3 _workspace/studio/patch_f10.py "$tmp" >/dev/null
if [ "$(md5of "$tmp")" != "$f10" ]; then echo "the result differs from the tested file: stopped, nothing changed"; rm -f "$tmp"; exit 1; fi
cat "$tmp" > teacher-dashboard.html; rm -f "$tmp"
git add teacher-dashboard.html
git commit -q -F - <<MSG
Studio F10: invoices by month (her 12 Dec 21:36, 21:53), GST per student, Sent marked by hand${withf9}

- The invoice cards follow the month chosen in By month (the default): \$ rate x that month's lessons (4 or 5 a weekly student; only days inside her terms; public holidays, closed days and weeks skipped on the Schedule out; two slots at two rates one line each); total, invoice, text, number (YY-MM-NN) and Sent / Paid per student per month
- A By month | By term switch keeps the term view; month total line and CSV
- GST per student in Edit student: none (default) / included in the fee (amount / 11) / added on top (10%); the studio box only sets new students' default
- Opening Invoice, Text, Email or Copy text no longer marks Sent; Mark sent, Undo sent, Undo paid
- No database change (student.extra). Checked with made-up students only

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5AeBf95ZQ1QfN3ckvP
MSG
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s)"; done
git log -1 --format='%h %s' | cut -c1-100
