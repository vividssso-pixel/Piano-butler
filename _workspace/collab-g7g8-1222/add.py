#!/usr/bin/env python3
"""G7 and G8 collaborative lists (Piano Syllabus 2026, printed pp. 73 and 76) as a Collab tab.
Run from the repo root: python3 _workspace/collab-g7g8-1222/add.py   (exact-once; a second run stops)."""
import io, json, re, sys

DU, VN, FL, CL = "Piano duet", "Piano and violin", "Piano and flute", "Piano and clarinet"
# composer: (name as the page spells it, nationality, era)
C = {
 "JCF": ("BACH, J.C.F.", "German", "Classical"), "BEE": ("BEETHOVEN, L. van", "German", "Classical"),
 "MOZ": ("MOZART, W.A.", "Austrian", "Classical"), "SCHUB": ("SCHUBERT, F.", "Austrian", "Romantic"),
 "JSB": ("BACH, J.S.", "German", "Baroque"), "CPE": ("BACH, C.P.E.", "German", "Classical"),
 "SS": ("SAINT-SAËNS, C.", "French", "Romantic"), "MAR": ("MARTINŮ, B.", "Czech", "Modern"),
 "BIZ": ("BIZET, G.", "French", "Romantic"), "BRA": ("BRAHMS, J.", "German", "Romantic"),
 "CHA": ("CHABRIER, E.", "French", "Romantic"), "RACH": ("RACHMANINOFF, S.", "Russian", "Romantic"),
 "DVO": ("DVOŘÁK, A.", "Czech", "Romantic"), "SME": ("SMETANA, B.", "Czech", "Romantic"),
 "FAU": ("FAURÉ, G.", "French", "Romantic"), "MOU": ("MOUQUET, J.", "French", "Romantic"),
 "SCHUM": ("SCHUMANN, R.", "German", "Romantic"), "BEN": ("BENJAMIN, A. arr. TRIMBLE", "Australian", "Modern"),
 "DEB": ("DEBUSSY, C.", "French", "Modern"), "RAV": ("RAVEL, M.", "French", "Modern"),
 "VW": ("VAUGHAN WILLIAMS, R. arr. FOSS", "British", "Modern"), "FAL": ("FALLA, M. de arr. KOCHAŃSKI", "Spanish", "Modern"),
 "STR": ("STRAVINSKY, I. arr. STRAVINSKY and DUSHKIN", "Russian", "Modern"), "COO": ("COOKE, A.", "British", "Modern"),
 "FOO": ("FOOTE, A.", "American", "Romantic"), "ARN": ("ARNOLD, M.", "British", "Contemporary"),
 "FIN": ("FINZI, G.", "British", "Modern"), "WEB": ("WEBER, C.M.", "German", "Romantic"),
 "HIN": ("HINDEMITH, P.", "German", "Modern"), "HYD": ("HYDE, M.", "Australian", "Modern"),
 "HOF": ("HOFFMEISTER, F.", "German", "Classical"), "POU": ("POULENC, F.", "French", "Modern"),
 "GRI": ("GRIEG, E.", "Norwegian", "Romantic"), "KRE": ("KREISLER, F.", "Austrian", "Romantic"),
 "GAD": ("GADE, N.", "Danish", "Romantic"), "BER": ("BERKELEY, L.", "British", "Modern"),
 "WHI": ("WHIFFIN, L.", "Australian", "Contemporary"), "BAR": ("BARTÓK, B. arr. SZÉKELY", "Hungarian", "Modern"),
 "HOL": ("HOLLAND, D.", "Australian", "Contemporary"), "HOR": ("HOROVITZ, J.", "British", "Contemporary"),
}
# (list replaced, instruments, composer, title as the syllabus prints it, key or None)
G7 = [
 ("B", DU, "JCF", "Allegro con spirito 1st movement [Primo] from Sonata in A major BR A 40 / W XIII/1", "A Major"),
 ("B", DU, "BEE", "March (Allegro ma non troppo) No 1 in C major [Primo or Secondo] from Three marches Op. 45", "C Major"),
 ("B", DU, "MOZ", "Allegro 1st movement [Primo or Secondo] from Sonata in D major K 381 (123a)", "D Major"),
 ("B", DU, "SCHUB", "Allegro moderato in C major [Primo or Secondo] D 968 [excluding the Andante]", "C Major"),
 ("B", VN, "MOZ", "Allegro 2nd movement from Sonata in G major K 301 (293a)", "G Major"),
 ("B", VN, "MOZ", "Allegro 1st movement from Sonata in E minor K 304 (300c)", "E Minor"),
 ("B", VN, "MOZ", "Allegro di molto 1st movement from Sonata in A major K 305 (293d)", "A Major"),
 ("B", VN, "SCHUB", "Allegro molto 1st movement or Allegro vivace 3rd movement from Sonata (Sonatina) in D major Op. 137 No 1 / D 384", "D Major"),
 ("B", FL, "JSB", "Adagio ma non tanto 1st movement from Sonata in E minor BWV 1034 (Henle) [Use specified edition only]", "E Minor"),
 ("B", FL, "JSB", "Allegro 2nd movement from Sonata in E major BWV 1035 (Henle) [Use specified edition only]", "E Major"),
 ("B", FL, "CPE", "Andante 1st movement and Allegretto 2nd movement from Sonata in D major H 561 / W 131 (Hortus Musicus) [Use specified edition only]", "D Major"),
 ("B", CL, "SS", "Allegretto 1st movement from Sonata in E♭ major Op. 167", "E♭ Major"),
 ("B", CL, "MAR", "Moderato 1st movement from Sonatina in B♭ H 356", "Variable"),
 ("C", DU, "BIZ", "La toupie [The top] No 2 [Primo or Secondo] from Jeux d'enfants [Children's games]", None),
 ("C", DU, "BRA", "Hungarian dance (Allegro) No 5 in F♯ minor for piano four hands [Primo or Secondo] from Hungarian dances WoO 1", "F♯ Minor"),
 ("C", DU, "CHA", "Cortège burlesque [Primo or Secondo]", None),
 ("C", DU, "RACH", "Scherzo No 2 [Primo or Secondo] from Six morceaux Op. 11", None),
 ("C", VN, "DVO", "Allegro appassionato No 3 in B♭ major from Romantické kusy [Romantic pieces] Op. 75 / B 150", "B♭ Major"),
 ("C", VN, "SME", "Moderato 1st movement from Z domoviny [From the homeland] JB 1:118", None),
 ("C", FL, "FAU", "Fantaisie Op. 79", None),
 ("C", FL, "MOU", "Pan et les bergers 1st movement from La flûte de Pan Op. 15", None),
 ("C", CL, "SCHUM", "Nicht schnell No 1 or Nicht schnell No 3 from Drei Romanzen [3 romances] Op. 94", None),
 ("C", CL, "SCHUM", "Zart und mit Ausdruck No 1 from Fantasiestücke [Fantasy pieces] Op. 73", None),
 ("D", DU, "BEN", "Jamaican rumba [Primo or Secondo]", None),
 ("D", DU, "DEB", "En bateau [Sailing] No 1 [Primo or Secondo] from Petite suite", None),
 ("D", DU, "RAV", "Laideronnette, Impératrice des Pagodes [Little ugly girl, Empress of the Pagodas] No 3 [Primo or Secondo] from Ma mère l'oye [Mother Goose]", None),
 ("D", DU, "VW", "Fantasia on Greensleeves [Primo or Secondo]", None),
 ("D", VN, "FAL", "El paño moruno [The Moorish cloth] No 1 from Suite populaire espagnole [Spanish popular suite]", None),
 ("D", VN, "STR", "Introduzione [Introduction] from Suite italienne [version for violin and piano]", None),
 ("D", FL, "COO", "Allegro moderato 1st movement from Sonatina", None),
 ("D", FL, "FOO", "Mélodie (Andantino con moto) No 2 from Three pieces Op. 31", None),
 ("D", CL, "ARN", "Allegro con brio 1st movement from Sonatina Op. 29", None),
 ("D", CL, "FIN", "Carol No 3 from 5 Bagatelles Op. 23", None),
]
G8 = [
 ("B", DU, "MOZ", "Andante mit Variationen in G major [Primo or Secondo] K 501", "G Major"),
 ("B", DU, "MOZ", "Allegro 1st movement from Sonata in C major [Primo or Secondo] K 521", "C Major"),
 ("B", DU, "SCHUB", "Rondo in D major [Primo or Secondo] Op. 138 / D 608", "D Major"),
 ("B", DU, "WEB", "Allegro in C major No 2 [Primo] from Huit pièces [Eight pieces] Op. 60", "C Major"),
 ("B", VN, "MOZ", "Allegro con spirito 1st movement from Sonata in G major K 301 (293a)", "G Major"),
 ("B", VN, "MOZ", "Allegro moderato 1st movement from Sonata in B♭ major K 378 (317d)", "B♭ Major"),
 ("B", VN, "MOZ", "Allegro 1st movement from Sonata in F major K 376 (374d)", "F Major"),
 ("B", VN, "BEE", "Tema con variazioni 2nd movement from Sonata in D major Op. 12 No 1", "D Major"),
 ("B", VN, "BEE", "Allegro 1st movement from Sonata in A major Op. 30 No 1", "A Major"),
 ("B", VN, "SCHUB", "Allegro moderato 4th movement from Sonatina in G minor Op. post. 137 No 3 / D 408", "G Minor"),
 ("B", FL, "JSB", "Allegro moderato 1st movement from Sonata in E♭ major BWV 1031 (Henle)", "E♭ Major"),
 ("B", FL, "HIN", "Sehr lebhaft 3rd movement from Sonata for flute and piano", None),
 ("B", FL, "HYD", "Allegro giocoso 1st movement from Sonata in G minor for flute and piano", "G Minor"),
 ("B", FL, "HOF", "Allegro 1st movement from Sonata in C major Op. 13", "C Major"),
 ("B", FL, "MOZ", "Andante 1st movement from Sonata in A major K 12 [originally for violin]", "A Major"),
 ("B", CL, "BRA", "Allegretto grazioso 3rd movement from Sonata No 1 in F minor Op. 120 No 1", "F Minor"),
 ("B", CL, "POU", "Allegro tristamente 1st movement from Sonata Schmidt 184", None),
 ("B", CL, "SS", "Molto allegro 4th movement from Sonata in E♭ major Op. 167", "E♭ Major"),
 ("C", DU, "BIZ", "Le bal [The ball] No 12 [Primo or Secondo] from Jeux d'enfants [Children's games] Op. 22", None),
 ("C", DU, "BRA", "Hungarian dance (Allegro molto) No 1 in G minor for piano four hands [Primo] from Hungarian dances WoO 1", "G Minor"),
 ("C", DU, "DVO", "Allegro vivace No 5 in A major [Primo or Secondo] from Slovanské tance [Slavonic dances] Op. 46 / B 78", "A Major"),
 ("C", DU, "FAU", "Pas espagnol No 6 [Primo or Secondo] from Dolly Op. 56", None),
 ("C", VN, "GRI", "Allegretto espressivo alla romanza 2nd movement from Sonata No 3 in C minor Op. 45", "C Minor"),
 ("C", VN, "KRE", "Praeludium and Allegro", None),
 ("C", FL, "POU", "Allegro malinconico 1st movement from Sonata Schmidt 164", None),
 ("C", CL, "GAD", "Allegro vivace No 2 from Fantasiestücke [Fantasy pieces] Op. 43", None),
 ("C", CL, "SCHUM", "Lebhaft, leicht No 2 from Fantasiestücke [Fantasy pieces] Op. 73", None),
 ("C", CL, "SCHUM", "Einfach, innig No 2 from Drei Romanzen [3 Romances] Op. 94", None),
 ("D", DU, "BER", "Palm court waltz [Primo or Secondo] Op. 81/2a", None),
 ("D", DU, "DEB", "Marche écossaise sur un thème populaire (Marche des anciens comtes de Ross) [Scottish march on a popular theme (The Earl of Ross march)] [Primo or Secondo]", None),
 ("D", DU, "HIN", "Stürmisch No 7 [Primo or Secondo] from Walzer für Klavier vierhändig Op. 6 (1916)", None),
 ("D", DU, "RAV", "Les entretiens de la Belle et de la Bête [Conversations of Beauty and the Beast] No 4 [Primo or Secondo] from Ma mère l'oye [Mother Goose]", None),
 ("D", DU, "WHI", "Playtime No 4 [Primo or Secondo] from Suite Colette", None),
 ("D", VN, "BAR", "Poargă românească [Romanian polka] No 5 and Mărunțel [Fast dance] No 6 from Romanian folk dances for violin and piano", None),
 ("D", VN, "STR", "Gavotte from Suite italienne [version for violin and piano]", None),
 ("D", FL, "BER", "Allegro moderato 1st movement from Sonatina Op. 13", None),
 ("D", FL, "FOO", "Aubade villageoise No 1 from Three Pieces Op. 31", None),
 ("D", CL, "HOL", "Ballad for clarinet and piano", None),
 ("D", CL, "HOR", "Lento, quasi andante 2nd movement from Sonatina", None),
]
ENS = {DU: "Duet ensemble", VN: "Ensemble with violin", FL: "Ensemble with flute", CL: "Ensemble with clarinet"}
def third(t):
    s = t.lower()
    for k, v in (("variation", "Variation form"), ("march", "March character"), ("rondo", "Rondo form"),
                 ("dance", "Dance character"), ("rumba", "Dance character"), ("waltz", "Dance character"), ("walzer", "Dance character"),
                 ("gavotte", "Dance character"), ("polka", "Dance character"), ("scherzo", "Scherzo character"),
                 ("sonat", "Sonata movement"), ("suite", "Suite movement")):
        if k in s: return v
    return "Character piece"
