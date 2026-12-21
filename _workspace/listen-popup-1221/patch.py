# 21 Dec 2026 (Library room window; her 17:54 "동영상 누르면 바로 팝업창으로"): every repertoire list page loads
# lib/pb-video.js and its Listen opens the popup. Pages with the old React hook (useVideoModal) hand the search to
# pbVideo (same query as before; the old code stays as the fallback if the script did not load); pages whose Listen
# is a YouTube search link need nothing more: pb-video.js catches those links. Exact-once; a second run changes nothing.
import subprocess, sys, re
root = sys.argv[1] if len(sys.argv) > 1 else '.'
files = [f for f in subprocess.check_output(['git', '-C', root, 'ls-files', '*piano-repertoire*.html'], text=True).split() ]
HOOK = 'const open = React.useCallback(async (composer, title) => {'
HOOK2 = HOOK + "\n        if (window.pbVideo) { window.pbVideo.open(composer.split(',')[0].trim() + ' ' + title + ' piano', title); return; }"
n = {'script': 0, 'hook': 0, 'link': 0}
for f in files:
    p = root + '/' + f; s = open(p, encoding='utf-8').read(); o = s
    m = re.findall(r'<script src="((?:\.\./)+)lib/pb-measure\.js\?v=1210b"', s); assert len(m) == 1, (f, m)
    tag = '<script src="%slib/pb-video.js?v=1221a" defer></script>\n' % m[0]
    if 'lib/pb-video.js' not in s:
        s = s.replace('<script src="%slib/pb-measure.js?v=1210b"' % m[0], tag + '<script src="%slib/pb-measure.js?v=1210b"' % m[0], 1); n['script'] += 1
    if 'YT_API_KEY' in s:
        assert s.count(HOOK) == 1, f
        if HOOK2 not in s: s = s.replace(HOOK, HOOK2, 1); n['hook'] += 1
    else:
        assert 'youtube.com/results?search_query=' in s, f; n['link'] += 1
    if s != o: open(p, 'w', encoding='utf-8').write(s)
print(len(files), 'pages', n)
