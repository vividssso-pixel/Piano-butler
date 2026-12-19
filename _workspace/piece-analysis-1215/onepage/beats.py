"""Where each beat stands on the score: the edges of the beat box, from the engraving's own note columns.
edges(cols, wants, x0, x1): cols [(beat, left, right)] of the notes in one bar (or part of a bar), wants = the beats whose left edge is asked for;
x0, x1 = where the notes may start and where the bar ends. A beat with a note starts just left of it (room for an accidental when there is one);
a beat without one (a rest, a held note) is placed between its neighbours by time. -> one x per want, then x1."""
def edges(cols, wants, x0, x1, pad, end):
    cols = sorted(cols); out = []
    def at(i):
        b, l, r = cols[i]; prev = max([c[2] for c in cols[:i]], default=x0)
        e = max(prev + pad * .15, l - pad) if i else max(x0, l - pad)
        return min(e, l - pad * .12)
    known = [(c[0], at(i)) for i, c in enumerate(cols)]
    if not known or known[0][0] > wants[0] + 1e-6: known = [(wants[0], x0)] + known
    known.append((end, x1))
    for w in wants:
        k = next((e for b, e in known if abs(b - w) < 1e-6), None)
        if k is None:
            a = max((x for x in known if x[0] < w), key=lambda x: x[0]); z = min((x for x in known if x[0] > w), key=lambda x: x[0])
            k = a[1] + (z[1] - a[1]) * (w - a[0]) / (z[0] - a[0])
        out.append(k)
    out.append(x1)
    assert all(q > p for p, q in zip(out, out[1:])), (cols, wants, out)
    return out