def rows(lst):
    out = []
    for sub, w, ck, t, key in lst:
        c, nat, era = C[ck]
        out.append({"l": "Collab", "s": "Manual", "sub": sub, "with": w, "c": c, "t": t, "nat": nat, "era": era,
                    "key": key or "Variable", "focus": [ENS[w], "Balance between parts", third(t)]})
    return out
def once(s, a, b, what):
    n = s.count(a)
    if n != 1: sys.exit(f"STOP: {what}: found {n} times")
    return s.replace(a, b)
J = lambda o: json.dumps(o, ensure_ascii=False)
WANT = {7: (33, {"B": 13, "C": 10, "D": 10}), 8: (39, {"B": 18, "C": 10, "D": 11})}
for g, lst in ((7, G7), (8, G8)):
    R = rows(lst)
    tot, per = WANT[g]
    assert len(R) == tot and all(sum(r["sub"] == k for r in R) == v for k, v in per.items())
    assert len({(r["c"], r["t"]) for r in R}) == tot
    # --- data file
    p = f"G{g}/data_g{g}.js"; s = io.open(p, encoding="utf8").read()
    if '"Collab"' in s: sys.exit(f"STOP: {p} already has Collab rows")
    i = s.rindex("];")
    blk = f"\n  // ─── COLLABORATIVE PIANO (Piano Syllabus 2026 p. {73 if g == 7 else 76}): {tot} works. \"sub\" = the list the work replaces; \"with\" = the instruments ───\n"
    for r in R:
        d = {"g": g, "type": "General"}; d.update(r)
        blk += "  " + J(d) + ",\n"
    s = s[:i].rstrip("\n") + "\n" + blk + "\n" + s[i:]
    io.open(p, "w", encoding="utf8").write(s)
    # --- page
    p = f"G{g}/piano-repertoire_g{g}.html"; s = io.open(p, encoding="utf8").read()
    if '"l": "Collab"' in s: sys.exit(f"STOP: {p} already has Collab rows")
    a = s.index(f"const DATA_G{g} = ["); i = s.index("\n];", a)
    blk = f"\n  // --- COLLABORATIVE PIANO (syllabus p. {73 if g == 7 else 76}) ---\n" + "".join("  " + J(r) + ",\n" for r in R)
    s = s[:i] + "\n" + blk.rstrip("\n") + s[i:]
    s = once(s, 'const GENERAL_LISTS = ["A", "B", "C", "D"];', 'const GENERAL_LISTS = ["A", "B", "C", "D", "Collab"];', "GENERAL_LISTS")
    s = once(s, '                if (l === "Manual") return "Manual";\n                return `List ${l}`;',
             '                if (l === "Manual") return "Manual";\n                if (l === "Collab") return "Collab";\n                return `List ${l}`;', "listLabel")
    s = once(s, '                            {/* Era filter chips */}',
             '                            {activeList === "Collab" && <p className="text-xs text-slate-600 mb-2 leading-snug">Works for the collaborative exam: piano duet, or piano with violin, flute or clarinet. You play two: one in place of your List B piece and one in place of your List C or List D piece. Both are for the same instruments and with the same partner. In a duet, play the part named in [ ].</p>}\n\n                            {/* Era filter chips */}', "era chips")
    chip = ("{p.s && <span className=\"font-bold px-2.5 py-0.5 rounded-full\" style={{fontSize:12,lineHeight:'18px',background:'#ebebf4',color:'#26296b'}}>{pbSeriesLabel(p.s)}</span>}")
    add = ("\n                                            {p.with && <span className=\"font-bold px-2.5 py-0.5 rounded-full\" style={{fontSize:12,lineHeight:'18px',background:'#f5f3ff',color:'#5b21b6'}}>{p.with}</span>}"
           "\n                                            {p.sub && <span className=\"font-bold px-2.5 py-0.5 rounded-full\" style={{fontSize:12,lineHeight:'18px',background:p.sub==='B'?'#fffbeb':p.sub==='C'?'#eff6ff':'#f0fdf4',color:p.sub==='B'?'#92400e':p.sub==='C'?'#1e40af':'#065f46'}}>In place of List {p.sub}</span>}")
    s = once(s, chip, chip + add, "chips")
    ns = f"<h2>Collaborative piano — {tot} works</h2><ul>\n" + "".join(
        f"<li><strong>{r['c']}</strong> — {r['t']} ({r['with'].lower()}; in place of List {r['sub']}) ({r['era']}, {r['nat']})</li>\n" for r in R) + "</ul>\n"
    s = once(s, "</ul>\n</div>\n</noscript>", "</ul>\n" + ns + "</div>\n</noscript>", "noscript")
    io.open(p, "w", encoding="utf8").write(s)
    print(f"G{g}: {tot} collaborative works added", per)
