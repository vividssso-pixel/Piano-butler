#!/usr/bin/env python3
# Tone / semitone in the drills app's English (her 12 Dec 00:34, relayed by the Director: "훌 하프 말고 톤 세미톤으로 통일해줘").
# Rewrites drills.src.html in place: every English step word a student or teacher sees becomes tone / semitone (T / S), as the
# Handbook (p. 75 "T = tone ... S = semitone") and Learn S1 already say. Leaves code identifiers, data keys, drill ids, URLs,
# storage keys, comments, the Korean text, the search aliases, and the scale name "whole-tone" untouched.
#   python3 transform.py <drills.src.html> [report.txt]
import re, sys, collections
P = sys.argv[1]
s = open(P, encoding='utf-8').read()
orig = s
log = collections.Counter()

def sub_exact(old, new, count=None):
    global s
    n = s.count(old)
    if n == 0: raise SystemExit('not found: ' + old)
    if count is not None and n != count: raise SystemExit('count %d != %d: %s' % (n, count, old))
    s = s.replace(old, new); log[(old, new)] += n

# 1. Exact strings (code-built labels, single-word labels, letters), checked one by one.
EXACT = [
  # Scales drill (SSC): the labels under the keys and the step words
  ("const stepWord = (d) => SSC_STEPS[d] === 'half' ? t('half', '반') : t('whole', '온');",
   "const stepWord = (d) => SSC_STEPS[d] === 'half' ? t('semitone', '반') : t('tone', '온');"),
  ("const SSC_SW = { whole: () => t('Whole step', '온음'), half: () => t('Half step', '반음') };",
   "const SSC_SW = { whole: () => t('Tone', '온음'), half: () => t('Semitone', '반음') };"),
  ("{half ? t('half', '반') : t('whole', '온')}</text>", "{half ? t('semitone', '반') : t('tone', '온')}</text>"),
  ("sw = (w) => (ko ? 16 : w === 'half' ? 23 : 36) * SF / 12;", "sw = (w) => (ko ? 16 : w === 'half' ? 44 : 26) * SF / 12;"),
  ("{s === 'half' ? t('half', '반') : t('whole', '온')}</span>", "{s === 'half' ? t('semitone', '반') : t('tone', '온')}</span>"),
  ("t('Not that key: the next step is a ' + (SSC_STEPS[next - 1] === 'half' ? 'half' : 'whole') + ' step.'",
   "t('Not that key: the next step is a ' + (SSC_STEPS[next - 1] === 'half' ? 'semitone' : 'tone') + '.'"),
  ("{steps[i] === 'H' ? 'half' : 'whole'}</span>", "{steps[i] === 'H' ? 'semitone' : 'tone'}</span>"),
  ("{(n === 2 ? 'whole' : 'half') + (d > 0 ? ' up' : ' down')}", "{(n === 2 ? 'tone' : 'semitone') + (d > 0 ? ' up' : ' down')}"),
  ("{x === 'W' ? t('whole', '온') : t('half', '반')}</button>", "{x === 'W' ? t('tone', '온') : t('semitone', '반')}</button>"),
  # the tones chapter's drawn step lines
  ("t('half', '반'), PEN_C", "t('semitone', '반'), PEN_C"),
  ("'Half step or whole step?': '반음일까, 온음일까?'", "'Semitone or tone?': '반음일까, 온음일까?'"),
  ("'Half or whole?'", "'Semitone or tone?'"),
  # answers drawn as letters in the printed pages: H / W -> S / T (display only; the state keeps 'H' / 'W')
  ("['E', 'B'].includes(TN_WL[(S0 + i) % 7]) ? 'H' : 'W');", "['E', 'B'].includes(TN_WL[(S0 + i) % 7]) ? 'S' : 'T');"),
  ("['E', 'B'].includes(TN_WL[(S0 + i) % 7]) ? 'H' : 'W').join(' ');", "['E', 'B'].includes(TN_WL[(S0 + i) % 7]) ? 'S' : 'T').join(' ');"),
  ('title="H or W, from C to C" how="Under each pair of white neighbours, write H for a half step or W for a whole step.',
   'title="S or T, from C to C" how="Under each pair of white neighbours, write S for a semitone or T for a tone.'),
  # pairs of names said as one (would read "semitone, semitone" after the general pass)
  ("t('a half step (a semitone)', '반음 (반음)') : t('a whole step (a tone)', '온음 (온음)')", "t('a semitone', '반음 (반음)') : t('a tone', '온음 (온음)')"),
  ("t('Half step · semitone', '반음 · 반음')", "t('Semitone', '반음 · 반음')"),
  ("t('Whole step · tone', '온음 · 온음')", "t('Tone', '온음 · 온음')"),
  ("'1 semitone (half step)'", "'1 semitone'"), ("'2 semitones = 1 tone (whole step)'", "'2 semitones = 1 tone'"),
  ("t('T = tone (whole step). S = semitone (half step).'", "t('T = tone. S = semitone.'"),
  ("t('1 half step = a semitone', '반음 1개 = 반음')", "t('1 semitone', '반음 1개 = 반음')"),
  ("t('2 half steps = a whole step = a tone', '반음 2개 = 온음 = 온음')", "t('2 semitones = a tone', '반음 2개 = 온음 = 온음')"),
  ("t('a half step = a semitone', '반음 = 반음')", "t('a semitone: the very next key', '반음 = 반음')"),
  ("t('a whole step = a tone', '온음 = 온음')", "t('a tone: two semitones', '온음 = 온음')"),
  ("t('A half step: a semitone', '반음: 반음')", "t('A semitone', '반음: 반음')"),
  ("t('A whole step: a tone', '온음: 온음')", "t('A tone', '온음: 온음')"),
  ('title="A half step: a semitone"', 'title="A semitone"'), ('title="A whole step: a tone"', 'title="A tone"'),
  ("""<>A <b>semitone</b> is a <b>half step</b>: to the very next key. A <b>tone</b> is a <b>whole step</b>: two half steps.""",
   """<>A <b>semitone</b> is the step to the very next key. A <b>tone</b> is two semitones."""),
  ("""<>Two half steps make a <b>whole step</b>: <b>one key</b> in between. Its other name is a <b>tone</b>.""",
   """<>Two semitones make a <b>tone</b>: <b>one key</b> in between."""),
  ("""Play each pair and say "half step, semitone" or "whole step, to""", """Play each pair and say "semitone" or "to"""),
  ("""The book teaches both pairs of names, semitone and tone, half step and whole step; either is right.""",
   """The app says semitone and tone (S and T), as the Handbook does; a student who says half step and whole step means the same."""),
  ("C to C♯ is a semitone. Its other name is a half step.'", "C to C♯ is a semitone.'"),
  ("E to F♯ is a tone too. Also called a whole step.'", "E to F♯ is a tone too.'"),
  ("whole, whole, half, whole, whole, whole, half. The two half steps", "tone, tone, semitone, tone, tone, tone, semitone. The two semitones"),
  ("whole and half steps in the pattern T T S T T T S.", "tones and semitones in the pattern T T S T T T S."),
  ("so it’s called the <b>tritone</b>", None),   # marker only (see the general rule for "whole tones")
]
for old, new in EXACT:
    if new is None: continue
    sub_exact(old, new)
