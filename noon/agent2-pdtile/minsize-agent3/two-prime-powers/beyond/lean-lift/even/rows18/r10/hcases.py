r"""R10: the finite enumerations that the proofs of Lemma W, Lemma H and Lemma S use (no counting of signings of multisets; all ASSERTED).
 (1) Lemma W (2): the weights for one full group (4,4,2,2,2) and (6,2,2,2,2), by brute force over the signings with five equal sums.
 (2) Lemma H: for each heavy structure s and each vector a = s - k (k the vector of four removed elements) with all entries >= 1:
     all even -> a is (4,4,2,2,2) or (6,2,2,2,2) in some order; some odd -> there is an even and an odd entry with sum <= 5,
     except for the listed vectors.
 (3) Lemma H, level k > i: the partitions of g <= 10 into five positive parts without an even and an odd part of sum <= 5.
 (4) Lemma S: the numbers 82, 122, 140, 130, 140 from the weights over all pairs of vectors (k_Y, k_Z) that Lemma H allows.
 (5) the sums of Theorem R."""
import itertools
from math import comb
W4 = {0: 6, 2: 4, -2: 4, 4: 1, -4: 1}
def fes(sizes):
    """all signings with five equal class sums 2u (u = +-1): list of tuples of sign tuples per class"""
    out = []
    for u in (1, -1):
        per = []
        for r in sizes:
            per.append([sg for sg in itertools.product((1, -1), repeat=r) if sum(sg) == 2 * u])
        out += list(itertools.product(*per))
    return out
def weight(sizes, ypos):
    """sum over the signings eta with five equal sums +-2 of w(tau(eta)), tau = -(sum of eta over Y); ypos: list of (class, index)"""
    tot = 0
    for eta in fes(sizes): tot += W4[-sum(eta[c][j] for c, j in ypos)]
    return tot
# (1)
best = 0
for p in range(5):
    for q in range(5 - p):
        r = 4 - p - q
        for r2 in itertools.product(range(3), repeat=3):
            if sum(r2) != r: continue
            ypos = [(0, j) for j in range(p)] + [(1, j) for j in range(q)] + [(2 + t, j) for t in range(3) for j in range(r2[t])]
            w = weight((4, 4, 2, 2, 2), ypos); assert w == 2 * (16 + 12 * (p + q) - p * q), (p, q, w); best = max(best, w)
assert best == 128
print('(1) one full group (4,4,2,2,2): the weight is 2*(16 + 12(p+q) - pq) for p, q elements of Y in the classes of four; largest', best)
vals = {}
for p in range(5):
    for r2 in itertools.product(range(3), repeat=4):
        if sum(r2) != 4 - p: continue
        ypos = [(0, j) for j in range(p)] + [(1 + t, j) for t in range(4) for j in range(r2[t])]
        w = weight((6, 2, 2, 2, 2), ypos); vals.setdefault(p, set()).add(w)
assert vals == {0: {30}, 1: {60}, 2: {88}, 3: {114}, 4: {138}}, vals
print('    one full group (6,2,2,2,2): the weight by the number p of elements of Y in the class of six:', {p: min(v) for p, v in vals.items()}, ' largest 138')
# (2)
HEAVY = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (8, 4, 2, 2, 2), (6, 6, 2, 2, 2), (10, 2, 2, 2, 2)]
EXC = {(4, 4, 4, 4, 2): set(), (6, 4, 4, 2, 2): {(6, 3, 3, 1, 1)}, (8, 4, 2, 2, 2): {(8, 3, 1, 1, 1)}, (6, 6, 2, 2, 2): {(6, 5, 1, 1, 1), (5, 6, 1, 1, 1)}, (10, 2, 2, 2, 2): {(10, 1, 1, 1, 1)}}
def ks(s):
    for k in itertools.product(range(5), repeat=5):
        if sum(k) == 4 and all(k[t] <= s[t] for t in range(5)): yield k
for s in HEAVY:
    exc = set(); ev = set()
    for k in ks(s):
        a = tuple(s[t] - k[t] for t in range(5))
        if min(a) < 1: continue
        if all(x % 2 == 0 for x in a):
            assert tuple(sorted(a, reverse=True)) in ((4, 4, 2, 2, 2), (6, 2, 2, 2, 2)); ev.add(tuple(sorted(a, reverse=True))); continue
        if not any(x % 2 == 0 and y % 2 == 1 and x + y <= 5 for x in a for y in a): exc.add(a)
        # the pairs used in the exceptions have even sum at most 12 or odd sum 7, 9, 11
    assert exc == EXC[s], (s, exc)
    for a in exc: assert all((x + y) % 2 == 1 or x + y <= 12 for i, x in enumerate(a) for j, y in enumerate(a) if i != j)
    print('(2) s = %s: vectors with all entries even: %s; vectors with an odd entry and no even and odd entries of sum <= 5: %s' % (s, sorted(ev), sorted(exc)))
