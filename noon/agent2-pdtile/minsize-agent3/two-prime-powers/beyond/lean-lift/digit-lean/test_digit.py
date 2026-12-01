# test of the four statements fixed for Lean in Pnq/EvenShift.lean and Pnq/EvenDigit.lean, in their own form
# (exponents e, signings as Booleans, "bad at d" = the signed sum vanishes at a primitive d-th root of unity):
#   C: bad at d depends only on the exponents modulo d;          S: adding c to all exponents changes nothing (d > 0);
#   M: (m e) bad at d  iff  e bad at d / gcd(d, m)  (m, d > 0);  D: the inequality with flipDigit j, all e ≡ c mod 2^j.
# exact arithmetic: the signed sum reduced modulo the cyclotomic polynomial over the integers
import itertools, random, sys
from math import gcd
def divs(n): return [d for d in range(1, n + 1) if n % d == 0]
CYC = {}
def cyc(n):
    """coefficients of the n-th cyclotomic polynomial, lowest first"""
    if n not in CYC:
        num = [-1] + [0] * (n - 1) + [1]
        for d in divs(n):
            if d < n:
                q = cyc(d); out = [0] * (len(num) - len(q) + 1); r = num[:]
                for i in range(len(out) - 1, -1, -1):
                    out[i] = r[i + len(q) - 1]
                    for j2, c in enumerate(q): r[i + j2] -= out[i] * c
                assert not any(r); num = out
        CYC[n] = num
    return CYC[n]
def badat(e, eps, d):
    """does the d-th cyclotomic polynomial divide sum of ±X^e ?"""
    if not e: return True
    p = [0] * (max(e) + 1)
    for x, s in zip(e, eps): p[x] += 1 if s else -1
    q = cyc(d); r = p[:]
    for i in range(len(r) - len(q), -1, -1):
        c = r[i + len(q) - 1]
        if c:
            for j2, cc in enumerate(q): r[i + j2] -= c * cc
    return not any(r)
def run(seed):
    rng = random.Random(seed); m = rng.randint(1, 7); res = {}
    # C, S, M on one random case
    e = [rng.randrange(40) for _ in range(m)]; d = rng.randint(1, 24); c = rng.randrange(9); mm = rng.randint(1, 12)
    e2 = [x % d + d * rng.randrange(3) for x in e]
    for eps in itertools.product([False, True], repeat=m):
        b = badat(e, eps, d)
        res['C'] = res.get('C', True) and (b == badat(e2, eps, d)) and (b == badat([x % d for x in e], eps, d))
        res['S'] = res.get('S', True) and (b == badat([c + x for x in e], eps, d))
        res['M'] = res.get('M', True) and (badat([mm * x for x in e], eps, d) == badat(e, eps, d // gcd(d, mm)))
    # D: all exponents congruent to c0 modulo 2^j
    j = rng.randint(0, 3); K = rng.randint(0, 4); nn = rng.choice([1, 3, 5, 7, 9, 15, 21]); c0 = rng.randrange(2 ** j)
    if seed % 2:
        e = [c0 + 2 ** j * rng.randrange(rng.choice([2, 4, 8, 30])) for _ in range(m)]
    else:  # the second family: few residues modulo the odd part, so that many signings are bad and the inequality is tight
        S = rng.sample(range(nn), min(nn, rng.choice([1, 1, 2]))); top = 2 ** (K + 2) * nn
        e = [c0 + 2 ** j * rng.choice([x for x in range(top) if x % nn in S]) for _ in range(m)]
    def flip(eps): return tuple((not eps[i]) if (e[i] // 2 ** j) % 2 == 1 else eps[i] for i in range(m))
    L1 = L2 = R1 = R2 = 0; D, Dn = divs(2 ** K * nn), divs(nn)
    # for speed the exponents are reduced modulo each divisor first (statement C, which is tested above without this)
    red = {x: [y % x for y in e] for x in D}
    for eps in itertools.product([False, True], repeat=m):
        f = flip(eps); b = [x for x in Dn if badat(red[x], eps, x)]; bf = [x for x in Dn if badat(red[x], f, x)]
        L1 += bool(b) or any(badat(red[x], eps, x) for x in D if x not in Dn); L2 += bool(b) and bool(bf); R1 += bool(b); R2 += bool(set(b) & set(bf))
    res['D'] = L1 + L2 <= 2 * R1 + R2
    return res, (j, K, L1, L2, R1, R2)
def sides(e, K, nn, digit):
    m = len(e); D, Dn = divs(2 ** K * nn), divs(nn); red = {x: [y % x for y in e] for x in D}; L1 = L2 = R1 = R2 = 0
    for eps in itertools.product([False, True], repeat=m):
        f = tuple((not eps[i]) if (e[i] >> digit) & 1 else eps[i] for i in range(m))
        b = [x for x in Dn if badat(red[x], eps, x)]; bf = [x for x in Dn if badat(red[x], f, x)]
        L1 += bool(b) or any(badat(red[x], eps, x) for x in D if x not in Dn); L2 += bool(b) and bool(bf); R1 += bool(b); R2 += bool(set(b) & set(bf))
    return L1, L2, R1, R2
# planted cases: the ruler can tell the right statement from two wrong ones.  Found by explore_wrong_digit.py and
# explore_wrong_digit2.py.  (1) K = 1, n' = 3, parities differ: with digit 0 the inequality holds, with digit 1 (for
# which the exponents do not all agree modulo 2) it fails.  (2) K = 2, n' = 9, digit 1, parities differ: it fails.
for e, K, nn, digit, holds in (([9, 0, 0, 2, 10, 10, 8, 0], 1, 3, 0, True), ([9, 0, 0, 2, 10, 10, 8, 0], 1, 3, 1, False),
                               ([276, 38, 258, 6, 64, 37, 276, 200], 2, 9, 1, False), ([276, 38, 258, 6, 64, 37, 276, 200], 2, 9, 0, True)):
    t = sides(e, K, nn, digit); ok = t[0] + t[1] <= 2 * t[2] + t[3]
    print('planted:', e, 'K', K, "n'", nn, 'digit', digit, ': the four counts', t, '; the inequality', 'holds' if ok else 'FAILS', '; as expected' if ok == holds else '; NOT AS EXPECTED')
    assert ok == holds
N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
bad = {k: 0 for k in 'CSMD'}; eq = strict = tight = jpos = jbig = 0
for s in range(N):
    res, t = run(s)
    for k in 'CSMD':
        if not res[k]: bad[k] += 1; print('VIOLATION', k, s, t)
    eq += (t[2] + t[3] == 2 * t[4] + t[5]); strict += (t[3] > t[5]); tight += (t[3] > t[5] and t[2] + t[3] == 2 * t[4] + t[5]); jpos += t[0] > 0; jbig += t[0] > t[1]
print('cases', N, '; violations', bad, '; D with equality', eq, '; D with the second term above the last', strict, '; of those with equality', tight, '; with j > 0', jpos, '; with j > K', jbig)