# the semitone glossary row: the second column ("half step") was the other name; it goes, the row keeps Semitone · S · 1 key
sub_exact("[[t('Semitone', '반음'), t('half step', '하프 스텝'), 'S', t('1 key', '건반 1칸')], [t('Tone', '온음'), t('whole step', '홀 스텝'), 'T', t('2 keys', '건반 2칸')]]",
          "[[t('Semitone', '반음'), t('the very next key', '하프 스텝'), 'S', t('1 key', '건반 1칸')], [t('Tone', '온음'), t('two semitones', '홀 스텝'), 'T', t('2 keys', '건반 2칸')]]")


# 1b. The step recipes spelled out in words ("whole, whole, half, ..."): each word becomes tone / semitone, capital kept.
def recipe(m):
    def w(x):
        y = 'tone' if x.lower() == 'whole' else 'semitone'
        return y.capitalize() if x[0].isupper() else y
    return re.sub(r'[Ww]hole|[Hh]alf', lambda k: w(k.group(0)), m.group(0))
s, n = re.subn(r"\b(?:[Ww]hole|[Hh]alf)(?:,(?:\s|\{'[  ]'\})*(?:whole|half)){6}\b", recipe, s); log[('recipe whole/half x7', 'tone/semitone')] += n
sub_exact("tcAns('YOUR TURN', [SSC_STEPS.join(', '),", "tcAns('YOUR TURN', [SSC_STEPS.map((x) => x === 'half' ? 'semitone' : 'tone').join(', '),")

