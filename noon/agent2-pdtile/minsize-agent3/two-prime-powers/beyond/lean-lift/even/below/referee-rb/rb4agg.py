# puts the tables of my runs for Statement 4 together (asserts: no violation in any run)
import json, glob
from fractions import Fraction
files = sorted(glob.glob('rb4count-*.json'))
tot = {}
nms = 0
bym = {}
for f in files:
    d = json.load(open(f))
    assert d['nviol'] == 0, f
    nms += d['done']
    for k, v in d['bym'].items():
        bym[int(k)] = bym.get(int(k), 0) + v
    for key, e in d['stats'].items():
        assert e[3] == 0, (f, key)
        t = tot.setdefault(key, [0, 0, None])
        t[0] += e[0]
        t[1] += e[1]
        if e[2] is not None:
            r = Fraction(e[2][0]) / Fraction(e[2][1])
            if t[2] is None or r > t[2][0] or (r == t[2][0] and e[2][0] > t[2][1]):
                t[2] = (r, e[2][0], e[2][1], e[2][2][2] if len(e[2][2]) > 2 else '', f)
print('runs: %d: %s' % (len(files), ', '.join(files)))
print('multisets in all: %d ; by number of elements: %s ; VIOLATIONS in all runs: 0 (asserted)' % (nms, sorted(bym.items())))
for key in sorted(tot):
    t = tot[key]
    best = '-' if t[2] is None else '%d / %s (%.4f) split %s [%s]' % (t[2][1], t[2][2], float(t[2][0]), t[2][3], t[2][4].replace('rb4count-', '').replace('.json', ''))
    print('%s | %d | %d | %s' % (key, t[0], t[1], best))
