"""The words and letters printed on a score, and what they mean (her 1 Jan 2027 19:33: everything printed like this gets its meaning).
of(svgs) reads every word that is really drawn; a word that is not in MEAN stops the build, so no printed word can stay without its meaning.
French: Debussy and Satie; Italian: the others. Meanings agree with the cards in each content.py."""
import re, html
SKIP = {'1.', '2.'}                       # first and second ending: signs, they have their own card
MEAN = {                                  # printed: (shown, language, meaning)
 'Très calme et doucement expressif': ('Très calme et doucement expressif', 'fr', 'very calm, gently, with feeling'),
 'sans rigueur': ('sans rigueur', 'fr', 'not strictly: the beat may bend a little'),
 'Cédez': ('Cédez', 'fr', 'give way: slow down a little'),
 'Mouvᵗ': ('Mouvᵗ (Mouvement)', 'fr', 'back to the first speed'),
 'au Mouvᵗ': ('au Mouvᵗ (au Mouvement)', 'fr', 'back to the first speed'),
 'Mouvᵗ (sans lourdeur)': ('Mouvᵗ (sans lourdeur)', 'fr', 'back to the first speed, without heaviness'),
 'Un peu animé': ('Un peu animé', 'fr', 'a little livelier'),
 'très doux': ('très doux', 'fr', 'very soft and gentle'),
 'Murmuré et en retenant peu à peu': ('Murmuré et en retenant peu à peu', 'fr', 'whispered, and slower little by little'),
 'più p': ('più p', 'it', 'softer still'),
 'perdendo': ('perdendo', 'it', 'dying away: softer and softer, until it is almost gone'),
 'dim.': ('dim. (diminuendo)', 'it', 'softer, little by little'),
 'cresc.': ('cresc. (crescendo)', 'it', 'louder, little by little'),
 'Lent et douloureux': ('Lent et douloureux', 'fr', 'slow, and sad, as if something hurts'),
 'Poco moto.': ('Poco moto', 'it', 'a little movement: not slow, not rushed'),
 'Allegro': ('Allegro', 'it', 'fast and cheerful'),
 'Allegro scherzando': ('Allegro scherzando', 'it', 'fast and playful'),
 'legg.': ('legg. (leggiero)', 'it', 'lightly'),
 'dimin. e poco': ('dimin. e poco rall. (diminuendo e poco rallentando)', 'it', 'softer, little by little, and a little slower'),
 'rall.': ('rall. (rallentando)', 'it', 'slower, bit by bit'),
 'In tempo': ('In tempo', 'it', 'back to the first speed'),
 'dolce': ('dolce', 'it', 'sweetly'),
 'Risoluto': ('Risoluto', 'it', 'boldly, sure of yourself'),
 'calando': ('calando', 'it', 'softer and softer, and usually a little slower'),
 # the older pages (marks_old.py)
 'Andante très expressif': ('Andante très expressif', 'fr', 'at a walking pace, with great feeling'),
 'con sordina': ('con sordina', 'it', 'with the mute (muted, very soft)'),
 'Tempo rubato': ('Tempo rubato', 'it', 'the time may bend a little'),
 'm.d.': ('m.d. (main droite)', 'fr', 'the right hand plays these notes'),
 'peu à peu cresc. et animé': ('peu à peu cresc. et animé', 'fr', 'little by little, louder and livelier'),
 'dim. molto': ('dim. molto (diminuendo molto)', 'it', 'much softer, little by little'),
 'un poco mosso': ('un poco mosso', 'it', 'a little more moving'),
 'En animant': ('En animant', 'fr', 'getting livelier'),
 'più cresc.': ('più cresc. (più crescendo)', 'it', 'louder still, little by little'),
 'Calmato': ('Calmato', 'it', 'calm'),
 'a Tempo 1º': ('a Tempo 1º (a tempo primo)', 'it', 'back to the first speed'),
 'morendo jusqu’à la fin': ('morendo jusqu’à la fin', 'fr', 'dying away to the end'),
 'Allegretto': ('Allegretto', 'it', 'fairly fast, a little slower than Allegro'),
 'legato': ('legato', 'it', 'smoothly, each note joined to the next'),
 'Andantino': ('Andantino', 'it', 'a little faster than Andante (a walking pace)'),
 'sempre legato': ('sempre legato', 'it', 'always smooth'),
 'sempre legatissimo': ('sempre legatissimo', 'it', 'always as smooth as you can'),
 'agitato': ('agitato', 'it', 'restless, excited'),
 'rit.': ('rit. (ritardando)', 'it', 'slower, little by little'),
 'lento': ('lento', 'it', 'slow'),
 'Ped. ✻': ('Ped. and ✻', '', 'press the right pedal, and let it up at the star'),
 'Trois Nouvelles Etudes': ('Trois Nouvelles Etudes', 'fr', 'three new studies'),
 'Etudes de Perfection de la Méthode des Méthodes': ('Etudes de Perfection de la Méthode des Méthodes de Moscheles et Fétis', 'fr', 'advanced studies from the “Method of Methods” by Moscheles and Fétis'),
 'Fantasie': ('Fantasie', 'de', 'fantasia, a piece free in form'),
 'C-moll': ('C-moll', 'de', 'C minor'),
 'Die zu dieser Fantasie': ('Die zu dieser Fantasie gehörende unvollendete Fuge wird im Anhang II mitgetheilt', 'de', 'The unfinished fugue that belongs to this fantasia is printed in Appendix II.'),
}
LET = {'ppp': ('ppp (pianississimo)', 'as soft as you can'), 'sfp': ('sfp (sforzando-piano)', 'one strong note, then soft at once'), 'rf': ('rf (rinforzando)', 'suddenly stronger'), 'poco f': ('poco f (poco forte)', 'a little loud'), 'più f': ('più f (più forte)', 'louder still'), 'pp': ('pp (pianissimo)', 'very soft'), 'p': ('p (piano)', 'soft'), 'mf': ('mf (mezzo forte)', 'half loud'), 'f': ('f (forte)', 'loud'), 'sf': ('sf (sforzando)', 'suddenly strong')}
def letters(S, bars):
    """the letters printed in these bars, in order: DYN and DYN_UP {(bar, place): letters}, TEXT {bar: [(where, text, kind)]} (burgmuller), PP {bars} (elise)"""
    cut, tail = getattr(S, 'CUT', {}), getattr(S, 'TAIL', {}); got = []
    for d in (getattr(S, 'DYN', {}), getattr(S, 'DYN_UP', {})):
        for (b, p), t in d.items():
            k = tail[b] if b in cut and p >= cut[b] else b; t = t.rstrip('<>')
            if k in bars and t in LET: got.append((bars.index(k), p, t))
    T = getattr(S, 'TEXT', {})
    for b in T:
        if b in bars: got += [(bars.index(b), 0, t) for _, t, k in T[b] if k[:3] == 'dyn']
    for b in getattr(S, 'PP', ()):
        if b in bars: got.append((bars.index(b), 0, 'pp'))
    return list(dict.fromkeys(t for *_, t in sorted(got)))
