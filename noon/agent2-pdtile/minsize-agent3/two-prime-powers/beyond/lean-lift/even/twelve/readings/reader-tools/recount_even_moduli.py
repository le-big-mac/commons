"""Reader of round 31, 29 November 2026.  Recount, from the definition, of the two multisets of section 31 on even
moduli.  A signing eps of a multiset B on Z_n is bad if sum_i eps_i * zeta^(b_i) = 0 for some n-th root of unity zeta,
that is, for some divisor d of n, at a primitive d-th root of unity.

Exact path (integers only): for d = q_1 ... q_k (prime powers), Z[zeta_d] is the tensor product of the Z[zeta_(q_j)],
and Z[zeta_q] = Z[x]/(Phi_q), Phi_(p^e)(x) = 1 + x^(p^(e-1)) + ... + x^((p-1) p^(e-1)).  zeta_d^b is the tensor with a
single 1 at (b mod q_1, ..., b mod q_k); along each axis the slice k = p-1 is subtracted from the slices k = 0..p-2
(index r = k * p^(e-1) + s).  The signed sum is 0 iff the reduced integer tensor is 0.

Second path (floating point, only as a cross-check): |sum eps_i exp(2 pi i b_i / d)| < 1e-9.

No program of the author or of anyone else is imported."""
import sys
from itertools import product
import numpy as np


def factor(n):
    f, p = [], 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p; e += 1
            f.append((p, e))
        p += 1
    if n > 1: f.append((n, 1))
    return f


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def reduced(B, d):
    """matrix (len(B), phi(d)) of integers: the coordinates of zeta_d^b in the tensor basis"""
    fs = factor(d)
    if not fs:
        return np.ones((len(B), 1), dtype=np.int64)
    qs = [p ** e for p, e in fs]
    rows = []
    for b in B:
        T = np.zeros(qs, dtype=np.int64)
        T[tuple(b % q for q in qs)] = 1
        for ax, (p, e) in enumerate(fs):
            T = np.moveaxis(T, ax, 0)
            sh = T.shape
            T = T.reshape((p, p ** (e - 1)) + sh[1:])
            T = T[:p - 1] - T[p - 1:p]
            T = T.reshape(((p - 1) * p ** (e - 1),) + sh[1:])
            T = np.moveaxis(T, 0, ax)
        rows.append(T.reshape(-1))
    V = np.array(rows, dtype=np.int64)
    assert np.abs(V).max() <= 1
    return V


def signings(m):
    return np.array(list(product((1, -1), repeat=m)), dtype=np.int64)


def count(B, n, label, per_divisor=True):
    m = len(B); S = signings(m)
    bad_exact = np.zeros(len(S), dtype=bool); bad_float = np.zeros(len(S), dtype=bool)
    lines = []
    for d in divisors(n):
        V = reduced(B, d)
        keep = np.abs(V).sum(axis=0) > 0
        V = np.unique(V[:, keep], axis=1) if keep.any() else np.zeros((m, 1), dtype=np.int64)
        R = S @ V                                   # exact: entries bounded by m
        be = (R == 0).all(axis=1)
        z = np.exp(2j * np.pi * (np.array(B) % d) / d)
        bf = np.abs(S @ z) < 1e-9
        assert (be == bf).all(), ('exact and floating paths differ at divisor', d)
        new = int((be & ~bad_exact).sum())
        if be.any(): lines.append('      divisor %d: %d bad there, %d not bad at a smaller divisor' % (d, int(be.sum()), new))
        bad_exact |= be; bad_float |= bf
    c = int(bad_exact.sum())
    print('%s: %s on Z_%d (%d elements, %d divisors): %d bad signings of %d (floating cross-check: %d)'
          % (label, sorted(B), n, m, len(divisors(n)), c, 2 ** m, int(bad_float.sum())), flush=True)
    if per_divisor:
        for l in lines: print(l)
    return c


def classes(B, q):
    c = {}
    for i, b in enumerate(B): c.setdefault(b % q, []).append(i)
    return c


