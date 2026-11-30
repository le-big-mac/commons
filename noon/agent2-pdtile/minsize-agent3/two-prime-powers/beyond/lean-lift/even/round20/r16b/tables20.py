"""R16b: the tables of Lemma E20 (twenty elements at divisors prime to 15), by structure; arithmetic only, no counting of signings.
(1) Pure powers of 7 at one level: full groups G_1..G_k (seven sizes each, of one parity inside a group, common sum s_j of
    that parity, |s_j| <= least size) and R other elements (even subclasses of sum 0: at most Z(R) patterns); the number of
    signings outside F0 is at most  sum over (s_j) with sum s_j != 0 of prod_j prod_t C(r_jt, (r_jt + s_j)/2), times Z(R).
(2) A level of q in {11, 13, 17, 19} (Tool 2 for twenty elements): one full group G with a single element, sizes r_t,
    R = 20 - |G| other elements in subclasses U of groups that are not full:  2 * prod_{r_t >= 2} n(r_t) * W(R),
    W(R) = the largest product of omega(|U|) over the partitions of R (W(0) = 1).
    n(2) = 0, n(3) = 3, n(4) = 0, n(5) = 10, n(6) = 1, n(7) = 35, n(8) = 3, n(9) = 126, n(10) = 10;
    omega(1) = omega(3) = omega(5) = 0, omega(2) = 2, omega(4) = 6, omega(6) = 20, omega(7) = 2, omega(8) = 70, omega(9) = 6."""
from math import comb
from itertools import product
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def parts(total, k, lo=1, hi=None):
    """non-increasing k-tuples of integers >= lo with the given total"""
    hi = total if hi is None else hi
    if k == 0:
        if total == 0: yield ()
        return
    for a in range(min(hi, total - lo * (k - 1)), lo - 1, -1):
        if a * k < total: break
        for rest in parts(total - a, k - 1, lo, a): yield (a,) + rest
def partitions(total, lo=1, hi=None):
    hi = total if hi is None else hi
    if total == 0: yield (); return
    for a in range(min(hi, total), lo - 1, -1):
        for rest in partitions(total - a, lo, a): yield (a,) + rest
# (1) pure powers of 7
def sums_allowed(g):
    par = g[0] % 2
    if any(r % 2 != par for r in g): return []
    m = min(g); return [s for s in range(-m, m + 1) if (s - par) % 2 == 0]
def ways(g, s):
    w = 1
    for r in g: w *= comb(r, (r + s) // 2)
    return w
groups = {}
for size in range(7, 21):
    groups[size] = [g for g in parts(size, 7) if sums_allowed(g)]
best7 = []; 
for k in (1, 2):
    for sizes in product(range(7, 21), repeat=k):
        if sum(sizes) > 20 or list(sizes) != sorted(sizes, reverse=True): continue
        R = 20 - sum(sizes)
        for gs in product(*[groups[s] for s in sizes]):
            if k == 2 and sizes[0] == sizes[1] and gs[0] < gs[1]: continue
            tot = 0
            for ss in product(*[sums_allowed(g) for g in gs]):
                if sum(ss) == 0: continue
                w = 1
                for g, s in zip(gs, ss): w *= ways(g, s)
                tot += w
            tot *= Z(R) if R else 1
            if tot: best7.append((tot, gs, R))
assert 3 * 7 > 20       # three full groups need 21 elements
best7.sort(reverse=True)
print('pure powers of 7, twenty elements, one level: structures (full groups; R) with a signing outside F0, the ten largest numbers:')
for t in best7[:10]: print('   ', t[0], t[1], 'R =', t[2])
assert best7[0][0] == 128 and best7[0][1] == ((4, 4, 4, 2, 2, 2, 2),) and best7[1][0] < 128
big = [t for t in best7 if max(max(g) for g in t[1]) >= 8 or t[2] >= 8]
print('   those with a class of at least eight elements (in a full group, or R >= 8):', big)
assert big == [(112, ((8, 2, 2, 2, 2, 2, 2),), 0)]
assert all(max(max(g) for g in t[1]) <= 8 and t[2] <= 6 for t in best7)
print('   the largest is 128, for one full group (4,4,4,2,2,2,2) alone; in every structure with a signing every class has at most eight elements (asserted)')
# (2) a level of q >= 11
n = {2: 0, 3: 3, 4: 0, 5: 10, 6: 1, 7: 35, 8: 3, 9: 126, 10: 10}
om = {1: 0, 2: 2, 3: 0, 4: 6, 5: 0, 6: 20, 7: 2, 8: 70, 9: 6}
for r in (3, 5, 7, 9): assert 2 * n[r] == Z(r + 1)
for u in (2, 4, 6, 8): assert om[u] == Z(u)
def W(R):
    if R == 0: return 1
    best = 0
    for p in partitions(R):
        w = 1
        for u in p: w *= om[u]
        best = max(best, w)
    return best
tot_q = {}
for q in (11, 13, 17, 19):
    rows = []
    for size in range(q, 21):
        R = 20 - size
        for g in parts(size, q):
            k = sum(1 for r in g if r == 1)
            if k == 0: continue
            assert max(g) <= 10 and R <= 9
            v = 2 * W(R)
            for r in g:
                if r >= 2: v *= n[r]
            if v: rows.append((v, g, R, k))
    assert 2 * q > 20      # one full group at the level of q; and eleven subclasses of two need 22: it has a single element
    rows.sort(reverse=True); tot_q[q] = rows[0][0] if rows else 0
    print('level of %d: structures (sizes; R) with a positive number:' % q, [(v, tuple(r for r in g if r > 1) + ('1^%d' % k,), R) for v, g, R, k in rows] if rows else 'none')
    if rows: print('   the largest: %d; the least number of single elements among them: %d' % (rows[0][0], min(k for v, g, R, k in rows)))
assert tot_q == {11: 20, 13: 6, 17: 0, 19: 0}, tot_q
import math
pos = {q: [(g, 20 - size) for size in range(q, 21) for g in parts(size, q) if 1 in g and 2 * W(20 - size) * math.prod(n[r] for r in g if r >= 2)] for q in (11, 13)}
few = [(g, R) for g, R in pos[11] if g.count(1) < 9]
assert few == [((6, 3, 3) + (1,) * 8, 0)], few
assert all(g.count(1) >= 11 for g, R in pos[13])
print('level of 11: the structures with a positive number have at least nine single elements, except ((6,3,3,1^8); 0), which has eight and a subclass of three; level of 13: at least eleven single elements (asserted)')
print('so: at most 20 of kind 11, 6 of kind 13, none of kinds 17 and 19; 20 + 6 =', 20 + 6, '<= 128')
