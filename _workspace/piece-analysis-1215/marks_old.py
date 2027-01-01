#!/usr/bin/env python3
"""The line 'On the score' (onepage/marks.py) on the four older pieces, whose scores are pictures (her 1 Jan 2027 19:45: the meanings on all pieces, without drawing the scores again).
Their printed words were read from the pictures, bar by bar; the table gives the place in beats from the start (Clair de lune 3 beats a bar, the Rondo 2 with an upbeat of 1).
Run AFTER the pages' own generators: python3 marks_old.py <site>. Safe to run again."""
import sys, re, json, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'onepage')); from marks import MEAN, LET, line
A = sys.argv[1] + '/analysis/'
c = lambda b: 3 * (b - 1); r = lambda b, k=1: 1 + 2 * (b - 1) + (k - 1)
CLAIR = [(c(1), 'Andante très expressif'), (c(1), 'con sordina'), (c(1), 'pp'), (c(15), 'Tempo rubato'), (c(15), 'pp'), (c(17), 'm.d.'), (c(19), 'peu à peu cresc. et animé'), (c(25), 'dim. molto'), (c(27), 'un poco mosso'), (c(27), 'pp'),
 (c(31), 'p'), (c(32), 'p'), (c(35), 'cresc.'), (c(37), 'En animant'), (c(37), 'più cresc.'), (c(41), 'f'), (c(42), 'dim.'), (c(43), 'Calmato'), (c(43), 'pp'), (c(51), 'a Tempo 1º'), (c(51), 'ppp'), (c(59), 'pp'), (c(66), 'morendo jusqu’à la fin'), (c(66), 'pp')]
RONDO = [(0, 'Allegretto'), (0, 'mf'), (r(2, 2), 'p'), (r(4, 2), 'f'), (r(8, 2), 'legato'), (r(8, 2), 'mf'), (r(12, 2), 'p'), (r(20, 2), 'mf'), (r(22, 2), 'p'), (r(24, 2), 'f'), (r(28, 2), 'p'), (r(32, 2), 'mf'), (r(35) + .5, 'sf'), (r(36), 'f'),
 (r(40, 2), 'p'), (r(44), 'sfp'), (r(47, 2), 'p'), (r(51), 'cresc.'), (r(52, 2), 'poco f'), (r(54, 2), 'p'), (r(56, 2), 'f'), (r(60, 2), 'legato'), (r(68), 'f')]
CHOPIN = ['Trois Nouvelles Etudes', 'Etudes de Perfection de la Méthode des Méthodes', 'Andantino', 'sempre legato', 'sempre legatissimo', 'dolce', 'agitato', 'cresc.', 'più cresc.', 'dim.', 'rit.', 'lento', 'Ped. ✻', 'pp', 'p', 'f', 'più f', 'rf']
BACH = ['Fantasie', 'C-moll', 'Die zu dieser Fantasie']
get = lambda t: MEAN[t] if t in MEAN else (LET[t][0], 'it', LET[t][1])
def html_of(ts): ts = list(dict.fromkeys(ts)); return line([get(t) for t in ts if t in MEAN] + [get(t) for t in ts if t not in MEAN])
CSS = '<style id="mkcss">.marks{font-size:15px;line-height:1.5;color:var(--soft);margin:8px 2px 10px}.marks b{display:block;font-size:13px;color:var(--navy)}.marks span{display:block}.marks i{color:var(--navy);font-weight:600;margin-right:4px}</style>'
def clean(s):
    s = re.sub(r'<style id="mkcss">.*?</style>', '', s); s = re.sub(r'<p class="marks">.*?</p>', '', s); s = re.sub(r'<script id="mkdata">.*?</script>', '', s); s = s.replace('<div id="pMarks"></div>', '').replace(DRAW, 'function drawTiles(){')
    return s
DRAW = 'function drawTiles(){setTimeout(mkPaint,0);'
def one(s, a, b): assert s.count(a) == 1, (a[:60], s.count(a)); return s.replace(a, b)
def save(f, s): s = one(s, '</head>', CSS + '</head>'); open(A + f + '.html', 'w').write(s); print(f, s.count('class="marks"'))
for slug, M in (('debussy-clair-de-lune', CLAIR), ('mozart-rondo-sonata-c-major-k545', RONDO)):
    s = clean(open(A + slug + '.html').read()); seen = set()
    def art(m):
        a, z = float(m[1]), float(m[2]); ts = [(t, w) for t, w in M if a <= t < z]; seen.update(ts); return m[0].replace('<div class="ctl">', html_of([w for _, w in ts]) + '<div class="ctl">', 1)
    s = re.sub(r'<article class="pc" id="\w+" data-s="([\d.]+)" data-e="([\d.]+)".*?</article>', art, s, flags=re.S); assert seen == set(M), set(M) - seen; save(slug, s)
    for k in ('-practice', '-steps'):
        if not os.path.exists(A + slug + k + '.html'): continue
        s = clean(open(A + slug + k + '.html').read()); js = json.dumps([[t, w, *get(w), 0 if w in MEAN else 1] for t, w in M], ensure_ascii=False)
        s = one(s, '<div class="exs" id="exs"></div>', '<div class="exs" id="exs"></div><div id="pMarks"></div>'); s = one(s, 'function drawTiles(){', DRAW)
        fn = '''<script id="mkdata">var MKS=%s;function mkPaint(){var R=[],o={};document.querySelectorAll('#exs img').forEach(function(i){R.push(i.getAttribute('src'))});var D0=window.MKD||(window.MKD=JSON.parse(document.getElementById('data').textContent)),B=[];D0.items.forEach(function(x){x.rows.forEach(function(r){if(R.indexOf(r.src)>-1)r.bars.forEach(function(b){B.push([b[0],b[1]])})})});var L=MKS.filter(function(m){if(o[m[1]]||!B.some(function(b){return b[0]<=m[0]&&m[0]<b[1]}))return false;return o[m[1]]=1});L=L.filter(function(m){return!m[5]}).concat(L.filter(function(m){return m[5]}));document.getElementById('pMarks').innerHTML=L.length?'<p class="marks"><b>On the score</b>'+L.map(function(m){return'<span><i'+(m[3]?' lang="'+m[3]+'"':'')+'>'+m[2]+':</i> '+m[4]+'</span>'}).join('')+'</p>':''}</script>''' % js.replace('</', '<\\/')
        i = s.index('function drawTiles(){'); j = s.rindex('<script', 0, i); s = s[:j] + fn + s[j:]; save(slug + k, s)
for slug, M, at in (('chopin-nouvelle-etude-1-f-minor', CHOPIN, '<div class="dl">'), ('bach-fantasia-c-minor-bwv-906', BACH, '<div class="dl">')):
    s = clean(open(A + slug + '.html').read()); save(slug, one(s, at, html_of(M) + at))
