"""Natural turn timing (her 16 Dec 16:13; claude/decision-scene-goal-rule-2026-12-16.md, rule 7). Use this in every new voice script.
A line is (who, text, gap): gap = the silence BEFORE it, by kind. Every line is trimmed to its first and last sound first, so
the gap heard is the gap written here. Lines are also brought to one loudness."""
import numpy as np
GAPS = {            # seconds of silence before the line
 'open':   0.45,    # after a sound effect that opens the scene
 'quick':  0.17,    # a quick comic reply (0.15-0.25 heard)
 'answer': 0.36,    # an answer, an ordinary turn (0.35-0.45 heard)
 'beat':   0.40,    # a thinking pause (0.45 heard at most)
 'breath': 0.18,    # the same speaker goes on
 'music':  0.36,    # lead-in before music, and lead-out after it (0.4 heard)
 'last':   0.28,    # before the last line, the punchline (0.3-0.35 heard)
}                   # tightened 19 Dec 2026 (her 18:08 on the royal talk; claude/director-queue-2026-12-18.md P5). Was 0.28 / 0.50 / 0.90 / 0.24 / 0.50.
def trim(a, sr, th=0.008):
    j = np.where(np.abs(a) > th)[0]
    return a[max(0, j[0] - int(.006 * sr)): j[-1] + int(.03 * sr)] if len(j) else a
def tail(a, sr, th=0.012):
    """Music before a spoken line: cut when the last note has faded, so the next line does not wait for silence nobody hears."""
    j = np.where(np.abs(a) > th)[0]; a = a[:min(len(a), j[-1] + int(.02 * sr))].copy(); f = min(len(a), int(.12 * sr)); a[-f:] *= np.linspace(1, 0, f); return a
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
