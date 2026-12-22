#!/usr/bin/env python3
"""p28 (her 23 Dec 00:01 "첫박에 치는건 탭 뜨니까 더 헷갈려 이건 그렇게 안해도 될 듯"): in the tap-only-on-1 step the pad
shows no TAP! and no "Wait for 1" while the music plays: a quiet ♪ and "Tap on every 1"; the circles still light. On top of p27."""
import sys
P = 'drills.src.html'
src = open(P, encoding='utf-8').read()
a = "    : phase === 'play' ? (strong && !b1 ? { big: String(beat % top + 1), small: t('Wait for 1', '1을 기다려요'), live: true } : { big: t('TAP!', 'TAP!'), small: strong ? t('on 1', '1에서') : '', live: true, hot: true })"
b = "    : phase === 'play' ? (strong ? { big: '♪', small: t('Tap on every 1', '1마다 쳐요'), live: true } : { big: t('TAP!', 'TAP!'), small: '', live: true, hot: true })"
if src.count(b) == 1: sys.exit('already applied')
if src.count(a) != 1: sys.exit('p27 first (found %d)' % src.count(a))
src = src.replace(a, b)
src = src.replace("  const b1 = Math.max(beat, 0) % top === 0;\n  const pad = phase === 'lcount'", "  const pad = phase === 'lcount'", 1)
i0 = "    : { big: '👏', small: t('Tap here when it says TAP!', 'TAP!이 뜨면 여기를 쳐요') };"
if src.count(i0) != 1: sys.exit('idle line')
src = src.replace(i0, "    : { big: '👏', small: strong ? t('Tap here on every 1', '1마다 여기를 쳐요') : t('Tap here when it says TAP!', 'TAP!이 뜨면 여기를 쳐요') };")
open(P, 'w', encoding='utf-8').write(src)
print('p28 applied')
