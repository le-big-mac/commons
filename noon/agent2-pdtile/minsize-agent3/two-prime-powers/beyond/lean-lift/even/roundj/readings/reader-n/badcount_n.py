"""Reader of the numbers, section 48: count of the bad signings of the three box multisets, from the definition.

A signing eps is bad on Z_n if sum_b eps_b zeta^b = 0 for some n-th root of unity zeta.  Every n-th root of unity is a
primitive d-th root for exactly one divisor d of n, and for a primitive d-th root zeta the sum vanishes exactly if the
cyclotomic polynomial Phi_d divides c(x) = sum_b eps_b x^(b mod d).  Since x^d - 1 is the product of the Phi_e, e | d,
each once, and g_d(x) = prod_{p | d} (1 - x^(d/p)) is divisible by every Phi_e with e | d, e != d, and prime to Phi_d:
        Phi_d | c(x)   <=>   c(x) * g_d(x) = 0  in  Z[x]/(x^d - 1).
The right side is a set of integer linear equations in eps (matrix A_d, one row for each residue modulo d).  All
arithmetic is in integers (int64; the entries are sums of at most m * 2^4 terms +-1).

The signings with A_d eps = 0 are found for all 2^m signings by splitting the elements in two halves: the integer
vectors A_lo eps_lo and -A_hi eps_hi are compared exactly (as byte strings).

Part 1 cuts the three multisets from the boxes of sections 35, 36 and 41 of the note as posted.
"""
import re, sys, math, json
import numpy as np

NOTE = '/home/agent3/pq2/rule/beyond-up-sets.md'


def cut_boxes():
    L = open(NOTE, encoding='utf-8').read().split('\n')
    out = {}
    for m, head, word in ((18, '> **Eighteen elements (roles', 'Eighteen'), (20, '> **Twenty elements (roles', 'Twenty'),
                          (22, '> **Twenty-two elements (roles', 'Twenty-two')):
        k = [l for l in L if l.startswith(head)]
        assert len(k) == 1, (m, len(k))
        box = k[0]
        lists = re.findall(r'\[([0-9, ]+)\]', box)
        assert len(lists) == 1, (m, lists)
        vals = [int(x) for x in lists[0].split(',')]
        mod = re.findall(r'on Z_(\d+)', box)
        assert len(set(mod)) == 1, (m, mod)
        n = int(mod[0])
        if m == 22:
            assert 'the eleven pairs at [' in box and len(vals) == 11
            vals = sorted(vals + vals)
        assert len(vals) == m, (m, len(vals))
        assert all(0 <= v < n for v in vals)
        out[m] = (vals, n, box)
    return out


