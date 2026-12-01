"""R886.  The table of Lemma S886 (d): the union A_1 = X u X' (sixteen elements) is one full group at a level of 5 with the sizes
L = (4,4,4,2,2), (6,4,2,2,2) or (8,2,2,2,2); N_5(A_1) is the set of the signings with five equal class sums 2u, u = +-1.
For every vector k_X <= L with eight elements (k_X' = L - k_X):
   a = the largest number of signings of N_5(A_1) with one given part xi on X   (max over xi of sum_u prod_c p(k_X'(c), 2u - sigma_xi(c)))
   b = the same with X and X' exchanged.
Bounds used:  |T_X| <= min(16 * n1, 34 * a + 128),  |T_X'| <= min(16 * n1, 34 * b + 128),  n1 = |N_5| + 8 = 136, 128, 120.
Prints the largest a, the largest value of the sum of the two bounds (K), and the vectors where they occur.
Also brute force: for every k_X the number a is recounted by going through all signings of the sixteen elements (asserted equal)."""
import itertools, math
from collections import Counter
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return math.comb(k, (k + s) // 2)
def best_part(kx, ky):
    """max over the sums (sigma_c) of a part on the class sizes kx of the number of parts on ky with kx-part + ky-part = 2u in every class, summed over u"""
    best = 0
    for sig in itertools.product(*[range(-k, k + 1, 2) for k in kx]):
        tot = 0
        for u in (1, -1):
            pr = 1
            for c in range(5): pr *= p(ky[c], 2 * u - sig[c])
            tot += pr
        best = max(best, tot)
    return best
def brute(kx, ky):
    """the same by all signings: elements listed class by class, X first; counts for each part on X the signings with five equal sums +-2"""
    cnt = Counter()
    sizes = [kx[c] + ky[c] for c in range(5)]
    for bits in itertools.product((1, -1), repeat=16):
        pos = 0; ok = True; s0 = None; part = []
        for c in range(5):
            xs = bits[pos:pos + kx[c]]; ys = bits[pos + kx[c]:pos + sizes[c]]; pos += sizes[c]
            s = sum(xs) + sum(ys)
            if s0 is None: s0 = s
            if s != s0 or s == 0: ok = False; break
            part.append(xs)
        if ok: assert abs(s0) == 2; cnt[tuple(part)] += 1
    return max(cnt.values()) if cnt else 0, sum(cnt.values())
LISTS = {(4, 4, 4, 2, 2): 128, (6, 4, 2, 2, 2): 120, (8, 2, 2, 2, 2): 112}
K = 0; rows = []; nvec = 0; amax = Counter()
import sys
BR = len(sys.argv) > 1 and sys.argv[1] == 'brute'
for L, n5 in LISTS.items():
    n1 = n5 + 8; seen = set()
    for kx in itertools.product(*[range(l + 1) for l in L]):
        if sum(kx) != 8: continue
        ky = tuple(l - k for l, k in zip(L, kx)); nvec += 1
        a = best_part(kx, ky); b = best_part(ky, kx)
        if BR:
            key = (tuple(sorted(zip(L, kx))))
            if key not in seen:
                seen.add(key); a2, tot = brute(kx, ky); assert a2 == a and tot == n5, (L, kx, a, a2, tot)
        tx = min(16 * n1, 34 * a + 128); tx2 = min(16 * n1, 34 * b + 128)
        rows.append((tx + tx2, L, kx, ky, a, b)); amax[(L, a)] += 1
        K = max(K, tx + tx2)
rows.sort(reverse=True)
print('%d vectors k_X in all (ordered classes), three lists' % nvec)
for L in LISTS:
    print('list %s: the values of a that occur: %s' % (L, sorted(set(a for (l, a) in amax if l == L))))
print('K = the largest value of min(16 n1, 34 a + 128) + min(16 n1, 34 b + 128): %d' % K)
print('the ten largest, as (sum, list, k_X, k_X\', a, b):')
shown = set()
for r in rows:
    key = (r[0], r[1], tuple(sorted(zip(r[1], r[2]))))
    if key in shown: continue
    shown.add(key); print('   ', r)
    if len(shown) == 10: break
big = sorted(set((L, tuple(sorted(zip(L, kx), reverse=True)), a) for (s, L, kx, ky, a, b) in rows if a > 30), key=lambda t: -t[2])
print('vectors with a > 30, as (list, (size, k_X(c)) by class, a): %s' % big)
assert K == 2082, K
assert all(a <= 30 or (L == (8, 2, 2, 2, 2) and sorted(kx) in ([0, 2, 2, 2, 2], [1, 1, 2, 2, 2])) for (s, L, kx, ky, a, b) in rows)
print('asserted: K = 2082; a > 30 only for the list (8,2,2,2,2) with k_X\' = (8,0,0,0,0) (a = 56) or (7,1,0,0,0) (a = 35)' + ('; every a recounted by all signings of sixteen elements, and |N_5| = 128, 120, 112 (asserted)' if BR else ''))
# added after reading R884's Lemma G884 (iii): its F_X, F_Y are the numbers a, b; its table (tables884.out) has the largest F_X + F_Y = 20, 32, 57
ab = {L: max(a + b for (s, l, kx, ky, a, b) in rows if l == L) for L in LISTS}
print('the largest a + b by list: %s' % ab)
assert ab == {(4, 4, 4, 2, 2): 20, (6, 4, 2, 2, 2): 32, (8, 2, 2, 2, 2): 57}
print('asserted: the largest a + b is 20, 32, 57 for the three lists, as in R884\'s tables884.out for its F_X + F_Y')
# added after the reports (the second referee's change 4 (c) and its E2): 2082 occurs exactly for the list (8,2,2,2,2) with X or X' the class
# of eight; for every other vector the sum of the two bounds is at most 1480
top = [(s, L, kx, ky, a, b) for (s, L, kx, ky, a, b) in rows if s == 2082]
assert all(L == (8, 2, 2, 2, 2) and (max(kx) == 8 or max(ky) == 8) and sorted((a, b)) == [1, 56] for (s, L, kx, ky, a, b) in top) and len(top) == 2
rest = max(s for (s, L, kx, ky, a, b) in rows if not (L == (8, 2, 2, 2, 2) and (max(kx) == 8 or max(ky) == 8))); assert rest == 1480
print('asserted: the sum 2082 occurs at exactly 2 vectors, the list (8,2,2,2,2) with X or X\' the class of eight ((a, b) = (1, 56) or (56, 1)); at every other vector the sum is at most %d' % rest)
