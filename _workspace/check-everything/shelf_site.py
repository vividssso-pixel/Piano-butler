"""Put the site's state on the book shelf (Sohyun, 28 Dec 2026: 'not a separate page, everything on the shelf').
    python3 _workspace/check-everything/shelf_site.py        (safe to repeat; run it when a page opens or a book changes)
Writes only between the site: and jump: markers of `Claude outputs/Books - latest/index.html`.
Open pages come from sitemap.xml; hidden ones are the list WAIT below."""
import os, re, html, time, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); os.chdir(ROOT)
SHELF = 'Claude outputs/Books - latest/index.html'; WEB = 'https://thepianobutler.com/'
tracked = set(subprocess.run(['git', 'ls-files', '-z'], capture_output=True).stdout.decode().split('\0'))
def path(u): p = u.split('?')[0]; return p + 'index.html' if p == '' or p.endswith('/') else p
def title(u): return re.split(r' \| Piano Butler| — Piano Butler', html.unescape(re.search(r'<title>([^<]*)', open(path(u), errors='ignore').read()).group(1)))[0]
def hidden(u): return 'content="noindex' in open(path(u), errors='ignore').read()
def a(u, name=None):
    if u.startswith('http'): return f'<a href="{html.escape(u)}" target="_blank">{html.escape(name)}</a>'
    assert path(u) in tracked, u; return f'<a href="{WEB}{html.escape(u)}" target="_blank">{html.escape(name or title(u))}</a>'
def box(name, us, names=None): return f'<details class="sbox"><summary><b>{name}</b><span>{len(us)}</span></summary><div>' + ''.join(a(u, (names or {}).get(u)) for u in us) + '</div></details>'
loc = re.findall(r'<loc>https://thepianobutler.com/([^<]*)', open('sitemap.xml').read())
key = [u for u in loc if re.match(r'printables/scale-.*(major|minor)\.html', u)]; tech = [u for u in loc if 'technical-work' in u]
sheets = [u for u in loc if u.startswith('printables/') and u not in key + tech]; lists = [u for u in loc if '/piano-repertoire' in u]
main = [u for u in loc if u not in key + tech + sheets + lists]; assert not [u for u in loc if hidden(u)], 'an open page says noindex'
WAIT = [('learn/', 'Learn', '73 chapters'), ('ear-training/', 'Ear training', 'every grade'), ('books/read/', 'Read and listen', 'the Handbook read aloud'), ('analysis/', 'Analysis + Practice', 'all the pieces'),
        ('drills.html?teacher=1', 'Dollhouse', 'your view'), ('about.html', 'About', 'who made it'), ('home-preview.html', 'New home page', 'the idea'), ('buy/note-writer-1.html', 'Buy page', 'test payments')]
WAIT = [w for w in WAIT if hidden(w[0])]   # a page that has opened leaves this list by itself
PARTS = dict(p='Pitch', t='Rhythm and time', b='Bars and repeats', e='Expression', s='Scales and keys', h='Chords', m='Harmony', f='Shape and style', l='Playing and listening', g='Going further')
chap = sorted((f for f in os.listdir('learn') if re.fullmatch(r'[a-z]\d+\.html', f)), key=lambda f: ('ptbeshmflg'.index(f[0]), int(f[1:-5])))
pieces = [f for f in sorted(os.listdir('analysis')) if f.endswith('.html') and 'preview' not in f and f != 'index.html']
# open tools: the cards that show on the site's own Learn & Practise page (a card with 'hidden' is not open)
OPEN = {}
for m in re.finditer(r'<a class="item"([^>]*)href="([^"]+)"[^>]*>(.*?)</a>', open('practise.html').read(), re.S):
    if ' hidden' not in m[1]:
        u = re.sub(r'[?&]from=practise$', '', html.unescape(m[2]).lstrip('/')); OPEN[u] = html.unescape(re.search(r'<h\d[^>]*>(.*?)</h\d>', m[3], re.S)[1]).strip()
assert len(OPEN) >= 3, OPEN
PIECE = {'bach-fantasia-c-minor-bwv-906': 'Bach, Fantasia in C minor', 'beethoven-fur-elise': 'Beethoven, Für Elise', 'burgmuller-arabesque-op100-2': 'Burgmüller, Arabesque', 'chopin-nouvelle-etude-1-f-minor': 'Chopin, Nouvelle Étude No. 1',
         'debussy-clair-de-lune': 'Debussy, Clair de lune', 'hot-cross-buns': 'Hot Cross Buns', 'mary-had-a-little-lamb': 'Mary Had a Little Lamb', 'mozart-minuet-f-major-k2': 'Mozart, Minuet in F, K. 2', 'mozart-rondo-sonata-c-major-k545': 'Mozart, Sonata K. 545, Rondo',
         'mozart-sonata-c-major-k545-first-movement': 'Mozart, Sonata K. 545, 1st movement', 'satie-gymnopedie-1': 'Satie, Gymnopédie No. 1', 'twinkle-twinkle-little-star': 'Twinkle, Twinkle, Little Star', 'villa-lobos-moda-da-carranquinha': 'Villa-Lobos, A moda da carranquinha'}
