#!/usr/bin/env python3
# p42 (her 24 Dec 18:31 "훨씬 구성이 낫다 계속 가줘"; on top of e7af4a9): the same page wherever a child meets an ear test.
# After part 2 the ear-training pages and every mock exam chose by ear, but two places still asked the old way (tap the
# rhythm, find the notes on the keys): the house's ear rooms under "Practise here", and the ear drills' own pages
# ("Play the game" in a room, the drill opened from the map). A child practised one way and was examined another.
#   - an ear drill's questions are the choosing pages wherever the drill is opened (EarQCx around the question in DrillEngine;
#     the round on the drill's own page stays ten, as every drill's)
#   - the house's ear rooms: "Practise here" asks one question the test's own way, shows its result, then "Another one"
#   - the rooms' "Practise:" lines say what the page asks now
# Not changed: the lessons (the Learn tab's own pads, where the hand learns to clap along), the Prelim beat test (a tap),
# the Grade 7-8 memory tests (played from memory).
# Usage: python3 p42.py drills.src.html      (then tools/precompile.js)
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = open(P, encoding='utf-8').read()
n0 = len(s)
def rep(old, new, count=1):
    global s
    c = s.count(old)
    if c != count:
        raise SystemExit('p42: expected %d of %r, found %d' % (count, old[:90], c))
    s = s.replace(old, new)

# 1. an ear drill asks the same way everywhere
rep("""const LESSON_TOTAL = 10;""", """// p42: an ear drill's questions are the listen-and-choose pages wherever the drill is opened (ear ladders 1; anywhere else 2: the round stays ten there)
const EAR_DRILL_IDS = ['ear-prep', 'listen-sing', 'listen-write', 'listen-23', 'listen-3', 'listen-4', 'listen-5', 'listen-6', 'listen-7', 'listen-8'];
function EarQCx({ on, children }) { const cx = React.useContext(PbEarCx); return <PbEarCx.Provider value={cx || (on ? 2 : null)}>{children}</PbEarCx.Provider>; }
const LESSON_TOTAL = 10;""")
rep("""<Q q={q} level={lv} given={given} locked={phase !== 'ask'} onAnswer={answer} pixel={isGame} stats={{ correct, asked, streak }} fbAbove />""",
    """<EarQCx on={EAR_DRILL_IDS.includes(drill.id)}><Q q={q} level={lv} given={given} locked={phase !== 'ask'} onAnswer={answer} pixel={isGame} stats={{ correct, asked, streak }} fbAbove /></EarQCx>""")
rep("""<Q q={q} level={lv} given={given} locked={phase !== 'ask'} onAnswer={answer} pixel={isGame} stats={{ correct, asked, streak }} />""",
    """<EarQCx on={EAR_DRILL_IDS.includes(drill.id)}><Q q={q} level={lv} given={given} locked={phase !== 'ask'} onAnswer={answer} pixel={isGame} stats={{ correct, asked, streak }} /></EarQCx>""")

# 2. the house's ear rooms practise the test's own way: one question, its result, another one
rep("""const auralFixed = (id) => id.startsWith('q:') ? Math.random() : AURAL_PADS[id][2]();""",
    """const auralFixed = (id) => id.startsWith('q:') ? Math.random() : AURAL_PADS[id][2]();
function AuralPractice({ id, onResult }) {   // p42: as the mock exam asks it, with new music each time
  const [n, setN] = useState(0), [got, setGot] = useState(false), fx = useMemo(() => auralFixed(id), [id, n]);
  return <div data-aural-practice={id}>
    <PbEarCx.Provider value={1}><div key={n}>{auralPad(id, fx, (r) => { if (got) return; setGot(true); if (onResult) onResult(r); })}</div></PbEarCx.Provider>
    {got && lwRow(<button type="button" className="ghost-btn" style={lwBtn} data-aural-more="" onClick={() => { stopClicks(); setGot(false); setN(n + 1); }}>{t('▶ Another one', '▶ 하나 더')}</button>)}
  </div>;
}""")
rep("""<L4Ladder test={L4_LADDER_OF[g][x.game[1]]}/> : auralPad(x.id, undefined, log(x.id))}</div>}""",
    """<L4Ladder test={L4_LADDER_OF[g][x.game[1]]}/> : <AuralPractice id={x.id} onResult={log(x.id)}/>}</div>}""")

# 3. the rooms' "Practise:" lines say what the page asks now
rep("""how: 'Hum it out loud first, then find it on the keys: the key tells you if you were right.', howko: '먼저 소리 내어 흥얼거리고, 그다음 건반에서 찾아요. 건반이 맞았는지 알려 줘요.',""",
    """how: 'Hum the home note out loud. Then hear three sounds and choose yours.', howko: '집 음을 소리 내어 흥얼거려요. 그다음 세 소리를 듣고 내 소리를 골라요.',""")
