# Referee r1284a, second look: the closing clause of Statement 1 as it now stands, asserted as worded:
#   |Pi| <= 10896 if N'(X) is empty and, for X of 3-split (8,2,2), N'(X_8 u P) or N'(X_8 u P') is empty;
# and R1264's sentence on which it rests: |II(X) \ F_0| > 112 only if both N'(X_8 u P) and N'(X_8 u P') are not empty.
# X of 3-split (8,2,2) at level 1 or 2 with X_8 (2,2,2,1,1) or (2,2,2,2) modulo 5 and P, P' placed in several ways.
# usage: ref2_clause.py seed seconds
import sys, time, random
import numpy as np
from reflib import *
src = open('ref_fam.py').read()
assert src.rstrip().endswith('main()')
ns = {}
exec(src.rstrip()[:-len('main()')], ns)
gen3, genq, make, ATOMS8, YSPLITS = ns['gen3'], ns['genq'], ns['make'], ns['ATOMS8'], ns['YSPLITS']

def main():
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    fails = []
    stats = {}
    nX = 0
    n112 = 0
    while time.time() - t0 < secs:
        K = rng.choice([3, 4, 4])
        n = 3 ** K * 5
        mods = [3 ** K, 5]
        jx = rng.choice([1, 1, 2])
        PXs = []
        for _ in range(3):
            if rng.random() < 0.5:
                atoms8, r5 = [2, 2, 2, 1, 1], [0, 1, 2, 3, 4]
                pp = rng.choice([([3, 4], [3, 4]), ([3, 4], [3, 3]), ([3, 4], [0, 1]), ([3, 4], [4, 3]), ([3, 3], [4, 4]), ([0, 0], [3, 4])])
            else:
                atoms8, r5 = [2, 2, 2, 2], [1, 2, 3, 4]
                pp = rng.choice([([0, 0], [0, 0]), ([0, 0], [1, 1]), ([0, 0], [0, 1]), ([0, 1], [0, 1]), ([1, 1], [2, 2])])
            t8 = gen3(atoms8, K - jx, rng, rng.choice([(4, 2, 2), (4, 2, 2), (6, 2), None]), 1, rng.choice([0.0, 0.4])) if K > jx else [0] * len(atoms8)
            X = []
            for i, w in enumerate(atoms8):
                X += [crt([3 ** jx * t8[i] % 3 ** K, r5[i]], mods)] * w
            for cls, p5 in zip((1, 2), pp):
                for t in range(2):
                    X.append(crt([cls * 3 ** (jx - 1), p5[t]], mods))
            PX = Prof(X, n)
            assert PX.split == (8, 2, 2) and PX.j == jx
            U = [Prof(X[:8] + X[8:10], n).np_, Prof(X[:8] + X[10:12], n).np_]
            iif = int((PX.II & ~PX.F0).sum())
            nX += 1
            if iif > 112:
                n112 += 1
                if not (U[0] and U[1]):
                    fails.append(('R1264: II > 112 with an empty N\' of a union', n, X, iif, U))
            PXs.append((PX, U, iif))
        PYs = []
        for _ in range(4):
            fy = rng.choice(YSPLITS[:1] * 5 + YSPLITS)
            Y = make(ATOMS8, K, [(5, 1)], rng, fy, rng.randrange(1, K + 1), ['const', 'const', 'const', 'rand2'], rng.choice([0.0, 0.3]))
            PYs.append(Prof(Y, n))
        for PX, U, iif in PXs:
            hyp = PX.np_ == 0 and not (U[0] and U[1])
            for PY in PYs:
                tot = int(pi_set(PX, PY).sum())
                case, label, fine, coarse = case_of(PX, PY)
                if tot > fine or tot > coarse:
                    fails.append(('case number', tot, fine, coarse, label, n, PX.elems, PY.elems))
                if hyp and tot > 10896:
                    fails.append(('THE CLAUSE', tot, n, PX.elems, PY.elems, U))
                if PX.np_ == 0 and tot > 10988:
                    fails.append(('10988', tot, n, PX.elems, PY.elems))
                key = ("N'(X) %s" % ('empty' if PX.np_ == 0 else 'not empty'),
                       "N' of the two unions: %s" % ('both not empty' if (U[0] and U[1]) else ('one empty' if (U[0] or U[1]) else 'both empty')),
                       'II > 112' if iif > 112 else 'II <= 112', case)
                st = stats.setdefault(key, [0, 0])
                st[0] += 1
                st[1] = max(st[1], tot)
    npairs = sum(v[0] for v in stats.values())
    nh = sum(v[0] for k, v in stats.items() if k[0].endswith(' empty') and not k[1].endswith('both not empty'))
    print('the clause: seed %d, %d classes X of 3-split (8,2,2) (%d of them with |II(X) \\ F_0| > 112), %d pairs of classes, %d of them under the hypothesis of the clause; FAILURES: %d'
          % (seed, nX, n112, npairs, nh, len(fails)))
    for f in fails[:20]:
        print('   FAIL', f)
    for key in sorted(stats):
        print('   %-18s %-40s %-10s %-3s %6d pairs, largest |Pi| %6d' % (key + tuple(stats[key])))
    print('%d s' % (time.time() - t0))

main()
