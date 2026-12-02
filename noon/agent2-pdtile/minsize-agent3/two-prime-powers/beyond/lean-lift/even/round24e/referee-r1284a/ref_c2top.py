# Referee: pairs built for case (C2) with N'(X) not empty and W(Y) not empty (the place of the lemma's 11152):
# X of 3-split (8,2,2) at a level j_X >= 2 (structure A or B of ref_x822.py modulo 5; constant modulo 7 and 11 mostly),
# Y split at a level <= j_X, mostly (4,2,2), constant modulo 5 mostly, residues 0/1 modulo 7 (and 11) at random.
# Asserted: the number of the pair's case (own numbers and stated number), 11152, the last clause, and two sharper forms
# that the proof gives (the referee's remarks): in (C2) the term 24 n' can read |W(Y)| n'; in (C1) there is no term in n'.
# usage: ref_c2top.py seed seconds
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
    wbest = 0
    while time.time() - t0 < secs:
        K = rng.choice([3, 4, 4])
        extra = rng.choice([[7], [7], [7, 11], []])
        primes = [(5, 1)] + [(q, 1) for q in extra]
        n = 3 ** K * 5
        for q in extra:
            n *= q
        mods = [3 ** K, 5] + extra
        jx = rng.randrange(2, K + 1)
        PXs = []
        for _ in range(2):
            struct = rng.choice('AAB')
            if struct == 'A':
                atoms8, r5, p5 = [2, 2, 2, 2], [1, 2, 3, 4], [0, 0]
            else:
                atoms8, r5, p5 = [2, 2, 2, 1, 1], [0, 1, 2, 3, 4], [3, 4]
            t8 = gen3(atoms8, K - jx, rng, rng.choice([(4, 2, 2), (4, 2, 2), (6, 2), None]), 1 if K > jx else 1, 0.5) if K > jx else [0] * len(atoms8)
            xq = [0 if rng.random() < 0.8 else rng.randrange(q) for q in extra]     # one residue for all of X, mostly 0
            X = []
            for i, w in enumerate(atoms8):
                res = [3 ** jx * t8[i] % 3 ** K, r5[i]] + [a if rng.random() < 0.95 else rng.randrange(q) for a, q in zip(xq, extra)]
                X += [crt(res, mods)] * w
            for cls in (1, 2):
                for t in range(2):
                    res = [cls * 3 ** (jx - 1), p5[t]] + xq
                    X.append(crt(res, mods))
            PX = Prof(X, n)
            assert PX.split == (8, 2, 2) and PX.j == jx, (PX.split, PX.j, jx)
            PXs.append(PX)
        PYs = []
        for _ in range(5):
            fy = rng.choice(YSPLITS[:1] * 5 + YSPLITS)
            atoms = rng.choice(ATOMS8)
            r3 = gen3(atoms, K, rng, fy, rng.randrange(1, jx + 1), rng.choice([0.0, 0.0, 0.3]))
            cols = [r3, [0] * len(atoms) if rng.random() < 0.8 else genq(atoms, 5, 1, rng, 'rand2')]
            for q in extra:
                cols.append(genq(atoms, q, 1, rng, rng.choice(['rand2', 'rand2', 'rand2', 'const'])))
            Y = []
            for i, w in enumerate(atoms):
                Y += [crt([c[i] for c in cols], mods)] * w
            PYs.append(Prof(Y, n))
        for PX in PXs:
            iif = int((PX.II & ~PX.F0).sum())
            ostar = int(PX.Ostar.sum())
            for PY in PYs:
                P = pi_set(PX, PY)
                tot = int(P.sum())
                case, label, fine, coarse = case_of(PX, PY)
                w, vs = PY.W()
                wn = int(w.sum())
                wbest = max(wbest, wn)
                if tot > fine or tot > coarse or tot > 11152 or (PX.np_ == 0 and tot > 10988):
                    fails.append((tot, fine, coarse, label, n, PX.elems, PY.elems))
                if tot > 10896 and not ((PX.np_ > 0 and case == 'C2' and PY.split == (4, 2, 2)) or (case == 'C3' and iif > 112)):
                    fails.append(('last clause', tot, label, n, PX.elems, PY.elems))
                if case == 'C2':
                    z = PY.M if PY.split == (6, 1, 1) else ZTAB[PY.split]
                    sharp = PY.o * (924 + PX.np_) + z * ostar + wn * PX.np_
                    if tot > sharp:
                        fails.append(('REFEREE REMARK (C2) with |W(Y)| n\' FAILS', tot, sharp, n, PX.elems, PY.elems))
                if case == 'C1' and tot > 70 * ostar:
                    fails.append(('REFEREE REMARK (C1) without n\' FAILS', tot, 70 * ostar, n, PX.elems, PY.elems))
                key = (label, "N' empty" if PX.np_ == 0 else "N' not empty", 'W(Y) empty' if wn == 0 else 'W(Y) not empty')
                st = stats.setdefault(key, [0, 0, 0])
                st[0] += 1
                if tot >= st[1]:
                    st[1], st[2] = tot, coarse
                if tot > best[0]:
                    best = (tot, (n, PX.elems, PY.elems, label, 'W(Y)', wn))
                npairs += 1
    print('built for (C2), seed %d: %d pairs of classes; FAILURES: %d; largest |W(Y)| met: %d' % (seed, npairs, len(fails), wbest))
    for f in fails[:20]:
        print('   FAIL', f)
    print('largest |Pi| met: %d at %s' % best)
    for key in sorted(stats):
        c, mx, bd = stats[key]
        print('   %-40s %-13s %-15s %6d pairs, largest |Pi| %6d, stated number %6d  %s' % (key[0], key[1], key[2], c, mx, bd, 'MET' if mx == bd else ('ABOVE' if mx > bd else 'below')))
    print('%d s' % (time.time() - t0))

main()
