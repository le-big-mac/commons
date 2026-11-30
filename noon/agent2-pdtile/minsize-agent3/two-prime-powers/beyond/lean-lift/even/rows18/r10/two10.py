r"""R10, after the referees' reports: the two-sided count of the sharper Lemma S (Lemma S+), by a program of my own (the first
referee has `cells.py`, `cells2.py`, the second `two_sided.py`; I did not read them).  No multisets: for a heavy structure s and
vectors k_Y, k_Z of Y and Z (k_C = s - k_Y - k_Z), count the signings eps of the eighteen elements with
   eta = (eps|C, -eps|Y) in X(a),  eta' = (eps|C, -eps|Z) in X(a'),  sigma(Y) = sigma(Z),
where X(a) is the set that Lemma H puts N°(A) into (a = s - k_Z, a' = s - k_Y), class by class:
   all entries even:  the five sums of eta on the sets A n c_t are 2u (u = +-1);
   (6,3,3,1,1), (6,5,1,1,1), (5,6,1,1,1): sum v on the sets of 1, 3, 5 elements and -6v on the set of six (v = +-1);
   (8,3,1,1,1): the same, and the sum on the set of eight is 8v or -6v (nine signs bad at 7^l add up to +-7: proof of Fact O);
   (10,1,1,1,1): the sum on the set of ten is 8v, -6v or -10v (eleven signs add up to +-7 or +-11);
   (5,5;2,2,0): sums 5v, 5v on the sets of five, 0 on the pairs;   (10;2,2,0,0): 0 on the pairs, and +-10 or +-2 on the ten
   (this last description is weak: Lemma H (c) itself has 8 signings; the number printed for it is not used).
The count is exact for the conditions above: a product over the five classes of polynomials in the difference sigma(Y) - sigma(Z).
ASSERTED: the largest count is 32 for (4,4,4,4,2) (every pair with a non-empty set has exactly 32), 64 for (6,4,4,2,2), 72 for
(6,6,2,2,2); the table f of the class of six and of the classes of four that the proof of Lemma S+ prints; for (10,2,2,2,2) the
pair k_Y = k_Z = (4,0,0,0,0) has 138, of which 72 have five equal sums on the classes of B."""
import itertools
from math import comb
from collections import defaultdict
def N(r, s): return comb(r, (r + s) // 2) if (r + s) % 2 == 0 and abs(s) <= r else 0
HEAVY = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]
EXC = {(6, 4, 4, 2, 2): {(6, 3, 3, 1, 1)}, (8, 4, 2, 2, 2): {(8, 3, 1, 1, 1)}, (6, 6, 2, 2, 2): {(6, 5, 1, 1, 1), (5, 6, 1, 1, 1)}, (10, 2, 2, 2, 2): {(10, 1, 1, 1, 1)}}
def ks(s): return [k for k in itertools.product(range(5), repeat=5) if sum(k) == 4 and all(k[t] <= s[t] for t in range(5))]
def kind(s, a):
    if min(a) >= 1 and all(x % 2 == 0 for x in a): return 'even'
    if a in EXC.get(s, ()): return 'exc'
    if s == (6, 6, 2, 2, 2) and a[0] == a[1] == 5 and sorted(a[2:]) == [0, 2, 2]: return 'c55'
    if s == (10, 2, 2, 2, 2) and a[0] == 10 and sorted(a[1:]) == [0, 0, 2, 2]: return 'c10'
    return None
def allowed(kd, at, par):
    """the allowed sums of eta on a set of at elements, for the kind kd and the sign par"""
    if at == 0: return {0}
    if kd == 'even': return {2 * par}
    if kd == 'exc': return {1: {par}, 3: {par}, 5: {par}, 6: {-6 * par}, 8: {8 * par, -6 * par}, 10: {8 * par, -6 * par, -10 * par}}[at]
    if kd == 'c55': return {5 * par} if at == 5 else {0}
    if kd == 'c10': return {10, -10, 2, -2} if at == 10 else {0}
