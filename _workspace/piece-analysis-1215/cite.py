"""Sources on the analysis pages (16 Dec 2026, her 19:20 "이런 추천 소스들은 공신력있는곳에서 뽑은것들 맞지? 사실 기정."):
every background fact names its real source in the text, and the page ends with a Sources list. Primary or scholarly
sources only (the composer's catalogue or manuscript, first editions, collected editions, Henle / Bärenreiter
prefaces, Grove / Oxford, national libraries); Wikipedia is never a source; a fact that cannot be confirmed is left out.
Internal row codes (#D1, M6, SG ...) never reach the reader: cite() turns them into short names, sources_html() lists
the full references. The site's own reference sheets are named as such (they define words, not facts)."""
import re, html
E = html.escape
OWN = 'Piano Butler reference sheet'
SRC = {
 # Debussy
 'D1': ('first edition, 1905', 'Claude Debussy, <i>Suite bergamasque</i>, first edition, Paris: E. Fromont, 1905, plate E. 1404 F. Public-domain scan: IMSLP #83536 (Sibley Music Library). The score on this page is engraved from it.'),
 'D2': ('Schirmer edition, about 1920', 'Claude Debussy, <i>Suite bergamasque</i>, New York: G. Schirmer, about 1920 (Library of Musical Classics vol. 1812), plate 45008, a re-engraving of the first edition. Public domain: IMSLP #962690.'),
 'D4': ('Lesure, Henle preface', 'François Lesure, preface to Debussy, <i>Suite bergamasque</i>, Munich: G. Henle Verlag, HN 381 (Paris, autumn 1983).'),
 'D5': ('Verlaine, Fêtes galantes', 'Paul Verlaine, <i>Fêtes galantes</i>, Paris: Alphonse Lemerre, 1869; new edition, Paris: Léon Vanier, 1891 (public domain): the poem “Clair de lune”.'),
 'D6': ('Bibliothèque nationale de France', 'Bibliothèque nationale de France, authority record “Debussy, Claude (1862-1918)”, ark:/12148/cb13893072d.'),
 'D8': ('our reading of the music', None),
 # Mozart
 'AMA': ('the 1878 edition', 'W. A. Mozart, Sonata in C, K. 545, in <i>Mozarts Werke</i>, Serie 20, Leipzig: Breitkopf &amp; Härtel, 1878, pp. 174-181 (Rondo pp. 180-181), plate W.A.M. 545. Public-domain scan: IMSLP #56442. The score and the sound on this page come from it.'),
 'MB': ('Bibliothèque nationale de France', 'Bibliothèque nationale de France, authority record “Mozart, Wolfgang Amadeus (1756-1791)”, ark:/12148/cb14027233b.'),
 'M9': ('our reading of the 1878 edition', None),
 'KV': ('Köchel Catalogue online', 'Köchel Catalogue online, Internationale Stiftung Mozarteum, Salzburg: KV 545, Sonata in C for clavier (kv.mozarteum.at/en/work/sonata-in-c-for-clavier-6255): Vienna, 26 June 1788; movements Allegro, Andante, Allegretto; first print 1805.'),
 'KVS': ('Köchel Catalogue online', 'Köchel Catalogue online, Internationale Stiftung Mozarteum: Symphony in G minor, KV 550 (kv.mozarteum.at/en/work/symphony-in-g-minor-6309): the symphony as the most important orchestral genre of the Classical period; the three symphonies of summer 1788, among them the Jupiter Symphony, KV 551.'),
 'KVQ': ('Köchel Catalogue online', 'Köchel Catalogue online, Internationale Stiftung Mozarteum: string quartets (kv.mozarteum.at/en/work/5855): Mozart dedicated six string quartets, his Opus 10, to Haydn; Quartet in E flat, KV 428 (kv.mozarteum.at/en/work/quartet-in-e-flat-for-2-violins-viola-and-violoncello-5183): for 2 violins, viola and violoncello.'),
 # the site's own reference sheets (definitions of words)
 'WH': (OWN + ' “Words for how to play”', None), 'SG': (OWN + ' “Signs”', None), 'OR': (OWN + ' “Ornaments”', None),
 'KP': (OWN + ' “Kinds of pieces”', None), 'FT': (OWN + ' “Form and texture”', None), 'FO': (OWN + ' “Form”', None), 'RW': (OWN + ' “Rhythm words”', None),
 'PE': (OWN + ' “The periods of music”', None),
}
for k in ('M6', 'M7', 'M7b', 'M8', 'M10'): SRC[k] = SRC['AMA']
CODE = r'(?:D[0-9]|AMA|MB|M[0-9]+b?|KV[SQ]?|WH|SG|OR|KP|FT|FO|RW|PE)'
def cite(s, used):
    """'(#D1, #D4)' -> '(first edition, 1905; Lesure, Henle preface)'; bare codes in card sources likewise."""
    def one(code):
        code = code.lstrip('#')
        if code not in SRC: raise SystemExit(f'cite: unknown or unconfirmed source {code}')
        if code not in used: used.append(code)
        return SRC[code][0]
    def group(m):
        names = []
        for c in re.split(r'\s*[,;]\s*', m.group(1)):
            n = one(c)
            if n not in names: names.append(n)
        return '; '.join(names)
    s = re.sub(r'source list ' + CODE, lambda m: '#' + m.group(0).split()[-1], s)
    s = re.sub(r'(#?' + CODE + r'(?:\s*[,;]\s*#?' + CODE + r')*)(?![A-Za-z0-9])', lambda m: group(m) if re.fullmatch(r'#?' + CODE + r'(?:\s*[,;]\s*#?' + CODE + r')*', m.group(1)) and (m.group(1).startswith('#') or m.group(1) in SRC or ';' in m.group(1) or ',' in m.group(1)) else m.group(0), s)
    return s
def sources_html(used, extra=(), card_srcs=()):
    """card_srcs: every card's source line, so the site's own Learn chapters, Handbook and app are listed too."""
    seen, items = set(), []
    for c in used:
        full = SRC[c][1]
        if full and full not in seen: seen.add(full); items.append(full)
    own = sorted({SRC[c][0] for c in used if SRC[c][0].startswith(OWN)})
    li = ''.join(f'<li>{x}</li>' for x in items) + ''.join(f'<li>{x}</li>' for x in extra)
    if own: li += '<li>Word definitions: ' + E('; '.join(o.replace(OWN + ' ', '') for o in own)) + ' (Piano Butler reference sheets).</li>'
    learn = sorted({m for t in card_srcs for m in re.findall(r'Piano Butler Learn \(([^)]*)\)', t)})
    mine = []
    if learn: mine.append('Piano Butler Learn chapters (' + ', '.join(learn) + ')')
    if any('Handbook' in t for t in card_srcs): mine.append('the Piano Butler Handbook dictionary')
    if any('Piano Butler app' in t for t in card_srcs): mine.append('the Piano Butler app')
    if mine: li += '<li>Music words explained: ' + E('; '.join(mine)) + '.</li>'
    if any(c in ('D8', 'M9') for c in used): li += '<li>Where the page says “our reading”, it is our own reading of the notes, not a fact from a source.</li>'
    return f'<h2 id="sources">Sources</h2><ol class="srcs">{li}</ol>'