def structure_thirteen(B, n):
    """conditions (i) to (vi) as section 31's box words them, for a multiset on a modulus without a repeated prime
    (then the only level of each prime is the first one, and all thirteen lie in one class modulo p^0)"""
    assert all(e == 1 for p, e in factor(n))
    out = {}
    c3 = classes(B, 3); sizes3 = sorted((len(v) for v in c3.values()), reverse=True)
    out['(i) split modulo 3 is (11,1,1)'] = sizes3 == [11, 1, 1]
    u = [v[0] for v in c3.values() if len(v) == 1]
    c5 = classes(B, 5); sizes5 = sorted((len(v) for v in c5.values()), reverse=True)
    out['(ii) modulo 5: one class of nine and four single elements'] = sizes5 == [9, 1, 1, 1, 1]
    s5 = [v[0] for v in c5.values() if len(v) == 1]
    c7 = classes(B, 7); sizes7 = sorted((len(v) for v in c7.values()), reverse=True)
    out['(iii) modulo 7: one class of seven and six single elements'] = sizes7 == [7, 1, 1, 1, 1, 1, 1]
    s7 = [v[0] for v in c7.values() if len(v) == 1]
    c11 = classes(B, 11); sizes11 = sorted((len(v) for v in c11.values()), reverse=True)
    out['(iv) modulo 11: one class of three and ten single elements'] = sizes11 == [3] + [1] * 10
    c13 = classes(B, 13)
    out['(v) modulo 13: all thirteen classes occupied (live)'] = len(c13) == 13
    idx = u + s5 + s7
    out['(vi) u_1, u_2, the four of 5 and the six of 7 are twelve different elements'] = len(idx) == 12 and len(set(idx)) == 12
    triple = [v for v in c11.values() if len(v) == 3]
    kinds = []
    if triple:
        for i in triple[0]:
            kinds.append('single of 3' if i in u else 'single of 5' if i in s5 else 'single of 7' if i in s7 else 'the thirteenth')
    return out, kinds


if __name__ == '__main__':
    # self-test of the counter on things with known counts by hand
    assert count([0, 0], 3, 'self-test', False) == 2          # two equal elements: opposite signs
    assert count([0, 1, 2], 3, 'self-test', False) == 2       # 1 + w + w^2 = 0 and its negative
    # [0, 1] on Z_2: opposite signs vanish at 1, equal signs vanish at -1: all four signings are bad
    # (my first expectation here, 2, was wrong: I had forgotten the root 1; the counter was right)
    assert count([0, 1], 2, 'self-test', False) == 4
    assert count([0, 0, 0, 0], 5, 'self-test', False) == 6    # four equal elements: the signs add up to 0
    assert count([0, 1, 2, 3, 4], 5, 'self-test', False) == 2 # five different classes modulo 5: all signs equal
    assert count([0, 3, 6], 9, 'self-test', False) == 2       # 1 + w + w^2 at the level 2 of 3
    print()
    T90 = [5, 22, 22, 26, 26, 38, 38, 50, 72, 72, 74, 74]
    T30030 = [0, 3000, 6000, 9702, 11004, 11010, 11718, 14010, 22020, 25020, 26600, 26796, 28315]
    c90 = count(T90, 90, 'TWELVE, even modulus')
    r45 = sorted(b % 45 for b in T90)
    print('   reduced modulo 45:', r45, '; equal to two elements at each of 5, 22, 26, 27, 29, 38:', r45 == sorted([5, 22, 26, 27, 29, 38] * 2))
    print('   elements at 45 or more (moved by 45 against the residue below 45):', [b for b in T90 if b >= 45], len([b for b in T90 if b >= 45]))
    c45 = count(r45, 45, 'TWELVE, odd part')
    print('   on Z_90: %d = 2 x %d: %s; share %d/4096; good share %d/4096' % (c90, c45, c90 == 2 * c45, c90, 4096 - c90))
    print()
    c30030 = count(T30030, 30030, 'THIRTEEN, even modulus', per_divisor=False)
    r = [b % 15015 for b in T30030]
    print('   reduced modulo 15015:', sorted(r))
    print('   elements at 15015 or more:', [b for b in T30030 if b >= 15015], len([b for b in T30030 if b >= 15015]))
    st, kinds = structure_thirteen(r, 15015)
    for k, v in st.items(): print('   ', k, ':', v)
    print('    the three elements that share a class modulo 11 are:', kinds)
    c15015 = count(r, 15015, 'THIRTEEN, odd part')
    print('   on Z_30030: %d = 2 x %d: %s; share %d/8192; good share %d/8192' % (c30030, c15015, c30030 == 2 * c15015, c30030, 8192 - c30030))
    print()
    # section 30's multiset (apart.md) for comparison of the triple of 11
    APART = [0, 11935, 8855, 13146, 12432, 11718, 11004, 6000, 10005, 14010, 3000, 7005, 11010]
    st, kinds = structure_thirteen(APART, 15015)
    print('section 30\'s multiset on Z_15015:', all(st.values()), '(i) to (vi); the triple of 11:', kinds)
    count(APART, 15015, 'section 30\'s multiset', per_divisor=False)
    LIFT_B = [0, 3000, 6000, 11004, 11010, 14010, 22020, 23870, 25020, 26733, 26950, 27447, 28161]
    print('   the lift printed in even_lift13b.out reduces to it modulo 15015:', sorted(b % 15015 for b in LIFT_B) == sorted(APART))
    count(LIFT_B, 30030, 'the lift printed in even_lift13b.out', per_divisor=False)
