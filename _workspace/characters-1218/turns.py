"""Natural turn timing (her 16 Dec 16:13; claude/decision-scene-goal-rule-2026-12-16.md, rule 7). Use this in every new voice script.
A line is (who, text, gap): gap = the silence BEFORE it, by kind. Every line is trimmed to its first and last sound first, so
the gap heard is the gap written here. Lines are also brought to one loudness."""
import numpy as np
GAPS = {            # seconds of silence before the line
 'open':   0.45,    # after a sound effect that opens the scene
 'quick':  0.28,    # a quick reply, a laugh (0.2-0.35)
 'answer': 0.50,    # an answer to a question (0.4-0.6)
 'beat':   0.90,    # a thinking pause, a joke's beat (0.8-1.2); only where meant
 'breath': 0.24,    # the same speaker goes on (0.15-0.3)
 'music':  0.50,    # lead-in before music, and lead-out after it
}
def trim(a, sr, th=0.008):
    j = np.where(np.abs(a) > th)[0]
    return a[max(0, j[0] - int(.006 * sr)): j[-1] + int(.03 * sr)] if len(j) else a
def level(a, target=0.085):   # RMS of the voiced part
    v = a[np.abs(a) > .01]; r = float(np.sqrt((v ** 2).mean())) if len(v) else 1
    return a * min(target / r, .92 / float(np.abs(a).max()))
def measure(w, sr, lines, floor=0.004):
    """Measured silence before each line, from the finished sound (not from the table)."""
    out = []
    for p, n in zip(lines, lines[1:]):
        a = w[int((p['t1'] - .4) * sr): int((n['t0'] + .25) * sr)]
        loud = np.abs(a) > floor; best = cur = 0
        for x in loud:
            cur = 0 if x else cur + 1; best = max(best, cur)
        out.append((p['who'], n['who'], n.get('kind', ''), round(best / sr, 2)))
    return out