def pname(f):   # '<piece>: Analysis' or ': Practice'
    b = f[:-5]; k = next((k for k in PIECE if b == k or b.startswith(k + '-')), None)
    if not k: return title('analysis/' + f)
    return PIECE[k] + ': ' + {'': 'Analysis', '-practice': 'Practice', '-steps': 'one phrase at a time (sample)', '-guide': 'Guide'}[b[len(k):]]
SONGS = {'hot-cross-buns.html', 'mary-had-a-little-lamb.html', 'twinkle-twinkle-little-star.html'}   # one page holds both
PN = {'analysis/' + f: pname(f).replace(': Analysis', ': Analysis + Practice') if f in SONGS else pname(f) for f in pieces}
pieces.sort(key=lambda f: (PN['analysis/' + f].split(': ')[0], ['Ana', 'Pra', 'Gui', 'one'].index(PN['analysis/' + f].split(': ')[1][:3])))
TOOLS = {'musicbox.html': 'Music Box, listen', 'music-lab.html': 'Music Lab', 'ear-training/grade-4/': 'Ear training, Grade 4', 'drills.html': 'Dollhouse, a student\'s view', 'teacher-dashboard.html': 'Teacher dashboard (sign in)'}
names = {'learn/' + f: f'{PARTS[f[0]]} {f[1:-5]}: {title("learn/" + f)}' for f in chap}
site = f'''<!--site:start--><h3 class="shl" id="waiting"><span>Hidden · 비공개</span><em>On the site, but only someone with the link can see it. Waiting for your yes</em></h3>
<div class="wait">{''.join(f'<a href="{WEB}{u}" target="_blank"><b>{n}</b><span>{s}</span></a>' for u, n, s in WAIT)}</div>
<div class="sboxes">{box('Learn, chapter by chapter', ['learn/' + f for f in chap], names)}{box('Analysis + Practice, piece by piece', ['analysis/' + f for f in pieces], PN)}{box('Other tools, and my dashboard', list(TOOLS), TOOLS)}</div>
<h3 class="shl" id="live"><span>Public · 공개</span><em>{len(loc)} pages and {len(OPEN)} tools, open to everyone</em></h3>
<div class="sboxes">{box('Tools', list(OPEN), OPEN)}{box('Main pages', main, {'': 'Home'})}{box('Repertoire lists', lists)}{box('Free sheets, Scales book, Practice Diary', sheets)}{box('Technical work checklists', tech)}{box('Scales, one page per key', key)}</div>
<p class="upd">Updated {time.strftime('%-d %B %Y')}</p>
<style>.wait{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:16px}}.wait a{{display:flex;flex-direction:column;text-decoration:none;color:var(--navy);background:#fffefa;border:1.5px solid var(--navy);border-radius:10px;padding:12px 16px}}.wait a:hover{{border-color:var(--coral)}}.wait span{{font-size:12.5px;color:var(--muted);font-weight:600}}
.sboxes{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:16px;align-items:start}}.sbox{{background:#fffefa;border:1px solid var(--line);border-radius:10px}}.sbox[open]{{grid-column:1/-1}}.sbox summary{{cursor:pointer;display:flex;justify-content:space-between;gap:12px;padding:13px 16px;list-style:none}}.sbox summary::-webkit-details-marker{{display:none}}.sbox summary span{{color:var(--coral);font-weight:800}}
.sbox div{{columns:2;column-gap:28px;padding:4px 16px 16px;border-top:1px solid var(--line)}}.sbox div a{{display:block;break-inside:avoid;padding:6px 0;font-size:14px;color:var(--navy);text-decoration:none}}.sbox div a:hover{{color:var(--coral)}}.sbox div a:visited{{color:#8a8bb0}}.upd{{font-size:12.5px;color:var(--muted);margin:14px 0 0}}
.jump{{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 0}}.jump a{{text-decoration:none;font-weight:700;font-size:14px;border:1.5px solid var(--navy);border-radius:999px;padding:6px 14px;background:#fffefa;color:var(--navy)}}
@media(max-width:700px){{.wait{{grid-template-columns:repeat(2,minmax(0,1fr))}}.sboxes{{grid-template-columns:1fr}}.sbox div{{columns:1}}}}</style><!--site:end-->'''
jump = '<!--jump:start--><nav class="jump"><a href="#lesson-books">Read</a><a href="#write">Write</a><a href="#play">Play and keep</a><a href="#all-in-one">Level books</a><a href="#live">Public · 공개</a><a href="#waiting">Hidden · 비공개</a></nav><!--jump:end-->'
s = open(SHELF, encoding='utf8').read()
def put(s, tag, new, before):
    m = re.search(f'<!--{tag}:start-->.*?<!--{tag}:end-->', s, re.S)
    if m: return s[:m.start()] + new + s[m.end():]
    assert s.count(before) == 1, before; return s.replace(before, new + before)
s = put(s, 'site', site, '<div class="more"><b>Music Box, next books</b>'); s = put(s, 'jump', jump, '<!--now:start-->')
open(SHELF, 'w', encoding='utf8').write(s); print(OPEN); print(len(loc), 'open;', len(WAIT), 'waiting;', len(chap), 'chapters;', len(pieces), 'pieces')
