#!/usr/bin/env python3
"""p60: every ear question in plain words (her 26 Dec 2026 01:19, testing on the iPad: "무슨 말인지 모르겠데 이문제"). On p59.
"Sing up from 1 to the second note. Which one is it?" becomes "The first note is 1. What number is the second?". The same pattern for the rest:
first what you hear, then what to do. No "keynote", "interval" or "triad" as the whole of a question. Answers, sounds and levels unchanged."""
import io, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(F, encoding='utf-8', newline='').read()
if 'What number is the second?' in s: sys.exit('already applied')
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('expected %d, found %d: %r' % (n, s.count(a), a[:90]))
    s = s.replace(a, b)
# intervals
rep("t('Sing up from ' + l4Deg(0) + ' to the second note. Which one is it?', '1부터 두 번째 음까지 올라가며 불러요. 몇 번째 음일까요?')", "t('The first note is ' + l4Deg(0) + '. What number is the second?', '첫 음이 ' + l4Deg(0) + '이면, 두 번째 음은 몇 번일까요?')")
FAR = "t('How far up is the second note?', '두 번째 음은 몇 도 위일까요?')"
rep("t('Sing up to the second note. Which interval is it?', '두 번째 음까지 올라가며 불러요. 어떤 음정일까요?')", FAR)
rep("t('How far above the keynote?', '으뜸음 위로 몇 도일까요?')", FAR)
rep("t('Which interval above the keynote?', '으뜸음 위로 몇 도일까요?')", FAR, 2)
rep("<div style={actTitle}>{t('Major or minor: any interval', '장조든 단조든: 어떤 음정이든')}</div>", "<div style={actTitle}><EarOr ear={" + FAR + "}>{t('Major or minor: any interval', '장조든 단조든: 어떤 음정이든')}</EarOr></div>")
# listen, sing, choose
rep("title={t('The keynote', '으뜸음')} ask={t('Sing it back', '따라 불러요')}", "title={t('You hear one note', '음이 하나 들려요')} ask={t('Sing it back', '따라 불러요')}")
rep("<EarHearPick title={t('Hum the home note', '집 음 흥얼거리기')} doIt=", "<EarHearPick title={t('Hum the home note', '집 음 흥얼거리기')} ask={t('The note the tune wants to end on', '선율이 끝나고 싶어 하는 음')} doIt=")
rep("<EarHearPick title={any ? t('Any two notes', '어떤 두 음이든') : t('Two notes at once', '두 음을 함께')}", "<EarHearPick title={t('You hear two notes together', '두 음이 함께 들려요')}")
rep("title={t('One interval', '음정 하나')}", "title={t('You hear two notes together', '두 음이 함께 들려요')}")
PARTS = "title={t('You hear two parts together', '두 성부가 함께 들려요')}"
rep("<EarHearPick title={t('Two intervals', '음정 두 개')}", "<EarHearPick " + PARTS); rep("<EarHearPick key={q.uid} title={t('Two intervals', '음정 두 개')}", "<EarHearPick key={q.uid} " + PARTS)
rep("<EarHearPick title={t('Three intervals', '음정 세 개')}", "<EarHearPick " + PARTS); rep("<EarHearPick title={title} ask={x.ask === 'hi'", "<EarHearPick " + PARTS + " ask={x.ask === 'hi'")
rep("<EarHearPick title={t('The triad', '3화음')}", "<EarHearPick title={t('You hear three notes together', '세 음이 함께 들려요')}", 2)
rep("<EarHearPick key={q.uid} title={t('The triad', '3화음')}", "<EarHearPick key={q.uid} title={q.kind === 'tbroken' ? t('You hear three notes', '세 음이 들려요') : t('You hear three notes together', '세 음이 함께 들려요')}")
rep("t('Then tap ♪ 1, 2, 3 to hear each.', '그다음 ♪ 1, 2, 3을 눌러 들어요.')", "t('Which one matches? Tap to hear each.', '어느 것과 같을까요? 눌러서 들어 봐요.')")
# endings, and one word on the first button
rep("cads.length === 2 ? t('Perfect or plagal?', '정격종지? 변격종지?') : t('Which cadence?', '어떤 종지?')", "<EarOr ear={cads.length === 2 ? t('How does it end: perfect or plagal?', '어떻게 끝날까요: 정격? 변격?') : t('How does it end?', '어떻게 끝날까요?')}>{cads.length === 2 ? t('Perfect or plagal?', '정격종지? 변격종지?') : t('Which cadence?', '어떤 종지?')}</EarOr>")
k = 0
for a in ("t('▶ Keynote, then the note', '▶ 으뜸음, 그다음 음')", "t('▶ Play a triad', '▶ 3화음 듣기')", "t('▶ Home, then the piece', '▶ 집, 그다음 곡')"):
    c = s.count('{!heard ? ' + a); k += c; s = s.replace('{!heard ? ' + a, "{!heard ? <EarOr ear={t('▶ Play', '▶ 듣기')}>{" + a + '}</EarOr>')
if k < 5: sys.exit('buttons %d' % k)
rep("function EarNot({ children }) {", "function EarOr({ ear, children }) { return React.useContext(EarPlayCx) ? ear : children; }   // p60: plainer words on the ear pages\nfunction EarNot({ children }) {")
io.open(F, 'w', encoding='utf-8', newline='').write(s); print('p60 applied to', F, k)