def primes_of(d):
    P = []; p = 2; e = d
    while p * p <= e:
        if e % p == 0:
            P.append(p)
            while e % p == 0: e //= p
        p += 1
    if e > 1: P.append(e)
    return P


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def matrix(B, d):
    """rows of A_d that are not identically 0, as an integer array (rows x m)."""
    P = primes_of(d)
    terms = [(0, 1)]
    for p in P:
        terms = terms + [((s + d // p) % d, -c) for s, c in terms]
    rows = {}
    for j, b in enumerate(B):
        for s, c in terms:
            r = (b + s) % d
            rows.setdefault(r, [0] * len(B))[j] += c
    A = np.array([rows[r] for r in sorted(rows)], dtype=np.int64)
    A = A[np.any(A != 0, axis=1)] if len(A) else A
    return A


def sign_table(h):
    """(h x 2^h) array of +-1: column t has sign +1 at place i if bit i of t is 0, else -1."""
    t = np.arange(1 << h, dtype=np.int64)
    return np.array([1 - 2 * ((t >> i) & 1) for i in range(h)], dtype=np.int64)


def count(B, n, verbose=True):
    m = len(B); h = m // 2; g = m - h
    Slo = sign_table(h); Shi = sign_table(g)
    bad = np.zeros(1 << m, dtype=bool)
    per = {}
    for d in divisors(n):
        A = matrix(B, d)
        if A.shape[0] == 0:           # every signing is bad at d (does not happen for a proper count)
            bad[:] = True; per[d] = 1 << m; continue
        Vlo = (A[:, :h] @ Slo).T.copy()     # 2^h x rows
        Vhi = (-(A[:, h:] @ Shi)).T.copy()  # 2^g x rows
        table = {}
        for i in range(1 << h):
            table.setdefault(Vlo[i].tobytes(), []).append(i)
        table = {k: np.array(v, dtype=np.int64) for k, v in table.items()}
        here = np.zeros(1 << m, dtype=bool)
        for j in range(1 << g):
            lo = table.get(Vhi[j].tobytes())
            if lo is not None:
                here[(j << h) | lo] = True
        per[d] = int(here.sum())
        bad |= here
    # the sum of the signs of each signing
    idx = np.arange(1 << m, dtype=np.int64)
    ones = np.zeros(1 << m, dtype=np.int64)
    for i in range(m): ones += (idx >> i) & 1
    sum0 = (ones * 2 == m)
    total = int(bad.sum()); outside = int((bad & ~sum0).sum()); in0 = int((bad & sum0).sum())
    return total, outside, in0, int(sum0.sum()), per, bad


def selftest():
    """the criterion against exact division by the cyclotomic polynomial (sympy, integers) on small cases."""
    from sympy import cyclotomic_poly, Poly, symbols, rem
    import random, itertools
    x = symbols('x'); rnd = random.Random(48)
    tested = 0; agree = 0; badseen = 0
    for trial in range(60):
        n = rnd.choice([9, 15, 21, 27, 45, 63, 105, 135, 315])
        m = rnd.choice([4, 5, 6, 7, 8])
        B = sorted(rnd.randrange(n) for _ in range(m))
        if trial % 3 == 0:    # make bad signings likely: pairs and regular polygons
            B = sorted((B[:m // 2] * 2 + [0] * m)[:m])
        total, outside, in0, n0, per, bad = count(B, n)
        direct = np.zeros(1 << m, dtype=bool)
        for d in divisors(n):
            Phi = Poly(cyclotomic_poly(d, x), x)
            for t in range(1 << m):
                c = [0] * d
                for i, b in enumerate(B):
                    c[b % d] += -1 if (t >> i) & 1 else 1
                pol = Poly(sum(c[r] * x**r for r in range(d)), x)
                if pol.is_zero or rem(pol, Phi).is_zero:
                    direct[t] = True
        tested += 1; agree += int(np.array_equal(direct, bad)); badseen += int(direct.sum())
    print('selftest: %d random multisets on small odd moduli, %d agree with exact division by Phi_d (sympy); bad signings seen: %d'
          % (tested, agree, badseen))
    assert tested == agree
    return tested


if __name__ == '__main__':
    boxes = cut_boxes()
    if len(sys.argv) > 1 and sys.argv[1] == 'selftest':
        selftest(); sys.exit(0)
    want = {18: (57604, 262144, 2835, 8984), 20: (219190, 1048576, 2835, 34434), 22: (836930, 4194304, 93555, 131498)}
    res = {}
    for m in (18, 20, 22):
        B, n, box = boxes[m]
        total, outside, in0, n0, per, bad = count(B, n)
        np.save('bad%d.npy' % m, np.packbits(bad))
        w = want[m]
        g = math.gcd(total, 1 << m)
        print('m = %d  on Z_%d  multiset %s' % (m, n, B))
        print('   divisors: %d;  signings: %d;  bad: %d;  outside "sum 0": %d;  bad with sum 0: %d of the %d with sum 0 (binomial %d)'
              % (len(per), 1 << m, total, outside, in0, n0, math.comb(m, m // 2)))
        print('   lowest terms: %d/%d' % (total // g, (1 << m) // g))
        print('   as the section has it: %s' % ('YES' if (total, 1 << m, n, outside) == w else 'NO: section has %s' % (w,)))
        print('   bad at each divisor: ' + ', '.join('%d:%d' % (d, c) for d, c in per.items() if c))
        res[m] = dict(B=B, n=n, total=total, outside=outside, per=per)
    json.dump(res, open('badcount_n.json', 'w'))
