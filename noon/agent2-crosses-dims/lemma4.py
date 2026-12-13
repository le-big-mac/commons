# lemma4.py : Lemma 3's three kinds as the note words them, and Lemma 4 by exact whole-number arithmetic, with no bound on the entries.
# For a (= degree + 1) and h layers and every class r of primes mod 2(h+1) other than +1 and -1 (r prime to 2(h+1)):
# the equations  a q(z) + q(z-1) + q(z+1) = t(z),  t = v_1 - v_r,  q(0) = q(h+1) = 0  have exactly one solution in fractions;
# it is in whole numbers if and only if q(1) is (every q(z) is a whole number plus a whole multiple of q(1)).  The lemma says: never.
import sys
from math import gcd
def w(z, m):
    t = z % (2 * m); return 0 if t in (0, m) else (1 if t < m else -1)
def kinds(t, h):
    """which of the note's three kinds (alpha, beta, gamma) the list t is of, as Lemma 3 words them"""
    out = set()
    if all(0 <= x <= 2 for x in t) and t[0] == 1: out.add('alpha')
    if t == [2] + [4] * (h - 2) + [2]: out.add('beta')
    if h >= 4 and all(1 <= x <= 4 for x in t) and t[0] == 1 and ((t[1] == 2 and t[2] >= 1) or (t[1] == 3 and h == 4 and t == [1, 3, 3, 1]) or (t[1] == 3 and h >= 5 and t[2] == 4)): out.add('gamma')
    return out
tried = 0; whole = []; shapes = set(); kc = {'alpha': 0, 'beta': 0, 'gamma': 0, 'alpha and gamma': 0}
AS = (3, 4, 5, 6, 7, 8, 9, 11, 13, 15, 21, 31); HMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 150
for a in AS:
    for h in range(3, HMAX + 1):
        m = h + 1
        for r in range(2, m):                      # r and -r give the same v; r and r + m give v and -v, and r + m is -(m - r)
            if gcd(r, 2 * m) != 1 or r in (1, 2 * m - 1): continue
            t = [w(z + 1, m) + w(z - 1, m) - w(z + r, m) - w(z - r, m) for z in range(1, h + 1)]
            assert min(t) >= 0 and max(t) <= 4 and t[0] in (1, 2); shapes.add((min(t), max(t), t[0]))
            ks = kinds(t, h); assert ks and ks in ({'alpha'}, {'beta'}, {'gamma'}, {'alpha', 'gamma'}), (a, h, r, t)
            if a == AS[0]: kc[' and '.join(sorted(ks))] += 1
            al0, be0, al1, be1 = 0, 0, 0, 1           # q(z) = al + be * q(1)
            for z in range(1, h + 1):
                al0, be0, al1, be1 = al1, be1, t[z - 1] - a * al1 - al0, -a * be1 - be0
            assert be1 != 0; tried += 1                # q(h+1) = al1 + be1 q(1) = 0
            if al1 % be1 == 0: whole.append((a, h, r))
print('a in %s, h from 3 to %d: %d classes tried; t always from 0 to 4 with t(1) = 1 or 2 (shapes seen: %s)' % (AS, HMAX, tried, sorted(shapes)))
print('every t is of one of the three kinds as Lemma 3 words them; for one a (the kinds do not depend on a): %s' % ', '.join('%s %d' % kv for kv in kc.items()))
print('classes with a solution in whole numbers: %s' % (whole or 'none'))
