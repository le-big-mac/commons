# Referee: (F.1') for ONE class, exhaustively by shape.  i = 1, k = 2.  U = the class under test (r = 5..8 elements of
# the class 0 modulo 5: EVERY multiset of residues modulo 25) with a companion class of five (a full group (1^5) at
# level 2, so that level 2 is live), on Z_25 (m = 1) and on Z_175 (m = 1, 7; residues modulo 7 of the class under
# test: all equal, the seven residues in order, equal in pairs, and random ones).
# usage: fa2.py SEED VARIANTS
import sys, random, itertools
import numpy as np
from rl import *

seed = int(sys.argv[1]); nvar = int(sys.argv[2])
rng = random.Random(seed)
fails = 0
stat = {}
shapes = {}
def chk(name, cond, info):
    global fails
    stat[name] = stat.get(name, 0) + 1
    if not cond:
        fails += 1
        print("FAIL", name, info, flush=True)

nms = 0
for r in range(5, 9):
    for ys in itertools.combinations_with_replacement(range(5), r):
        cntv = [ys.count(j) for j in range(5)]
        shape = tuple(sorted([c for c in cntv if c], reverse=True))
        full = all(c > 0 for c in cntv)
        variants = [("Z_25", None)]
        variants.append(("same", [0] * r))
        variants.append(("order", [j % 7 for j in range(r)]))
        variants.append(("pairs", [(j // 2) % 7 for j in range(r)]))
        variants.append(("bysub", [y for y in ys]))
        for _ in range(nvar):
            variants.append(("rand", [rng.randrange(7) for _ in range(r)]))
        for name, r7 in variants:
            if r7 is None:
                n = 25
                U = [5 * y for y in ys] + [1 + 5 * j for j in range(5)]
            else:
                n = 175
                U = [crt([5 * y, x], [25, 7]) for y, x in zip(ys, r7)] + [crt([1 + 5 * j, 0], [25, 7]) for j in range(5)]
            m = len(U)
            nms += 1
            sT = subsum(m, range(r))
            for d in ([25] if n == 25 else [25, 175]):
                bad = bad_at(U, d)
                idx = np.nonzero(bad)[0]
                if len(idx) == 0: continue
                s = sT[idx]
                key = idx & ((1 << r) - 1)
                nk = len(np.unique(key))
                kk = (r, shape, "full" if full else "not full", "d=%d" % d)
                shapes[kk] = max(shapes.get(kk, 0), nk)
                info = (n, U, d, shape)
                if full:
                    chk("hosting: |U_t| is 5 or 7", r in (5, 7), info)
                    chk("hosting: sizes (1^5) or (3,1^4)", shape in ((1,1,1,1,1), (3,1,1,1,1)), info)
                    chk("hosting: sum +-5", bool(np.all(np.abs(s) == 5)), info)
                    for sg in (5, -5):
                        chk("hosting: at most 3 for a sign (1 if five)", len(np.unique(key[s == sg])) <= (1 if r == 5 else 3), info)
                else:
                    if r % 2 == 0:
                        chk("even: sum 0", bool(np.all(s == 0)), info)
                    else:
                        chk("odd, not full: seven equal signs", r == 7 and bool(np.all(np.abs(s) == 7)), info)
print("SUMMARY multisets", nms, "failures", fails)
for k in sorted(stat): print("STAT asserted", k, stat[k])
print("shapes of the class under test with a signing bad at 5^k m (largest number of different signings of the class):")
for k in sorted(shapes): print("SHAPE", k, shapes[k])
