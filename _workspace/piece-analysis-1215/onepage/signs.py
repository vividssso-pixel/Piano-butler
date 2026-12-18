"""The order you HEAR, from the signs in the score: repeat signs and 1st / 2nd endings. One rule for the whole piece, a small piece and practice.
(None of our pieces has D.C., D.S., Fine or Coda yet: the first that has one must be taught here; lib.py stops on such a word in score.py.)"""
def unfold(bars, rep_start=(), rep_end=(), volta=None):
    """bars: the written bars in order. A repeat goes back to the last start-repeat sign, or to the first bar after the last repeat, or to the beginning.
    volta: {bar: '1.' | '2.'}; the second time, the bars of ending 1 are left out."""
    volta = volta or {}; start, res = 0, []
    segs = []
    for i, b in enumerate(bars):
        if b in rep_start: start = i
        if b in rep_end: segs.append((start, i)); start = i + 1
    i = 0
    while i < len(bars):
        s = next((x for x in segs if x[0] == i), None)
        if s:
            part = bars[s[0]:s[1] + 1]; res += part + [x for x in part if volta.get(x, '') != '1.']; i = s[1] + 1
        else: res.append(bars[i]); i += 1
    return res
