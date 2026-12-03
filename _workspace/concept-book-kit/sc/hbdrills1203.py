# 3 Dec 2026 (January plan, reviewer find): HB_DRILLS still carried an old Handbook edition's part, chapter and page
# (shown on each drill's Learn card: "Read ... in the Handbook (p. N)"). Set from the current whole Handbook, where each
# drill's rooms (HB_ROOMS dr) point; for drills used by two rooms, the first room's chapter.
import sys, re
P = sys.argv[1]; h = open(P).read()
NEW = {'hb-offbeat': ('Part II', 7, 45), 'hb-pedals': ('Part IV', 8, 68), 'hb-ornaments': ('Part IV', 9, 70),
       'hb-sevenths': ('Part VI', 6, 92), 'hb-colour': ('Part VI', 7, 94), 'hb-tower': ('Part VI', 9, 98),
       'hb-slash': ('Part VI', 10, 100), 'hb-guest': ('Part VII', 1, 104), 'hb-melchords': ('Part VII', 4, 110),
       'hb-progressions': ('Part VII', 6, 112), 'hb-texture': ('Part VIII', 4, 119), 'hb-modulation': ('Part VIII', 5, 121),
       'hb-practice': ('Part IX', 2, 129), 'hb-performing': ('Part IX', 6, 134), 'hb-nonchord': ('Part X', 1, 139)}
for id, (pt, ch, pg) in NEW.items():
    pat = re.compile(r"(\['" + id + r"', '[^']*', '[^']*', \w+, )'Part [IVX]+', \d+, \d+(, '\w+'\])")
    assert len(pat.findall(h)) == 1, id
    h = pat.sub(lambda m: f"{m.group(1)}'{pt}', {ch}, {pg}{m.group(2)}", h)
open(P, 'w').write(h); print('ok', len(NEW))
