# Referee jb's decoration of 28 elements on Z_175 (pairs for 5 on two levels and pairs for 7), checked by a program
# of my own: K_same - 1 exactly, by the tuples of the sums of the 14 pairs (each sum -2, 0, 2 with 1, 2, 1 signings),
# every tuple, every divisor of 175, in the integer vectors of jlib (not the referee's residues modulo a prime).
# Then, by the identity of Lemma J1 (iii) and NOT by a count of signings: |N'| of h copies beside it against (J2).
import sys
from math import comb
from fractions import Fraction as Fr
import numpy as np
from jlib import divisors, powvecs


def crt(a, pa, b, pb):
    return next(t for t in range(pa * pb) if t % pa == a and t % pb == b)


def k_by_pairs(E, Mod):
    k = len(E)
    r = 2 * k
    idx = np.indices((3,) * k, dtype=np.int8).reshape(k, -1).T          # (3^k, k), entries 0, 1, 2
    W = np.left_shift(np.int64(1), (idx == 1).sum(axis=1).astype(np.int64))   # 2 for a sum 0, 1 for a sum +-2
    assert int(W.sum()) == 1 << r
    sums = (idx.astype(np.int8) - 1) * 2
    T = sums.shape[0]
    ex, va = [], []
    divs = divisors(Mod)
    for d in divs:
        V = powvecs(d)[[e % d for e in E]]
        e_ = np.empty(T, dtype=bool)
        v_ = np.empty(T, dtype=np.int32)
        for a in range(0, T, 100000):
            R = sums[a:a + 100000].astype(np.int64) @ V
            e_[a:a + 100000] = ~np.any(R[:, 1:], axis=1)
            v_[a:a + 100000] = -R[:, 0]
        ex.append(e_)
        va.append(v_)
    assert divs[0] == 1 and ex[0].all()
    same = 0
    cnt = {}
    for j in range(1, len(divs)):
        new = ex[j] & (va[j] != va[0])
        for i in range(1, j):
            new &= ~(ex[i] & (va[i] == va[j]))
        vv = va[j][new]
        ww = W[new]
        for v in np.unique(vv):
            s = int(ww[vv == v].sum())
            cnt[int(v)] = cnt.get(int(v), 0) + s
            if (int(v) - r) % 2 == 0:
                same += s
    return r, same, cnt


def report(name, E, Mod):
    assert len(set(E)) == len(E) and all(e % Mod for e in E)
    r, same, cnt = k_by_pairs(E, Mod)
    k1 = Fr(same, 1 << r)
    print('%s: r = %d, K_same - 1 = %s = %.10f ; /0.009271 = %.4f ; below 0.009271: %s' % (name, r, k1, float(k1), float(k1 / Fr(9271, 10 ** 6)), k1 < Fr(9271, 10 ** 6)))
    print('   the values other than v_1, with the number of signings (counted with weights) at which each is a new value: %s' % sorted(cnt.items()))
    first = None
    line = []
    for h in list(range(2, 2001, 2)):
        Np = sum(cv * comb(h, (h + v) // 2) for v, cv in cnt.items() if abs(v) <= h and (h + v) % 2 == 0)
        ratio = Fr(Np * 10 ** 6, 9271 * comb(h, h // 2) * (1 << r))
        assert ratio < 1
        if first is None and ratio > Fr(9, 10):
            first = h
        if h in (2, 10, 22, 210, 212, 1000, 2000):
            line.append('h = %d: %.4f' % (h, float(ratio)))
    print('   |N\'|/(0.009271 c_h 2^m) for h copies beside it, by the identity (iii): %s ; least even h with ratio above 0.9: %s' % ('; '.join(line), first))


# self-test: pairs for 5 on Z_5 must give 1/128, pairs for 5 and 7 on Z_35 must give 2177/262144 (= (129/128)(2049/2048) - 1)
report('pairs for 5, Z_5', [1, 2, 3, 4], 5)
report('pairs for 5 and for 7, Z_35', [crt(t, 5, 0, 7) for t in range(1, 5)] + [crt(0, 5, u, 7) for u in range(1, 7)], 35)
E = [crt(t, 25, 0, 7) for t in range(1, 5)] + [crt(5 * t, 25, 0, 7) for t in range(1, 5)] + [crt(0, 25, u, 7) for u in range(1, 7)]
print('the fourteen elements on Z_175, each taken twice:', E)
report('pairs for 5 on two levels and pairs for 7, Z_175', E, 175)
