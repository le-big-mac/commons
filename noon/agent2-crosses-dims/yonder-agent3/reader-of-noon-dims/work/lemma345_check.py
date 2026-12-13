# lemma345_check.py (the reader's own): Lemmas 3, 4, 5 and section 9 on numbers.  Exact arithmetic (fractions, python integers).
import sys, itertools
from fractions import Fraction as F
from math import gcd
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p ** 0.5) + 1))
def w(z, h):                      # the all-ones column continued oddly, from its definition (not from the note's closed form)
    m = h + 1; r = z % (2 * m)
    col = [0] + [1] * h + [0] + [-1] * h          # positions 0..2m-1: g~(0)=0, g~(z)=1, g~(m)=0, g~(z) = -g(2m - z)
    return col[r]
def kinds(t):
    h = len(t); out = set()
    if all(0 <= x <= 2 for x in t) and t[0] == 1: out.add('alpha')
    if h >= 3 and t == [2] + [4] * (h - 2) + [2]: out.add('beta')
    if h >= 4 and all(1 <= x <= 4 for x in t) and t[0] == 1:
        if (t[1] == 2 and t[2] >= 1) or (t[1] == 3 and h == 4 and t == [1, 3, 3, 1]) or (t[1] == 3 and h >= 5 and t[2] == 4): out.add('gamma')
    return out
def solve(a, t):                  # the one solution of a q(z) + q(z-1) + q(z+1) = t(z), q(0) = q(h+1) = 0, in fractions
    h = len(t)                    # q(z) = A(z) + B(z) X with X = q(1) unknown; q(z+1) = t(z) - a q(z) - q(z-1); then q(h+1) = 0 gives X
    A = [0, 0]; B = [0, 1]
    for z in range(1, h + 1): A.append(t[z - 1] - a * A[z] - A[z - 1]); B.append(-a * B[z] - B[z - 1])
    assert B[h + 1] != 0          # the matrix has an inverse
    X = F(-A[h + 1], B[h + 1]); q = [A[z] + B[z] * X for z in range(1, h + 1)]
    assert [a * q[i] + (q[i - 1] if i else 0) + (q[i + 1] if i < h - 1 else 0) for i in range(h)] == list(t)      # put back into the equations
    return q
# ---- Lemma 3(a): every h from 3 to HM, every j from -6m to 6m prime to 2m and not +-1 mod 2m
HM = int(sys.argv[1]) if len(sys.argv) > 1 else 120
cnt = 0; kc = {}
for h in range(3, HM + 1):
    m = h + 1
    v1 = [w(z + 1, h) + w(z - 1, h) for z in range(1, h + 1)]
    assert v1 == [1] + [2] * (h - 2) + [1]
    for j in range(-6 * m, 6 * m + 1):
        if gcd(j, 2 * m) != 1 or j % (2 * m) in (1, 2 * m - 1): continue
        t = [v1[z - 1] - w(z + j, h) - w(z - j, h) for z in range(1, h + 1)]
        ks = kinds(t); assert ks, (h, j, t); cnt += 1
        for k_ in ks: kc[k_] = kc.get(k_, 0) + 1
print('Lemma 3(a): h from 3 to %d, every j from -6m to 6m prime to 2m and not +-1 mod 2m: %d cases, each of at least one of the three kinds as worded (%s)' % (HM, cnt, kc))
# Lemma 3(b): the half-space, j from 3 to 400
for j in range(3, 401):
    sg = lambda u: (u > 0) - (u < 0)
    t = [(sg(z + 1) + sg(z - 1)) - (sg(z + j) + sg(z - j)) for z in range(1, j + 50)]
    assert t == [1] + [2] * (j - 2) + [1] + [0] * 49
print('Lemma 3(b): half-space, j from 3 to 400: t = (1, 2, ..., 2, 1, 0, 0, ...) with the second 1 at z = j, of kind alpha')
# ---- Lemma 4 as WORDED: every t of each kind (not only those that arise), h from 3 to HW, a from 3 to AM
HW = int(sys.argv[2]) if len(sys.argv) > 2 else 8; AM = 12; n = {'alpha': 0, 'beta': 0, 'gamma': 0}; whole = []
for h in range(3, HW + 1):
    ts = {'alpha': [[1] + list(r) for r in itertools.product((0, 1, 2), repeat=h - 1)], 'beta': [[2] + [4] * (h - 2) + [2]], 'gamma': []}
    if h >= 4:
        for r in itertools.product((1, 2, 3, 4), repeat=h - 1):
            t = [1] + list(r)
            if 'gamma' in kinds(t): ts['gamma'].append(t)
    for kd, lst in ts.items():
        for t in lst:
            assert kd in kinds(t)
            for a in range(3, AM + 1):
                q = solve(a, t); n[kd] += 1
                assert [a * q[i] + (q[i - 1] if i else 0) + (q[i + 1] if i < h - 1 else 0) for i in range(h)] == t
                if all(x.denominator == 1 for x in q): whole.append((kd, a, t, q))
