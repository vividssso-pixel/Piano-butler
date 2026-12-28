#!/usr/bin/env python3
"""p77 (28 Dec 2026, her 21:27 "이건 인터벌로 보여줘야할 것 같은데"): the answers are intervals (2nd, 3rd, 4th, 5th), as the child says them in the exam, not
bare numbers; the keyboard keeps its 1 as the way to count. Every ear page that asks for an interval asks it in the same words. Run after p76, then precompile."""
import io, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'l4Ord' in s: sys.exit('already applied')
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:90]))
    s = s.replace(a, b)
sub("const l4IvName = (n) =>", "const l4Ord = (n) => t(['', '1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8ve'][n], n === 8 ? '옥타브' : n + '도');   // p77\nconst l4IvName = (n) =>")
sub("Sing up the scale to the note: which number?', ko: '음계를 올라가며 불러요: 몇 번째 음?'", "Sing up the scale to the note: which interval?', ko: '음계를 올라가며 불러요: 어떤 음정?'")
sub("  if (q.kind === 'icount') return l4Deg(q.answer - 1);", "  if (q.kind === 'icount') return t('a ' + l4Ord(q.answer), l4Ord(q.answer));")
sub("t('The first note is ' + l4Deg(0) + '. What number is the second?', '첫 음이 ' + l4Deg(0) + '이면, 두 번째 음은 몇 번일까요?')", "t('Which interval is it?', '어떤 음정일까요?')")
sub("t('How far up is the second note?', '두 번째 음은 몇 도 위일까요?')", "t('Which interval is it?', '어떤 음정일까요?')", 5)
sub("q.kind === 'icount' ? l4Deg(c - 1) : l4IvName(c);", "q.kind === 'icount' ? l4Ord(c) : l4IvName(c);")
sub("    : q.kind === 'icount' ? t('It was ' + l4Deg(q.n - 1) + ': sing up from ' + l4Deg(0) + ', '", "    : q.kind === 'icount' ? t('Sing up and count: '")
sub("l4Deg(q.n - 1) + '였어요: ' + l4Deg(0) + '부터 올라가며 불러요, '", "'올라가며 불러서 세어요: '")
sub("    body = <>\n      {q.kind !== 'cmetre' && <SpKb lo={Math.min(0, q.k)}", "    body = <>\n      {q.kind === 'icount' && !done && <div data-count-up=\"\" style={{textAlign:'center',fontSize:15.5,fontWeight:700,color:'#4a4d86',margin:'0 0 8px'}}>{t('Sing up from ' + l4Deg(0) + ' and count.', l4Deg(0) + '부터 올라가며 불러서 세어 봐요.')}</div>}\n      {q.kind !== 'cmetre' && <SpKb lo={Math.min(0, q.k)}")
# her 21:29 "4th라고 8ve 이런식": the short way everywhere in the ear pages
sub("8: ['perfect octave', '완전8도'] };", "8: ['perfect 8ve', '완전8도'] };")
sub("P8: ['perfect octave', '완전8도'] };", "P8: ['perfect 8ve', '완전8도'] };")
sub("en: 'Sing up and name it: to the octave'", "en: 'Sing up and name it: 2nd to 8ve'")
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p77')
