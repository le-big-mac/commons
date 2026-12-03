# The author's (P1) output line by line against my per-size, per-kind maxima.
# usage: cmp_p1_c.py author.out my1.json my2.json ...
import sys, json, re
from fractions import Fraction as F
from rlib_c import splits
auth = sys.argv[1]
mine = {}
for f in sys.argv[2:]:
    d = json.load(open(f))
    for m, r in d['res'].items():
        mine[int(m)] = r
def up6(num, unit):
    n = num * 10 ** 6
    q = -((-n) // unit)
    return '%d.%06d' % (q // 10 ** 6, q % 10 ** 6)
lines = [l for l in open(auth).read().split('\n') if l and not l.startswith('#')]
nsize = 0; ncell = 0; ndiff = 0; nrowdiff = 0; ncount = 0
for l in lines:
    p = l.split('\t')
    m = int(p[0]); nsize += 1
    cnt = sum(1 for _ in splits(m))
    if cnt != int(p[2]):
        ncount += 1; print('COUNT differs at', m, cnt, p[2])
    cells = p[-1].split(' ')
    r = mine[m]; unit = int(r['unit'])
    seen = set()
    for c in cells:
        mm = re.match(r'^(\w+):([0-9.]+)\(([0-9,]*)\)(?:/os:([0-9.]+)\(([0-9,]*)\))?$', c)
        assert mm, c
        kind = mm.group(1)
        pairs = [(kind, mm.group(2), mm.group(3))]
        if mm.group(4):
            pairs.append((kind + '/os', mm.group(4), mm.group(5)))
        for k, sh, row in pairs:
            ncell += 1; seen.add(k)
            my = r[k]
            if up6(int(my[0]), unit) != sh:
                ndiff += 1; print('SHARE differs', m, k, sh, up6(int(my[0]), unit))
            if tuple(int(t) for t in row.split(',') if t) != tuple(my[1]):
                nrowdiff += 1
    assert seen == set(k for k in r if k != 'unit'), (m, seen, set(r))
print('sizes compared: %d (from %d to %d); cells (kind, size) compared: %d; shares that differ: %d; rows named otherwise (ties or order): %d; row counts that differ: %d'
      % (nsize, int(lines[0].split('\t')[0]), int(lines[-1].split('\t')[0]), ncell, ndiff, nrowdiff, ncount))
print('RESULT cmp_p1_c', 'agree' if ndiff == 0 and ncount == 0 else 'DIFFER')
