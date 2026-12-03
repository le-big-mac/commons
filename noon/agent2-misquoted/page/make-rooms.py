"""make-rooms.py MEASURE-ROOMS.out -- the rooms of the three changing lines, from the measurement: at each measured width the most lines any wording
takes; a room at a width is the most that any measured width at least as wide needs, and a rule is written at each width where that falls.
Writes rooms.json for build.py.  Every line's height is 1.5 em of its own size."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
rows = [tuple(int(x) for x in m.groups()) for m in re.finditer(r'width (\d+) lines at most: ans (\d+) say (\d+) say2 (\d+) note (\d+)', open(sys.argv[1]).read())]
assert len(rows) >= 8 and rows == sorted(rows)
def rules(col):
    need = [(r[0], max(q[col] for q in rows if q[0] >= r[0])) for r in rows]; media = []
    for (w, n), (_, prev) in zip(need[1:], need[:-1]):
        if n < prev: media.append((w, n))
    return need[0][1], media
em = lambda n: ('%g' % (1.5 * n)) + 'em'; out = {}; media = ''
for key, cls, col in (('ans', '.ans', 1), ('say', '.say', 2), ('say2', '.say2', 3), ('note', '.note', 4)):
    n0, m = rules(col); out[key] = em(n0); media += ''.join('@media (min-width:%dpx){%s{min-height:%s}}\n' % (w, cls, em(n)) for w, n in m); print('%s: %d lines, then %s' % (key, n0, m))
out['media'] = media.strip(); json.dump(out, open(os.path.join(HERE, 'rooms.json'), 'w'), indent=1)
