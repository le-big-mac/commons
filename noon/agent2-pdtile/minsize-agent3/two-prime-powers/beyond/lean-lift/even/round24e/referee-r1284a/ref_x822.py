# Referee: classes of twelve of 3-split (8,2,2) built to pass 10988 in case (C3):
# X_8 in one class modulo 3, P and P' in the two others (j_X = 1); modulo 5 one of two structures:
#   A: X_8 = (2,2,2,2) on the residues 1..4, P and P' at 0 (X is (4,2,2,2,2): N'(X) has 8 signings);
#   B: X_8 = (2,2,2,1,1) on 0,0,1,1,2,2,3,4, P = P' = {3,4} modulo 5 (X is (3,3,2,2,2): N'(X) empty);
# both have N'(X_8 u P) and N'(X_8 u P') not empty.  X_8 gets a random 3-tree above level 1; Y is split at a level >= 2.
# usage: ref_x822.py seed seconds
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
    stats = {}
    fails = []
    npairs = 0
    best = (0, None)
    best0 = (0, None)
    while time.time() - t0 < secs:
        K = rng.choice([3, 4, 4, 5])
        with7 = rng.random() < 0.25
        primes = [(5, 1)] + ([(7, 1)] if with7 else [])
        n = 3 ** K * 5 * (7 if with7 else 1)
        mods = [3 ** K, 5] + ([7] if with7 else [])
        PXs = []
        for _ in range(3):
            struct = rng.choice('AB')
            if struct == 'A':
                atoms8 = [2, 2, 2, 2]
                r5 = [1, 2, 3, 4]
                p5 = [0, 0]
            else:
                atoms8 = [2, 2, 2, 1, 1]
                r5 = [0, 1, 2, 3, 4]
                p5 = [3, 4]
            t8 =gen3(atoms8, K - 1, rng, rng.choice([(4, 2, 2), (4, 2, 2), (4, 2, 2), (6, 2), (3, 3, 2), (5, 3), None]),
                      rng.randrange(1, K), rng.choice([0.3, 0.6]))
            X = []
            for i, w in enumerate(atoms8):
                res = [3 * t8[i] % 3 ** K, r5[i]] + ([rng.choice([0, 0, 1])] if with7 else [])
                X += [crt(res, mods)] * w
            for cls in (1, 2):
                hi = 3 * rng.randrange(3 ** (K - 1)) if rng.random() < 0.5 else 0
                for t in range(2):
                    h = hi if rng.random() < 0.9 else 3 * rng.randrange(3 ** (K - 1))
                    res = [(cls + h) % 3 ** K, p5[t]] + ([rng.choice([0, 0, 1])] if with7 else [])
                    X.append(crt(res, mods))
            PX = Prof(X, n)
            assert PX.split == (8, 2, 2) and PX.j == 1
            PXs.append(PX)
        PYs = []
        for _ in range(4):
            fy = rng.choice(YSPLITS[:1] * 4 + YSPLITS)
            Y = make(ATOMS8, K, primes, rng, fy, rng.randrange(2, K + 1), ['const', 'const', 'const', 'rand2', 'few'], rng.choice([0.2, 0.5]))
            PYs.append(Prof(Y, n))
        for PX in PXs:
            iif = int((PX.II & ~PX.F0).sum())
            for PY in PYs:
                P = pi_set(PX, PY)
                tot = int(P.sum())
                case, label, fine, coarse = case_of(PX, PY)
                if tot > fine or tot > coarse or tot > 11152 or (PX.np_ == 0 and tot > 10988):
                    fails.append((tot, fine, coarse, label, n, PX.elems, PY.elems))
                if tot > 10896 and not ((PX.np_ > 0 and case == 'C2' and PY.split == (4, 2, 2)) or (case == 'C3' and iif > 112)):
                    fails.append(('last clause', tot, label, n, PX.elems, PY.elems))
                key = (label, 'II=%d' % iif, "N' empty" if PX.np_ == 0 else "N' not empty")
                st = stats.setdefault(key, [0, 0, 0])
                st[0] += 1
                if tot >= st[1]:
                    st[1], st[2] = tot, coarse
                if tot > best[0]:
                    best = (tot, (n, PX.elems, PY.elems, label))
                if PX.np_ == 0 and tot > best0[0]:
                    best0 = (tot, (n, PX.elems, PY.elems, label))
                npairs += 1
    print('built (8,2,2), seed %d: %d pairs of classes; FAILURES: %d' % (seed, npairs, len(fails)))
    for f in fails[:20]:
        print('   FAIL', f)
    print('largest |Pi| met: %d at %s' % best)
    print('largest |Pi| met with N\'(X) empty: %d at %s' % best0)
    for key in sorted(stats):
        c, mx, bd = stats[key]
        print('   %-50s %-8s %-13s %6d pairs, largest |Pi| %6d, stated number %6d  %s' % (key[0], key[1], key[2], c, mx, bd, 'MET' if mx == bd else ('ABOVE' if mx > bd else 'below')))
    print('%d s' % (time.time() - t0))

main()
