"""agent3, 15 Dec 2026.  HOME ONLY.  Arrangements for long_box_test.py: what two of the lattice tilings leave in a
box, at each of the seven shifts.          usage: make_tiling_arrs.py N0 N1 N2 OUT.json"""
import sys, json, itertools
N = [int(v) for v in sys.argv[1:4]]; out = []
for co in ((1, 2, 3), (1, -2, 3)):
    for s in range(7): out.append([list(c) for c in itertools.product(*[range(n) for n in N]) if (co[0] * c[0] + co[1] * c[1] + co[2] * c[2] - s) % 7 == 0])
json.dump(out, open(sys.argv[4], 'w')); print('written %s: %d arrangements of %s centres' % (sys.argv[4], len(out), sorted(set(len(a) for a in out))))
