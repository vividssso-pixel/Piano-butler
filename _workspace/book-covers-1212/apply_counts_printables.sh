#!/bin/bash
# printables.html: the two Scales cards' page counts after the flat cream covers (Director's note 12 Dec 22:04).
# Waits for printables.html's 24-hour window (77527ff, free after 13 Dec 14:37 Sydney), or she runs it. Stops unless the old text is there once.
set -e
cd "$(dirname "$0")/../.."
python3 - <<'P'
import pathlib
p=pathlib.Path('printables.html'); s=p.read_text()
for a,b in [('Major · 15 pages, both hands','Major · 17 pages, both hands'),('Minor · 23 pages, both hands','Minor · 25 pages, both hands')]:
    assert s.count(a)==1, 'STOP: '+a+' not found once'
    s=s.replace(a,b)
p.write_text(s); print('printables.html: 17 and 25 pages')
P
git add printables.html
git commit -q -m "Books & Sheets: the Scales cards say 17 and 25 pages (the PDFs gained flat cream covers)" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LX8H5CL7HQVb5NvzDkPMwZ"
for f in .git/*.lock; do [ -f "$f" ] && mv "$f" ".git/stale-$(basename $f)-$(date +%s%N)"; done
git log -1 --format='%h %s'