rep("""how: 'Listen both times without clapping and count inside. Start with one bar, then two, then all four, like the test.', howko: '두 번 다 손뼉 치지 말고 속으로 세며 들어요. 한 마디, 두 마디, 그다음 네 마디 전부, 시험처럼.',""",
    """how: 'Listen without clapping and count inside. Then clap it, and choose the rhythm you clapped.', howko: '손뼉 치지 말고 속으로 세며 들어요. 그다음 따라 치고, 내가 친 리듬을 골라요.',""")
rep("""how: 'Sing it on "la" out loud, then play it: each right key lights up, so you know your voice was right.', howko: '"라"로 소리 내어 부르고, 그다음 쳐요. 맞는 건반마다 불이 들어와서 목소리가 맞았는지 알 수 있어요.',""",
    """how: 'Sing it on "la" out loud. Then hear three tunes and choose the one you sang.', howko: '"라"로 소리 내어 불러요. 그다음 세 선율을 듣고 내가 부른 것을 골라요.',""")
rep("""how: 'Listen once, then tap it back with the clicks. The notes show after your try.', howko: '한 번 듣고, 클릭에 맞춰 따라 쳐요. 음표는 친 다음에 보여요.',""",
    """how: 'Listen once and clap it back. Then choose the rhythm you clapped.', howko: '한 번 듣고 따라 쳐요. 그다음 내가 친 리듬을 골라요.',""")
rep("""how: 'Hear the tune, then "one note at a time" waits on each note: sing it out loud, then find it on the keys.', howko: '선율을 듣고, "한 음씩"을 누르면 음마다 기다려 줘요. 소리 내어 부르고, 건반에서 찾아요.',""",
    """how: 'Hear the tune and sing it back out loud. Then hear three tunes and choose the one you sang.', howko: '선율을 듣고 소리 내어 따라 불러요. 그다음 세 선율을 듣고 내가 부른 것을 골라요.',""")
rep("""? ['Listen both times without clapping, counting inside, then tap it back.', '두 번 다 손뼉 치지 말고 속으로 세며 듣고, 그다음 따라 쳐요.']""",
    """? ['Listen without clapping, counting inside. Then clap it, and choose the rhythm you clapped.', '손뼉 치지 말고 속으로 세며 들어요. 그다음 따라 치고, 내가 친 리듬을 골라요.']""")

# 4. the Beginner room's fifth warm-up says what its page asks now (it is the three-sounds page since part 2)
rep("""{"en": "Find the note", "ko": "음 찾기", "exam": "Hear a note, then find it on the keys.", "examko": "음을 듣고 건반에서 찾아요.", "dr": ["ear-prep", 5, "Find the note"]}""",
    """{"en": "Which note was it?", "ko": "어느 음이었을까요?", "exam": "Hear a note and sing it. Then hear three sounds and choose yours.", "examko": "음을 듣고 불러요. 그다음 세 소리를 듣고 내 소리를 골라요.", "dr": ["ear-prep", 5, "Find the note"]}""")

# 5. the home note and "Which note was it?" show their own result (three sounds), so the frame's second line goes
rep("""|ikey|d1|d2|tbroken|tbm|tq|xsing|sing|dyad|any|two|mid|tri)$/.test(q.kind || '')) return null;   // p32: the pad shows its own result""",
    """|ikey|d1|d2|tbroken|tbm|tq|xsing|sing|dyad|any|two|mid|tri)$/.test(q.kind || '')) return null;   // p32: the pad shows its own result
  if (!isGame && q && drill && EAR_DRILL_IDS.includes(drill.id) && /^(home|find)$/.test(q.kind || '')) return null;   // p42: these two are the three-sounds page""")

# 6. level names that still said "then play it" / "then find them" (shown on the drill's own page and in the records)
rep("""label: 'Sing a longer tune, then play it', kind: 'sing', time: 60 },""", """label: 'Sing a longer tune back', kind: 'sing', time: 60 },""", 2)
rep("""'Sing a longer tune, then play it': '더 긴 선율 부르고 치기'""", """'Sing a longer tune back': '더 긴 선율 따라 부르기'""")
rep("""en: 'Sing three notes back, then find them', ko: '세 음을 따라 부르고 찾기',""", """en: 'Sing three notes back', ko: '세 음 따라 부르기',""")
rep("""en: 'Sing five or six notes back, then find them', ko: '다섯~여섯 음을 따라 부르고 찾기',""", """en: 'Sing five or six notes back', ko: '다섯~여섯 음 따라 부르기',""")
rep("""en: 'Sing a tune back with its rhythm, then play it', ko: '리듬까지 따라 부르고 치기',""", """en: 'Sing a tune back with its rhythm', ko: '리듬까지 따라 부르기',""")

open(P, 'w', encoding='utf-8').write(s)
print('p42 ok: %d -> %d chars' % (n0, len(s)))
