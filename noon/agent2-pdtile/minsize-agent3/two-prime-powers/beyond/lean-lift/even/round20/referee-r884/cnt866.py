# by-product for the row (8,6,6): the brief's multiset on Z_2835 (its 3-tree and its residues modulo 7 kept), with the residues of 5
# changed: the class of eight as four pairs in four classes modulo 5, the two classes of six in the fifth class, which is
# (4,2,2,2,2) modulo 25.  Counted by reflib (all signings, every divisor) and again by T20's library.
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r884')
from reflib import *
import t20lib
B0 = [779, 780, 1156, 1633, 1940, 1967, 2238, 2307, 2569, 2736]
r = pieces(sorted(B0 + B0), 2835)
print('the brief\'s multiset on Z_2835:', {k: v for k, v in r.items() if k in ('split', 'total', 'out', 'Np', 'III', 'E', 'S', 'SuN', 'bydiv', 'cover')}, flush=True)
byc = {0: [], 1: [], 2: []}
for b in B0: byc[b % 3].append(b)
X = [c for c in byc.values() if len(c) == 4][0]; others = [c for c in byc.values() if len(c) == 3]
Y, Z = others
def crt(b, want25):
    for x in range(b % 567, 14175, 567):
        if x % 25 == want25: return x
for name, yres, zres in [('A: the class of four modulo 25 is a pair of each class of six', [0, 5, 10], [0, 15, 20]),
                         ('B: the class of four modulo 25 is two pairs of one class of six', [0, 0, 5], [10, 15, 20]),
                         ('C: as A, other pairs', [5, 0, 10], [15, 0, 20])]:
    B1 = [crt(b, w) for b, w in zip(X, [1, 2, 3, 4])] + [crt(b, w) for b, w in zip(Y, yres)] + [crt(b, w) for b, w in zip(Z, zres)]
    B = sorted(B1 + B1)
    t0 = time.time()
    r = pieces(B, 14175)
    print(name); print('  Z_14175', B, 'classes modulo 3, 5, 25, 7:', t20lib.classes(B, 3), t20lib.classes(B, 5), t20lib.classes(B, 25), t20lib.classes(B, 7))
    print('  ', {k: v for k, v in r.items() if k in ('split', 'j0', 'total', 'out', 'Np', 'III', 'E', 'S', 'SuN', 'bydiv', 'cover')}, round(time.time() - t0, 1), flush=True)
    tot, det = t20lib.count(B, 14175, detail=True)
    print('   second count (T20\'s library):', tot, 'that is', tot - 184756, 'outside sum 0;', det, flush=True)
