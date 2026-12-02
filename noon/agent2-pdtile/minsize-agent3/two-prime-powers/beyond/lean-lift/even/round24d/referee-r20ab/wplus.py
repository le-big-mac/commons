# asserts Lemma W+ in full ("More exactly ..."): for every eps in W and EVERY d = 3^j e (j > j0, 3 not dividing e) at which eps is bad:
# both pairs have opposite signs, the two elements of each pair are congruent modulo d, c = eps|C is bad at d and at no divisor of e.
import sys
sys.path.insert(0, '.')
import numpy as np
from cnt24 import bad_mask, divisors, split3, vp
tested = 0; pairs_d = 0; uneq = 0
for fn in sys.argv[1:]:
    for line in open(fn):
        line = line.strip()
        if not line or line.startswith('#'): continue
        label, ns, els = line.rsplit('|', 2)
        n = int(ns); e0 = [int(x) for x in els.split()]
        j0, cls = split3(e0, n)
        assert [len(c) for c in cls] == [20, 2, 2]
        elems = [e0[i] for i in cls[0] + cls[1] + cls[2]]
        C = elems[:20]; P = elems[20:22]; Q = elems[22:]
        ds = divisors(n)
        N = 1 << 24
        F0 = bad_mask(elems, 1)
        Np = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool)
        for d in ds:
            if d == 1: continue
            v = vp(d, 3)
            if v == 0: Np |= bad_mask(elems, d)
            elif v > j0: III |= bad_mask(elems, d)
        W = III & ~F0 & ~Np
        del III
        Wr = W.reshape(4, 4, 1 << 20)
        assert Wr[[0, 3], :, :].sum() == 0 and Wr[:, [0, 3], :].sum() == 0, label   # opposite signs on both pairs
        bc = {d: bad_mask(C, d) for d in ds}
        nd = 0
        for d in ds:
            if vp(d, 3) <= j0: continue
            bm = bad_mask(elems, d) & W
            if not bm.any(): continue
            nd += 1
            assert (P[0] - P[1]) % d == 0 and (Q[0] - Q[1]) % d == 0, (label, d)
            Xd = bm.reshape(16, 1 << 20).any(axis=0)
            assert not (Xd & ~bc[d]).any(), (label, d)
            e = d // 3 ** vp(d, 3)
            for g in ds:
                if g % 3 != 0 and e % g == 0:
                    assert not (Xd & bc[g]).any(), (label, d, g)
        tested += 1; pairs_d += nd
        if P[0] != P[1] or Q[0] != Q[1]: uneq += 1
        print(label.strip()[:70], '| |W| =', int(W.sum()), '| divisors d with a signing of W bad at d:', nd, flush=True)
print(f'RESULT: Lemma W+ in full asserted on {tested} multisets ({uneq} with a pair of unequal elements), {pairs_d} pairs (multiset, d) with signings of W; no failure')
