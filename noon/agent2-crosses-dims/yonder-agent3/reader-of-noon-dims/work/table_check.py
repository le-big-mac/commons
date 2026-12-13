# table_check.py (the reader's own): the table of section 12 (two bounded directions) redone, and the 3-by-3 cross-section formulas.
# For sides h1 <= h2 <= 7 and degree k = 0..9, and every class r of primes modulo L = lcm(2(h1+1), 2(h2+1)) (r prime to L):
#   solve  (k+1) q + (sum of q over the neighbours in the rectangle) = t1(z1) + t2(z2),  t_i = v_1 - v_r for side h_i,  in fractions.
# One elimination a triple (h1, h2, k), with every different right side carried along.  A class "refutes" when the one solution is not
# whole or leaves -(k+4)..5.  Then the least prime of a refuting class above (k+5)(k+6) and above both 2(h+1).
# The outcome is compared, by this program, with the lines of the note (README.md) themselves.
import sys, re
from fractions import Fraction as F
from math import gcd
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p ** 0.5) + 1))
def wcol(h):                                  # the all-ones column continued oddly: one period, positions 0..2m-1
    return [0] + [1] * h + [0] + [-1] * h
def tvec(h, r):
    col = wcol(h); P = 2 * (h + 1); ww = lambda z: col[z % P]
    return tuple(ww(z + 1) + ww(z - 1) - ww(z + r) - ww(z - r) for z in range(1, h + 1))
def solve_many(h1, h2, k, rhss):
    """returns None if the matrix has no inverse, else the list of solutions (lists of fractions), one a right side"""
    n = h1 * h2; R = len(rhss); pos = lambda i, j: i * h2 + j
    M = [[F(0)] * (n + R) for _ in range(n)]
    for i in range(h1):
        for j in range(h2):
            row = M[pos(i, j)]; row[pos(i, j)] = F(k + 1)
            if i > 0: row[pos(i - 1, j)] = F(1)
            if i < h1 - 1: row[pos(i + 1, j)] = F(1)
            if j > 0: row[pos(i, j - 1)] = F(1)
            if j < h2 - 1: row[pos(i, j + 1)] = F(1)
            for c, rhs in enumerate(rhss): row[n + c] = F(rhs[pos(i, j)])
    for c in range(n):                         # forward elimination only, then back substitution
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None: return None
        M[c], M[p] = M[p], M[c]
        for r in range(c + 1, n):
            if M[r][c] != 0:
                f = M[r][c] / M[c][c]; Mr = M[r]; Mc = M[c]
                for x in range(c, n + R): Mr[x] -= f * Mc[x]
    sols = []
    for c in range(R):
        q = [F(0)] * n
        for r in range(n - 1, -1, -1):
            q[r] = (M[r][n + c] - sum(M[r][x] * q[x] for x in range(r + 1, n))) / M[r][r]
        sols.append(q)
    return sols
HM = 7; table = {}; named = {}
for k in range(0, 10):
    for h1 in range(1, HM + 1):
        for h2 in range(h1, HM + 1):
            L = 2 * (h1 + 1) * 2 * (h2 + 1) // gcd(2 * (h1 + 1), 2 * (h2 + 1))
            cls = [r for r in range(1, L) if gcd(r, L) == 1]
            rhs_of = {r: tuple(a + b for a in tvec(h1, r) for b in tvec(h2, r)) for r in cls}
            distinct = sorted(set(rhs_of.values()))
            sols = solve_many(h1, h2, k, distinct)
            if sols is None: table[(h1, h2, k)] = 'singular'; continue
            # put each solution back into the equations
            for rhs, q in zip(distinct, sols):
                for i in range(h1):
                    for j in range(h2):
                        s = (k + 1) * q[i * h2 + j] + sum(q[a * h2 + b] for a, b in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)) if 0 <= a < h1 and 0 <= b < h2)
                        assert s == rhs[i * h2 + j]
            bad_rhs = set(rhs for rhs, q in zip(distinct, sols) if not all(x.denominator == 1 and -(k + 4) <= x <= 5 for x in q))
            refuting = set(r for r in cls if rhs_of[r] in bad_rhs)
            table[(h1, h2, k)] = 'refuted' if refuting else 'fits'
            if refuting:
                p = max((k + 5) * (k + 6), 2 * (h1 + 1), 2 * (h2 + 1)) + 1
                while not (isprime(p) and p % L in refuting): p += 1
                named[(h1, h2, k)] = p
mine = {}
for k in range(0, 10):
    mine[k] = ', '.join('%dx%d%s' % (a, b, '?' if table[(a, b, k)] == 'singular' else '') for a in range(1, HM + 1) for b in range(a, HM + 1) if table[(a, b, k)] != 'refuted')
    print('  k = %d: NOT refuted for (h1, h2) in %s' % (k, mine[k]))
worst = max(named.values()); print('refuted cases: %d; the largest of the least primes: %d (at %s)' % (len(named), worst, [key for key, v in named.items() if v == worst]))
note = open(sys.argv[1], encoding='utf-8').read(); same = 0
for k in range(0, 10):
    m = re.search(r'(?m)^\s+k = %d: NOT refuted for \(h1, h2\) in (.*)$' % k, note); assert m, k
    if m.group(1).strip() == mine[k]: same += 1
    else: print('DIFFERS from the note at k = %d: note has %r' % (k, m.group(1)))
m = re.search(r'refuted cases: (\d+); for each the least prime .*? the largest of these primes: (\d+)', note)
print('lines of the note\'s table that are the same as mine: %d of 10; the note\'s count of refuted cases %s and largest prime %s: %s' % (same, m.group(1), m.group(2), 'the same as mine' if (int(m.group(1)), int(m.group(2))) == (len(named), worst) else 'NOT the same as mine'))
# Theorem B says: for a >= 10 (k >= 9) every pair with a side of 3 or more is refuted
assert all(table[(a, b, 9)] == 'refuted' for a in range(1, HM + 1) for b in range(a, HM + 1) if b >= 3)
print('k = 9 (a = 10, where Theorem B applies for two bounded directions): every pair with a side of 3 or more is refuted, as Theorem B says')
# the 3-by-3 cross-section for every a: t = 4 at corners, 6 at edge cells, 8 in the middle (p = 3, 5 mod 8)
for a in range(1, 80):
    rhs = tuple(x + y for x in (2, 4, 2) for y in (2, 4, 2)); assert rhs == (4, 6, 4, 6, 8, 6, 4, 6, 4)
    assert tvec(3, 3) == (2, 4, 2) == tvec(3, 5) and tvec(3, 1) == (0, 0, 0) == tvec(3, 7)
    q = solve_many(3, 3, a - 1, [rhs])[0]
    qc, qe, qm = q[0], q[1], q[4]
    assert q == [qc, qe, qc, qe, qm, qe, qc, qe, qc] and qe == F(6 * a - 16, a * a - 8) and a * qc + 2 * qe == 4 and a * qm + 4 * qe == 8
    whole = all(x.denominator == 1 for x in q)
    if a == 1: assert qe == F(10, 7)
    if a == 2: assert (qc, qe, qm) == (1, 1, 2)
    if a == 3: assert (qc, qe, qm) == (0, 2, 0)
    if a == 4: assert qe == 1 and qc == F(1, 2)
    assert whole == (a in (2, 3))
print('3-by-3 cross-section, a from 1 to 79: q_e = (6a - 16)/(a^2 - 8); whole-numbered solution only for a = 2 (q_c, q_e, q_m = 1, 1, 2) and a = 3 (0, 2, 0); a = 1: q_e = 10/7; a = 4: q_e = 1, q_c = 1/2')