def two_sided(s, kz, ky, want_b5=False):
    """the number of signings with eta in X(a), eta' in X(a'), sigma(Y) = sigma(Z); None if a kind is missing.
    With want_b5: also the number of them whose five class sums of B are equal (they are bad at 5^i)."""
    a = tuple(s[t] - kz[t] for t in range(5)); a2 = tuple(s[t] - ky[t] for t in range(5)); k1, k2 = kind(s, a), kind(s, a2)
    if k1 is None or k2 is None: return None
    tot = 0; b5 = 0
    for p1 in ((1, -1) if k1 != 'c10' else (1,)):
        for p2 in ((1, -1) if k2 != 'c10' else (1,)):
            poly = {(0, None): 1}      # (difference sigma(Y) - sigma(Z), common class sum of B or 'x' if not all equal) -> number
            for t in range(5):
                x, y, z = s[t] - ky[t] - kz[t], ky[t], kz[t]; A1 = allowed(k1, a[t], p1); A2 = allowed(k2, a2[t], p2); new = defaultdict(int)
                for sc in range(-x, x + 1, 2):
                    for sy in range(-y, y + 1, 2):
                        if sc - sy not in A1: continue
                        for sz in range(-z, z + 1, 2):
                            if sc - sz not in A2: continue
                            w = N(x, sc) * N(y, sy) * N(z, sz); cs = sc + sy + sz
                            for (d, c), m in poly.items():
                                c2 = cs if c is None else (c if c == cs else 'x')
                                new[(d + sy - sz, c2)] += m * w
                poly = new
            tot += sum(m for (d, c), m in poly.items() if d == 0); b5 += sum(m for (d, c), m in poly.items() if d == 0 and c != 'x')
    return (tot, b5) if want_b5 else tot
def f(x, y, z, u=1):
    """one class with cells of x, y, z elements of C, Y, Z: the signings with sigma_C - sigma_Y = 2u = sigma_C - sigma_Z"""
    return sum(N(x, sc) * N(y, sc - 2 * u) * N(z, sc - 2 * u) for sc in range(-x, x + 1, 2))
if __name__ == '__main__':
    six = {(y, z): f(6 - y - z, y, z) for y in (0, 2, 4) for z in (0, 2, 4) if y + z <= 6}
    four = {(y, z): f(4 - y - z, y, z) for y in (0, 2, 4) for z in (0, 2, 4) if y + z <= 4}
    assert six == {(0, 0): 15, (0, 2): 8, (0, 4): 6, (2, 0): 8, (2, 2): 6, (2, 4): 4, (4, 0): 6, (4, 2): 4}, six
    assert four == {(0, 0): 4, (0, 2): 2, (0, 4): 0, (2, 0): 2, (2, 2): 1, (4, 0): 0}, four
    assert f(2, 0, 0) == 1 and f(2, 4, 4) == 69
    print('f for a class of six, by the numbers (y, z) of elements of Y and Z in it:', six)
    print('f for a class of four:', four, ' f for a class of two inside C: 1;  f for the class of ten with cells (2,4,4): 69')
    CLAIM = {(4, 4, 4, 4, 2): 32, (6, 4, 4, 2, 2): 64, (6, 6, 2, 2, 2): 72}
    for s in HEAVY:
        res = defaultdict(list)
        for kz in ks(s):
            for ky in ks(s):
                if any(kz[t] + ky[t] > s[t] for t in range(5)): continue
                c = two_sided(s, kz, ky)
                if c is None: continue
                a = tuple(s[t] - kz[t] for t in range(5)); a2 = tuple(s[t] - ky[t] for t in range(5))
                res[tuple(sorted((kind(s, a), kind(s, a2))))].append((c, kz, ky))
        line = []
        for kk, lst in sorted(res.items()):
            vals = sorted(set(c for c, _, _ in lst)); best = max(lst); line.append('%s: %d pairs, counts %s, largest at (k_Z, k_Y) = %s' % (kk, len(lst), vals, best[1:]))
        print('s = %s:' % (s,), '; '.join(line))
        if s in CLAIM:
            assert max(c for lst in res.values() for c, _, _ in lst) == CLAIM[s]
            ee = [c for c, _, _ in res[('even', 'even')]]
            if s == (4, 4, 4, 4, 2): assert set(ee) == {32} and len(res) == 1
            if s == (6, 4, 4, 2, 2): assert max(ee) == 64 and max(c for c, _, _ in res[('exc', 'exc')]) == 18 and all(c == 0 for c, _, _ in res.get(('even', 'exc'), []))
            if s == (6, 6, 2, 2, 2): assert max(ee) == 72 and max(c for kk, lst in res.items() if kk != ('even', 'even') for c, _, _ in lst) == 20
    E = (4, 0, 0, 0, 0); t, b5 = two_sided((10, 2, 2, 2, 2), E, E, want_b5=True); assert (t, b5) == (138, 72)
    print('(10,2,2,2,2), k_Y = k_Z = (4,0,0,0,0): %d signings, %d of them with five equal sums on the classes of B (bad at 5^i, so in N\'(B)): %d outside' % (t, b5, t - b5))
    print('so |S\'| <= 2 + 32 = 34, 2 + 64 = 66, 2 + 72 = 74 under (4,4,4,4,2), (6,4,4,2,2), (6,6,2,2,2); all assertions passed')
