#!/usr/bin/env python3
"""Listen popup: a shared list of found videos (her 22 Dec 2026 23:14 "a").
lib/pb-videos.json  {"<query, lower case>": "<video id>" or ["<video id>", "<title>"]}
pb-video.js looks in this browser's memory, then in the shared list, and only then asks YouTube.
A video YouTube finds is sent to GA4 as video_open {how:'found', vq, vid}, so it can be merged into the list
(merge.py). Run once from the repo root; a second run stops."""
import io, sys
p = "lib/pb-video.js"; s = io.open(p, encoding="utf8").read()
if "pb-videos.json" in s: sys.exit("STOP: already applied")
def once(a, b, what):
    global s
    if s.count(a) != 1: sys.exit("STOP: %s found %d times" % (what, s.count(a)))
    s = s.replace(a, b)
once("   GA4: video_open {page, how: saved | found | none}. */",
     "   - Before a search the shared list lib/pb-videos.json is read (once a visit): a video anyone found and that was\n"
     "     merged into it plays for everyone with no search (her 22 Dec 2026).\n"
     "   GA4: video_open {page, how: saved | shared | found | none; found also sends vq (the query) and vid (the video)}. */", "head")
once("  function ev(how) { try { if (typeof window.gtag === 'function') window.gtag('event', 'video_open', { page: page, how: how }); } catch (e) {} }",
     "  function ev(how, more) { try { if (typeof window.gtag === 'function') { var p = { page: page, how: how }; if (more) for (var k in more) p[k] = more[k]; window.gtag('event', 'video_open', p); } } catch (e) {} }\n"
     "  var listUrl = (function () { try { var c = document.currentScript && document.currentScript.src; if (c) return c.replace(/pb-video\\.js.*$/, 'pb-videos.json'); } catch (e) {} return ''; })();\n"
     "  var listP = null;\n"
     "  function shared() {\n"
     "    if (!listP) listP = (listUrl && window.fetch ? fetch(listUrl).then(function (r) { return r.ok ? r.json() : {}; }) : Promise.resolve({})).then(function (d) { return d && typeof d === 'object' ? d : {}; }).catch(function () { return {}; });\n"
     "    return listP;\n"
     "  }", "ev")
once("    if (sess('pbv1-off')) { none(s, q); ev('none'); return; }\n",
     "    shared().then(function (L) {\n"
     "      if (my !== seq) return;\n"
     "      var hit = L[q.toLowerCase()], hid = hit && (typeof hit === 'string' ? hit : hit[0]);\n"
     "      if (hid && /^[A-Za-z0-9_-]{11}$/.test(hid)) { play(s, hid, (hit && typeof hit !== 'string' && hit[1]) || label); ev('shared'); return; }\n"
     "      search(s, q, label, my, k);\n"
     "    });\n"
     "  }\n"
     "  function search(s, q, label, my, k) {\n"
     "    if (sess('pbv1-off')) { none(s, q); ev('none'); return; }\n", "open")
once("play(s, it.id.videoId, t); ev('found');", "play(s, it.id.videoId, t); ev('found', { vq: q.toLowerCase().slice(0, 100), vid: it.id.videoId });", "found")
io.open(p, "w", encoding="utf8").write(s)
io.open("lib/pb-videos.json", "w", encoding="utf8").write('{\n  "bach sinfonia 13 bwv 799 piano": "LlcpQPKsg9g"\n}\n')
print("ok")