# (3)
def parts5(g, mx=None, k=5):
    if k == 0:
        if g == 0: yield ()
        return
    for x in range(min(g - (k - 1), mx or g), 0, -1):
        for t in parts5(g - x, x, k - 1): yield (x,) + t
ok = {g: [p for p in parts5(g) if not any(x % 2 == 0 and y % 2 == 1 and x + y <= 5 for x in p for y in p)] for g in range(5, 11)}
assert ok == {5: [(1, 1, 1, 1, 1)], 6: [], 7: [(3, 1, 1, 1, 1)], 8: [], 9: [(5, 1, 1, 1, 1), (3, 3, 1, 1, 1)], 10: [(6, 1, 1, 1, 1), (2, 2, 2, 2, 2)]}, ok
print('(3) full groups of g elements without an even and an odd part of sum <= 5:', ok)
# (4)
SIX = {0: 30, 1: 60, 2: 88, 3: 114, 4: 138}
def wA(s, kz, ky):
    """an upper bound for W°(A), A = B minus Z (vector a = s - kz), by Lemma H and the weights of Lemma W (2); ky the vector of Y"""
    a = tuple(s[t] - kz[t] for t in range(5)); srt = tuple(sorted(a, reverse=True))
    if min(a) >= 1:
        if srt == (4, 4, 2, 2, 2):
            four = [t for t in range(5) if a[t] == 4]; p, q = ky[four[0]], ky[four[1]]; return 2 * (16 + 12 * (p + q) - p * q)
        if srt == (6, 2, 2, 2, 2): return SIX[ky[a.index(6)]]
        if a in EXC[s]: return 6 * {(6, 3, 3, 1, 1): 18, (8, 3, 1, 1, 1): 18, (6, 5, 1, 1, 1): 20, (5, 6, 1, 1, 1): 20, (10, 1, 1, 1, 1): 22}[a]
        return 0
    if s == (6, 6, 2, 2, 2) and a[0] == a[1] == 5 and sorted(a[2:]) == [0, 2, 2]: return 6 * 8
    if s == (10, 2, 2, 2, 2) and a[0] == 10 and sorted(a[1:]) == [0, 0, 2, 2]: return 6 * 8
    return 0
CLAIM = {(4, 4, 4, 4, 2): 82, (6, 4, 4, 2, 2): 122, (8, 4, 2, 2, 2): 130, (6, 6, 2, 2, 2): 140, (10, 2, 2, 2, 2): 140}
for s in HEAVY:
    best = 0; arg = None; one = 0
    for kz in ks(s):
        one = max(one, max(wA(s, kz, ky) for ky in ks(s) if all(kz[t] + ky[t] <= s[t] for t in range(5))))
        for ky in ks(s):
            if any(kz[t] + ky[t] > s[t] for t in range(5)): continue
            w1 = wA(s, kz, ky); w2 = wA(s, ky, kz)
            if w1 == 0 or w2 == 0: continue        # then every signing of S' has fourteen equal signs in eta and eta': at most 2
            b = min(w1, w2)
            if s == (4, 4, 4, 4, 2) and all(kz[t] * ky[t] == 0 for t in range(5)): b = min(b, 32)   # the direct count of the proof
            if b > best: best, arg = b, (kz, ky)
    assert one <= 138 and best + 2 == CLAIM[s], (s, best, one)
    print('(4) s = %s: largest one-sided bound for W°(A): %d; largest two-sided bound min(W°(A), W°(A\')) over the pairs (k_Z, k_Y) allowed by Lemma H: %d (at %s); with the 2 signings of fourteen equal signs: |S\'| <= %d' % (s, one, best, arg, best + 2))
# (5)
sums = {'(4,4,4,4,2)': 544 + 82, '(6,4,4,2,2)': 512 + 122, '(6,6,2,2,2)': 482 + 140, '(8,4,2,2,2)': 480 + 130, '(10,2,2,2,2)': 484 + 140, 'at most 256 at powers of 5': 456 + 170}
assert max(sums.values()) == 634 and 6960 + 1368 + 634 == 8962 and 8962 <= 8984 and 48620 + 8962 == 57582
assert 2 * (comb(10, 6) * comb(4, 3) ** 2 + comb(10, 7)) == 6960 and 36 * 38 == 1368 and 2 + 28 * 6 == 170 and 2 + 138 == 140
print('(5) |S\'| + |N\'(B)| by case:', sums, ' largest 634; the row: 6960 + 1368 + 634 = 8962 <= 8984; with only Lemma W (2) for the last three structures: 484 + 170 = 654, row 8982')
print('all assertions passed')