sub_exact("naming each step: whole, whole, <b>half</b>, whole, whole, whole, <b>half</b>.", "naming each step: tone, tone, <b>semitone</b>, tone, tone, tone, <b>semitone</b>.")
sub_exact("So 6 to 7 is whole and 7 to 8 is half, as the major scale asks.", "So 6 to 7 is a tone and 7 to 8 is a semitone, as the major scale asks.")

# level names, page titles and lines that say the two words (every copy, so the label lookups stay in step)
s = s.replace('Whole or half?', 'Tone or semitone?'); log[('Whole or half?', 'Tone or semitone?')] += 1
for old, new in [
  ("Circle whole or half for the two dotted keys.", "Circle tone or semitone for the two dotted keys."),
  ("'Tone or semitone? Circle one.'", "'Tone or semitone? Circle one.'"),
  ("the child says whole or half.", "the child says tone or semitone."),
  ("saying whole or half between each pair of keys.", "saying tone or semitone between each pair of keys."),
  ("half ? t('half', '반') : t('whole', '온'), { size: 9", "half ? t('semitone', '반') : t('tone', '온'), { size: 9"),
  # the build drill's row of step words: "semitone" is longer than "half", so the English row is a size smaller to stay on one line in Learn's drill window (Korean unchanged)
  ("fontSize:pixel ? 9 : 13,fontWeight:800,color:pixel ? '#f6f6fb' : BK.muted}}>{SSC_STEPS.map((s, i) => <span key={i} style={{color:i < done.length - 1 ? (s === 'half' ? BK.coral : BK.ink) : 'rgba(38,41,107,0.35)',margin:'0 3px'}}>",
   "fontSize:pixel ? 9 : LANG === 'ko' ? 13 : 12,fontWeight:800,color:pixel ? '#f6f6fb' : BK.muted}}>{SSC_STEPS.map((s, i) => <span key={i} style={{color:i < done.length - 1 ? (s === 'half' ? BK.coral : BK.ink) : 'rgba(38,41,107,0.35)',margin:LANG === 'ko' ? '0 3px' : '0 2px'}}>"),
  ("{t('All half', '모두 반음')}", "{t('All semitones', '모두 반음')}"),
  ("{sdyCircle(['whole', 'half'], ex ? ans : null, false, 30)}", "{sdyCircle(['tone', 'semitone'], ex ? (ans === 'half' ? 'semitone' : 'tone') : null, false, 30)}"),
  ("{sdyCircle(['whole', 'half'], null, false, 16)}", "{sdyCircle(['tone', 'semitone'], null, false, 16)}"),
]:
    if old == new: continue
    sub_exact(old, new)

