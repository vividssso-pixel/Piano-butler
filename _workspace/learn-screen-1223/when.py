"""When is a word said? Times inside a line of Read & listen, from the reader's own data: `sp` holds the start of each phrase [time, from char, to char]; inside a phrase the
time goes by letters, over the sounding part of the recording (silences found in the file, if soundfile and ffmpeg are here; the values are kept in when-cache.json)."""
import io, json, os, re, subprocess
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, '..', '..'); CF = os.path.join(here, 'when-cache.json')
_s = io.open(os.path.join(root, 'books', 'read', 'index-preview.html'), encoding='utf8').read(); _j = _s.index('[', _s.index('const CH'))
CH = {o['k']: o for o in json.JSONDecoder().raw_decode(_s[_j:])[0] if o.get('clips')}
cache = json.load(io.open(CF)) if os.path.exists(CF) else {}
def loud(k, n):
    key = '%s:%d:%s' % (k, n, CH[k]['clips'][n]['f'])
    if key not in cache:
        import numpy as np, soundfile as sf
        f = '/tmp/when-%d.wav' % os.getpid(); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(root, 'books/read', CH[k]['clips'][n]['f'].split('?')[0]), '-ac', '1', '-ar', '16000', f], check=True)
        x, sr = sf.read(f); h = sr // 50; e = [float(np.sqrt((x[i:i + h] ** 2).mean())) for i in range(0, len(x) - h, h)]; top = np.percentile(e, 95)
        cache[key] = ''.join('1' if v > .06 * top else '0' for v in e); json.dump(cache, io.open(CF, 'w'))
    return cache[key]
def line(k, n, m): return CH[k]['clips'][n]['l'][m]
def when(k, n, m, word, nth=1):
    l = line(k, n, m); t = l['text']; i = -1
    for _ in range(nth):
        i = re.compile(r'(?<![A-Za-z])' + re.escape(word), re.I).search(t, i + 1).start()
    sp = l.get('sp') or [[l['t0'], 0, len(t)]]; q = max((j for j, s in enumerate(sp) if s[1] <= i + .01), default=0)
    a = sp[q][0]; b = sp[q + 1][0] if q + 1 < len(sp) else l['t1']; c0, c1 = sp[q][1], sp[q][2]
    L = loud(k, n); on = [j for j in range(int(a * 50), min(len(L), int(b * 50))) if L[j] == '1']
    if not on: return round(a + (b - a) * (i - c0) / max(1, c1 - c0), 2)
    f = (i - c0) / max(1, c1 - c0); return round(on[min(len(on) - 1, int(f * len(on)))] / 50, 2)
