#!/usr/bin/env python3
"""p81 (29 Dec 2026, her 00:22): Find my level tells the level. level81.js beside this file takes the place of the ear check and its result: questions that follow the
player from Prelim to Grade 8 (14 at most), "You are about Grade 3", why, what to start with, and all nine skills in words. Run after p80, then precompile."""
import io, os, sys
f = sys.argv[1] if len(sys.argv) > 1 else 'drills.src.html'
s = io.open(f, encoding='utf-8', newline='').read()
if 'EAR_CHECK_MAX ' in s: sys.exit('already applied')
new = io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'level81.js'), encoding='utf-8').read()
def sub(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('STOP, nothing written: expected %d, found %d: %s' % (n, s.count(a), a[:90]))
    s = s.replace(a, b)
a, b = "// ─── The ear check (her 21 Dec 21:11-21:13", "function EarOnly() {"
if s.count(a) != 1 or s.count(b) != 1: sys.exit('STOP, nothing written: the check')
s = s[:s.index(a)] + new + s[s.index(b):]
sub("ready = ear ? earReady(ear.start) : null;", "ready = ear && ear.v === 2 && ear.lvl >= 0 ? EAR_GRADES[ear.lvl] : null;")
sub("t('Not sure? 9 short questions.', '잘 모르겠다면, 짧은 아홉 문제.')", "t('Not sure? 14 questions at most.', '잘 모르겠다면, 많아야 14문제.')", 2)
sub("{ear ? <button type=\"button\" className=\"ghost-btn\" data-ear-check-see", "{ear && ear.v === 2 ? <button type=\"button\" className=\"ghost-btn\" data-ear-check-see")
sub("t('Your ear map ›', '나의 귀 지도 ›')", "t('Where I am ›', '내 단계 ›')")
sub("t('Ear check, 3 minutes ›', '청음 진단, 3분 ›')", "t('Find my level ›', '내 단계 찾기 ›')")
sub("onStart={goToday} onAgain", "onStart={start} onAgain")
# the day's choice: with a level, the lowest grade still open comes first; "missed" only where the check asked and found it hard
sub("hard = !!(ear && ear.start && ear.start[x.id] === 0) &&", "hard = !!(ear && ear.start && ear.start[x.id] === 0 && (ear.v !== 2 || (ear.ans || []).some(a => a.id === x.id && !a.ok))) &&")
sub("- (hard && j < 2 ? 3000 : 0)", "- (hard && j < 2 && ear.v !== 2 ? 3000 : 0)")
sub("if (v && ago0 >= 0.5 && !has(v)", "if (v && ago0 >= 0.5 && (ear.v !== 2 || (ear.ans || []).some(a => a.id === x.id && a.ok)) && !has(v)")   # 'right in the check' only of what was asked
io.open(f, 'w', encoding='utf-8', newline='').write(s); print('applied p81')