# 2. General pass on the remaining English: whole lines are scanned, comments and protected spans are kept.
GEN = [
  # said as a pair, or a definition that would read "a semitone is a semitone"
  (r'\bThe half step = semitone', 'The semitone'), (r'\bThe whole step = tone', 'The tone'),
  (r'\bHalf step = semitone', 'Semitone'), (r'\bWhole step = tone', 'Tone'),
  (r'\bHalf step \((?:a )?semitone\)', 'Semitone'), (r'\bhalf step \((?:a )?semitone\)', 'semitone'),
  (r'\bWhole step \((?:a )?tone\)', 'Tone'), (r'\bwhole step \((?:a )?tone\)', 'tone'),
  (r'a half step is a semitone, a whole step is a tone', 'a semitone is the very next key, a tone is two semitones'),
  (r'A semitone is a half step: ', 'A semitone is '), (r'A tone is a whole step: two half steps', 'A tone is two semitones'),
  (r'\bhalf and whole steps\b', 'semitones and tones'), (r'\bHalf and whole steps\b', 'Semitones and tones'),
  (r'\bWhole and half steps\b', 'Tones and semitones'), (r'\bwhole and half steps\b', 'tones and semitones'),
  (r'\bHalf-step walk', 'Semitone walk'), (r'\bhalf-step walk', 'semitone walk'),
  (r'\bHalf steps\b', 'Semitones'), (r'\bhalf steps\b', 'semitones'), (r'\bHALF STEPS?\b', 'SEMITONE'),
  (r'\bHalf step\b', 'Semitone'), (r'\bhalf step\b', 'semitone'),
  (r'\bWhole steps\b', 'Tones'), (r'\bwhole steps\b', 'tones'), (r'\bWHOLE STEPS?\b', 'TONE'),
  (r'\bWhole step\b', 'Tone'), (r'\bwhole step\b', 'tone'),
  (r'\bthree whole tones\b', 'three tones'), (r'\bwith whole tones only\b', 'with tones only'),
]
PROTECT = [r'tone-and-a-half step', r'who says half step and whole step', r'"(?:semitone|tone)", room: "tones", en: \[[^\]]*\]', r"'tones': '[^']*'", r"'half-step'", r'"half-step"', r'half-step-']
lines = s.split('\n')
changed = []
for i, L in enumerate(lines):
    if not re.search(r'(?i)half|whole', L): continue
    # cut off a // comment that starts outside quotes (a line that is only a comment is kept whole)
    st = L.lstrip()
    if st.startswith('//') or st.startswith('/*') or st.startswith('*'): continue
    cut = len(L)
    for m in re.finditer(r'(?<![:"\'/])//\s', L):
        pre = L[:m.start()]
        if pre.count("'") % 2 == 0 and pre.count('"') % 2 == 0 and pre.count('`') % 2 == 0: cut = m.start(); break
    head, tail = L[:cut], L[cut:]
    keep = {}
    def hide(m):
        k = '\x00%d\x00' % len(keep); keep[k] = m.group(0); return k
    for p in PROTECT: head = re.sub(p, hide, head)
    new = head
    for a, b in GEN:
        new2, n = re.subn(a, b, new)
        if n: log[(a, b)] += n; new = new2
    for k, v in keep.items(): new = new.replace(k, v)
    if new + tail != L:
        # "a semitone" / "an" check: "a whole step" -> "a tone" is fine; "a half step" -> "a semitone" is fine
        lines[i] = new + tail; changed.append(i + 1)
s = '\n'.join(lines)
# tautologies left by the pass
bad = re.findall(r'(?i)semitone[^.\'"<]{0,12}semitone|\btone[: ,=]+a tone\b|\ba tone is a tone\b|semitone is a semitone', s)
# 3. Lines the general pass leaves saying one name twice, and the last plain-English step words
sub_exact("Its other name is a <b>semitone</b> (<i>semi</i> means half).", "(<i>Semi</i> means half.)")
sub_exact("<><b>Half or whole?</b> Play each pair", "<><b>Semitone or tone?</b> Play each pair")
sub_exact("fontSize:14,fontWeight:800,color:BK.ink,lineHeight:1.1,paddingTop:4}}>\n    <span>whole</span><span>half</span></div>)}", "fontSize:12,fontWeight:800,color:BK.ink,lineHeight:1.1,paddingTop:4}}>\n    <span>tone</span><span>semitone</span></div>)}")
sub_exact("the child sings or says whole or half at every step", "the child sings or says tone or semitone at every step")
sub_exact('how="Under each two notes, circle whole or half: C to C,', 'how="Under each two notes, circle tone or semitone: C to C,')
bad = re.findall(r'(?i)semitone[^.\'"<]{0,12}semitone|\btone[: ,=]+a tone\b|\ba tone is a tone\b|semitone is a semitone|other name is a <b>(?:semi)?tone</b>', s)
open(P, 'w', encoding='utf-8').write(s)
rep = sys.argv[2] if len(sys.argv) > 2 else None
if rep:
    with open(rep, 'w', encoding='utf-8') as f:
        for (a, b), n in sorted(log.items(), key=lambda x: -x[1]): f.write('%4d  %s  ->  %s\n' % (n, a, b))
        f.write('\nlines changed by the general pass: %d\n' % len(changed))
        f.write('possible tautologies: %r\n' % bad)
print('exact + general done; lines changed by general pass:', len(changed), '; tautology hits:', len(bad))