def words(svgs):
    got = []
    for s in svgs:
        s = re.sub(r'<style.*?</style>', '', s, flags=re.S); line = []
        for m in re.finditer(r'translate\(([-\d.]+), [-\d.]+\)">\s*<text.*?</text>', s, re.S):
            t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', m[0].split('>', 1)[1]))).strip()
            if t and not t.isdigit() and t not in SKIP: line.append((float(m[1]), t))
        assert len(re.findall('<text', s)) == len(re.findall(r'translate\([-\d.]+, [-\d.]+\)">\s*<text', s)), 'a text without a place'
        got += [t for _, t in sorted(line)]
    return list(dict.fromkeys(got))
def of(S, svgs, bars, beat='crotchets'):
    """the line under a score; '' when nothing is printed there"""
    out = []; W_ = words(svgs)
    for t in W_:
        m = re.fullmatch(r'(.*?) ?\(♩ = (\d+)\)', t); t = m[1].strip() if m else t
        if t == 'rall.' and 'dimin. e poco' in W_: continue
        assert t in MEAN, f'a printed word without its meaning: {t!r} (onepage/marks.py)'
        out.append(MEAN[t])
        if m: out.append((f'♩ = {m[2]}', '', f'{m[2]} {beat} in a minute'))
    return line(out + [(LET[t][0], 'it', LET[t][1]) for t in letters(S, bars)])
def line(out):
    """out: [(shown, language, meaning)]"""
    return '<p class="marks"><b>On the score</b>' + ''.join(f'<span><i{f" lang={chr(34)}{l}{chr(34)}" if l else ""}>{html.escape(a)}:</i> {html.escape(z)}</span>' for a, l, z in out) + '</p>' if out else ''
