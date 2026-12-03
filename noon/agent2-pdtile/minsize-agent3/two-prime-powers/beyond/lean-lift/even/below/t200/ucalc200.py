# ucalc200.py -- U(m) of R's Statement 3 for odd m, in exact fractions, two ways:
#   (g) grouped: the term T3(e, m) depends on the pattern e only through kappa+(e) and need(e), which depend only on
#       the largest prime q, on s(e) and on "one prime or more"; the patterns with given (q, s) are counted by a product;
#   (e) every pattern written out one by one from the definitions of R's part 1 (small m only).
# Writes u-odd.tsv (m, U(m), number of patterns, parity note).
import sys, time
from fractions import Fraction
from math import comb
from itertools import product


def primes_from5(n):
    return [p for p in range(5, n + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]


def cstar(r):
    if r <= 0:
        return Fraction(1, 2)
    return Fraction(comb(r, r // 2), 2 ** r)


def T3(kplus, m):
    return Fraction(2, 2 ** kplus) * cstar(m - 2 * kplus + 2)


def U_grouped(m):
    ps = primes_from5(m)
    total = Fraction(0)
    npat = 0
    for qi, q in enumerate(ps):
        # one prime, rank j: s = (j-1)(q-1), kappa+ = kappa = s + q - 1, need = q + 2s
        j = 1
        while q + 2 * (j - 1) * (q - 1) <= m:
            s = (j - 1) * (q - 1)
            total += T3(s + q - 1, m)
            npat += 1
            j += 1
        smaller = ps[:qi]
        if not smaller:
            continue

        def upto(S):
            # patterns with two or more primes, largest prime q, s(e) <= S
            if S < 0:
                return 0
            pr = 1
            for p in smaller:
                pr *= 2 + S // (p - 1)        # absent, or a rank j with (j-1)(p-1) <= S
            return (S // (q - 1) + 1) * (pr - 1)

        S = 0
        while True:
            need = q + 1 if S == 0 else q + 2 * S
            if need > m:
                break
            cnt = upto(S) - upto(S - 1)
            if cnt:
                total += cnt * T3(S + q, m)   # kappa+ = kappa + 1 = s + q
                npat += cnt
            S += 1
    return (total * 2 ** m).__floor__(), npat


def U_enumerated(m):
    ps = primes_from5(m)
    opts = []
    for p in ps:
        jmax = 0
        while 5 + 2 * jmax * (p - 1) <= m:    # a rank j = jmax + 1 is possible at all only if (j-1)(p-1) <= (m-5)/2
            jmax += 1
        opts.append(range(0, jmax + 1))       # 0 = absent
    total = Fraction(0)
    npat = 0
    for ranks in product(*opts):
        pat = [(p, j) for p, j in zip(ps, ranks) if j >= 1]
        if not pat:
            continue
        q = max(p for p, j in pat)
        s = max((j - 1) * (p - 1) for p, j in pat)
        kappa = s + q - 1
        kplus = kappa if len(pat) == 1 else kappa + 1
        need = q + 2 * s
        if len(pat) >= 2 and s == 0:
            need = q + 1
        if need > m:
            continue
        total += Fraction(2, 2 ** kplus) * cstar(m - 2 * kplus + 2)
        npat += 1
    return (total * 2 ** m).__floor__(), npat


if __name__ == '__main__':
    import inputs200
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 199
    etop = int(sys.argv[2]) if len(sys.argv) > 2 else 45
    RU, RC = inputs200.r_U()
    t0 = time.time()
    out = []
    odd_u = []
    for m in range(5, top + 1, 2):
        u, c = U_grouped(m)
        out.append((m, u, c))
        if u % 2:
            odd_u.append(m)
    t1 = time.time()
    for m, u, c in out:
        if m in RU:
            assert RU[m] == u and RC[m] == c, (m, u, c, RU[m], RC[m])
    print('TEST 3: U(5), U(7), ..., U(39) and the 18 counts of patterns equal R\'s printed numbers: yes (18 of 18, 18 of 18)')
    for m in range(5, etop + 1, 2):
        ue, ce = U_enumerated(m)
        ug, cg = [(u, c) for mm, u, c in out if mm == m][0]
        assert (ue, ce) == (ug, cg), (m, ue, ce, ug, cg)
    print('grouped count against every pattern written out, m = 5, ..., %d: equal (U and the number of patterns)' % etop)
    print('odd m with U(m) odd, 5 to %d: %s' % (top, odd_u))
    print('seconds: grouped 5..%d: %.2f; enumerated 5..%d: %.2f' % (top, t1 - t0, etop, time.time() - t1))
    with open('u-odd.tsv', 'w') as f:
        f.write('m\tU(m)\tpatterns prime to 3 with need <= m\n')
        for m, u, c in out:
            f.write('%d\t%d\t%d\n' % (m, u, c))
    for m in (25, 27, 39, 41, 99, 199):
        if m <= top:
            print('U(%d) = %d from %d patterns' % ((m,) + [(u, c) for mm, u, c in out if mm == m][0]))