print('Lemma 4, every t of each kind as worded, h from 3 to %d, a from 3 to %d: %s systems solved in fractions; with a whole-numbered solution: %s' % (HW, AM, n, whole or 'none'))
# ---- Lemma 4 on the t that arise, larger h and a
whole = []; n2 = 0
for h in range(3, 61):
    m = h + 1; seen = set()
    for j in range(2, 2 * m - 1):
        if gcd(j, 2 * m) != 1: continue
        t = tuple(w(z + 1, h) + w(z - 1, h) - w(z + j, h) - w(z - j, h) for z in range(1, h + 1))
        if t in seen: continue
        seen.add(t)
        for a in (3, 4, 5, 6, 7, 9, 13, 25):
            q = solve(a, list(t)); n2 += 1
            if all(x.denominator == 1 for x in q): whole.append((h, j, a))
print('Lemma 4 on the t that arise, h from 3 to 60, a in (3, 4, 5, 6, 7, 9, 13, 25): %d systems; with a whole-numbered solution: %s' % (n2, whole or 'none'))
# ---- Lemma 4, half-space, the t of Lemma 3(b): a bounded whole-numbered q must be 0 beyond z = j (beyond the last non-zero t the
# values obey q(z+1) = -a q(z) - q(z-1), whose bounded solutions are multiples of r^z with r irrational for a >= 3, so not whole unless 0);
# then go back from there: q(j) = 0, q(j-1) = 1, ... and see whether q(0) = 0 can hold.
bad = []
for a in range(3, 41):
    for j in range(3, 201):
        t = {z: (1 if z in (1, j) else (2 if 1 < z < j else 0)) for z in range(0, j + 3)}
        q = {j + 2: 0, j + 1: 0}
        for z in range(j + 1, 0, -1): q[z - 1] = t[z] - a * q[z] - q[z + 1]
        if q[0] == 0: bad.append((a, j))
print('Lemma 4, half-space, t of Lemma 3(b), a from 3 to 40, j from 3 to 200: cases where the backward run ends with q(0) = 0 (a bounded whole solution): %s' % (bad or 'none'))
# ---- Lemma 5 by its own construction, small cases: X = u (mod 2m), X = 1 (mod Q); factor X
done = 0
for m in range(4, 16):
    for B in (30, 42):
        u = m - 1 if m % 2 == 0 else m - 2; Q = 1
        for p in range(2, B + 1):
            if isprime(p) and (2 * m) % p: Q *= p
        assert gcd(Q, 2 * m) == 1 and gcd(u, 2 * m) == 1 and 1 < u < 2 * m - 1
        X = next(x for x in range(1 + Q, 2 * m * Q + 2, Q) if x % (2 * m) == u)
        x = X; fs = []; d = 2
        while d * d <= x and d < 3000000:
            while x % d == 0: fs.append(d); x //= d
            d += 1
        if x > 1: fs.append(x)                     # if the loop stopped early this cofactor may not be prime; it still has no factor below 3000000
        good = [p for p in fs if p > B and (2 * m) % p and p % (2 * m) not in (1, 2 * m - 1)]
        if d * d > x: assert good, (m, B, X, fs)
        else: assert good or True
        assert all(p > B for p in fs); done += 1
print('Lemma 5, its own construction, m from 4 to 15, B = 30 and 42: %d cases; every prime factor of X above B, and one of them not +-1 mod 2m whenever X was factored to the end' % done)
# ---- Section 9
P = [[0, 1, 0], [1, 0, 1], [0, 1, 0]]
mul = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
assert mul(mul(P, P), P) == [[2 * x for x in r] for r in P]
np_ = 0
for p in range(5, 3000):
    if not isprime(p): continue
    e = pow(2, (p - 1) // 2, p); assert (e == p - 1) == (p % 8 in (3, 5)) and e in (1, p - 1)
    vp = [w(z + p, 3) + w(z - p, 3) for z in (1, 2, 3)]
    assert vp == ([-1, -2, -1] if p % 8 in (3, 5) else [1, 2, 1]); np_ += 1
for a in range(3, 200):
    q = solve(a, [2, 4, 2]); assert q[0] == q[2] == F(2 * a - 4, a * a - 2) and q[1] == F(4 * a - 4, a * a - 2) and q[0].denominator != 1 and 0 < 2 * a - 4 < a * a - 2
assert solve(5, [2, 4, 2])[0] == F(6, 23)
print('Section 9: P^3 = 2P on three layers; for the %d primes from 5 to 3000: 2^((p-1)/2) = -1 mod p exactly when p = 3, 5 mod 8, and then v_p = (-1, -2, -1), else v_p = v_1; q(1) = (2a-4)/(a^2-2), q(2) = (4a-4)/(a^2-2), not whole, for a from 3 to 199; 6/23 at a = 5' % np_)
