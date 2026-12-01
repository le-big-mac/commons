# Referee's tables, written from the text's definitions (Statements 6, 7, 8, 10), not from the author's code.
from math import comb
from itertools import combinations_with_replacement
from functools import lru_cache

def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0

def parts(total, k, maxpart=None, minpart=1):
    """partitions of total into exactly k parts >= minpart, non-increasing"""
    if maxpart is None:
        maxpart = total
    if k == 0:
        if total == 0:
            yield ()
        return
    for first in range(min(maxpart, total - minpart * (k - 1)), minpart - 1, -1):
        if first * k < total:
            break
        for rest in parts(total - first, k - 1, first, minpart):
            yield (first,) + rest

# ---------- (1) level of 7, Tool B with the numbers for the powers of 5 (1 included) ----------
nlist = [0, 3, 1, 10, 3, 35, 10, 127, 35, 466, 126, 1733, 462, 6503, 1716]      # n(2..16)
n = {r: nlist[r - 2] for r in range(2, 17)}
wlist = [0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 252, 3466, 924]            # omega(1..15)
om = {u: wlist[u - 1] for u in range(1, 16)}
# the numbers against their quoted sources: all signings (2 n(r)) of r + 1 elements bad at a power of 5 (1 included)
src = {3: 0, 4: Z(4), 5: 2, 6: Z(6), 7: 6, 8: Z(8), 9: 20, 10: Z(10) + 2, 11: 70, 12: Z(12) + 8, 13: 252,
       14: Z(14) + 34, 15: 924, 16: Z(16) + 136, 17: 3432}
for r in range(2, 17):
    assert 2 * n[r] == src[r + 1], r
for u in range(3, 16):
    assert om[u] == src[u], u
assert om[1] == 0 and om[2] == 2

def prodn(sizes):
    p = 1
    for r in sizes:
        if r >= 2:
            p *= n[r]
    return p

@lru_cache(maxsize=None)
def W(R):
    if R == 0:
        return 1
    best = 0
    # first piece: a subclass of a group that is not full
    for u in range(1, R + 1):
        best = max(best, om[u] * W(R - u))
    # first piece: a further full group with a single element
    for g in range(7, R + 1):
        for s in parts(g, 7):
            if s[-1] == 1:
                best = max(best, 2 * prodn(s) * W(R - g))
    return best

tab7 = {}
for g in range(7, 23):
    for s in parts(g, 7):
        if s[-1] == 1:
            tab7[(s, 22 - g)] = 2 * prodn(s) * W(22 - g)
print('(1) level of 7, a full group with a single element:', len(tab7), 'structures')
top = sorted(tab7.items(), key=lambda kv: -kv[1])
for k, v in top[:14]:
    print('   ', k, v)
print('    W(0..15) =', [W(R) for R in range(16)])
print('    with R > 0, from the top:', sorted([(v, k) for k, v in tab7.items() if k[1] > 0], reverse=True)[:6])
assert tab7[((13, 4, 1, 1, 1, 1, 1), 0)] == 3466 and tab7[((16, 1, 1, 1, 1, 1, 1), 0)] == 3432
assert all(v <= 2796 for k, v in tab7.items() if k not in (((13, 4, 1, 1, 1, 1, 1), 0), ((16, 1, 1, 1, 1, 1, 1), 0)))
assert max(v for k, v in tab7.items() if k[1] > 0) == 1864
print('    structures with exactly 2796:', [k for k, v in tab7.items() if v == 2796])
print('    structures with more than 2540:', [(k, v) for k, v in tab7.items() if v > 2540])
print('    structures with more than 1864:', len([1 for v in tab7.values() if v > 1864]))
# G' without a single element: needs 14 elements; G then has 7 or 8: its table numbers
print('    ((1^7);15):', tab7[((1,) * 7, 15)], ' ((2,1^6);14):', tab7[((2,) + (1,) * 6, 14)])

# ---------- (2) one level of 5, Tool 1, signings outside sum 0 ----------
def groups5(m):
    """all lists of five positive sizes of one parity with sum m"""
    return [s for s in parts(m, 5) if len(set(x % 2 for x in s)) == 1]

def tool1(groups, R, nonzero=True):
    """sum over (s_1..s_k) [with sum s_j != 0] of prod C(r, (r+s)/2), times Z(R)"""
    def rec(j, tot):
        if j == len(groups):
            return 1 if (tot != 0 or not nonzero) else 0
        g = groups[j]; mn = min(g); acc = 0
        for s in range(-mn, mn + 1):
            if (s - mn) % 2:
                continue
            p = 1
            for r in g:
                p *= comb(r, (r + s) // 2)
            acc += p * rec(j + 1, tot + s)
        return acc
    return rec(0, 0) * Z(R)

def structures5(m):
    """multisets of full groups (each five sizes of one parity) and R >= 0 other elements, total m, at least one full group"""
    out = set()
    allg = []
    for g in range(5, m + 1):
        allg += groups5(g)
    def rec(start, chosen, used):
        if chosen:
            out.add((tuple(chosen), m - used))
        for idx in range(start, len(allg)):
            s = allg[idx]
            if used + sum(s) <= m:
                rec(idx, chosen + [s], used + sum(s))
    rec(0, [], 0)
    return out

S5 = structures5(22)
t5 = {k: tool1(list(k[0]), k[1]) for k in S5}
print('(2) one level of 5, structures with at least one full group, sizes of one parity in each:', len(S5),
      '; with R even:', len([k for k in S5 if k[1] % 2 == 0]), '; with a number > 0:', len([k for k, v in t5.items() if v > 0]))
top5 = sorted(t5.items(), key=lambda kv: -kv[1])
for k, v in top5[:22]:
    print('   ', k, v)
above = [k for k, v in t5.items() if v > 3552]
heavy = [k for k in S5 if len(k[0]) == 1 and k[1] == 0 and all(x % 2 == 0 for x in k[0][0])]
assert len(heavy) == 10
four = [(((4, 4, 4, 4, 4),), 2), (((6, 4, 4, 4, 2),), 2), (((6, 6, 4, 2, 2),), 2), (((8, 4, 4, 2, 2),), 2)]
assert sorted(above) == sorted(heavy + four), above
assert [t5[k] for k in four] == [4100, 3840, 3600, 3584]
print('    above 3552: exactly the ten heavy lists and', four)
rest = sorted([v for k, v in t5.items() if v <= 3552], reverse=True)[:6]
print('    the next numbers:', rest)

# ---------- (3) fourteen elements ----------
S14 = structures5(14)
t14 = {k: tool1(list(k[0]), k[1], nonzero=False) for k in S14}
print('(3) fourteen, one level of 5 with a full group, sum 0 included, from the top:',
      sorted([(v, k) for k, v in t14.items()], reverse=True)[:4])
assert max(t14.values()) == 350
# no full group, at least two classes: classes of even sizes with sum 0 each
best = 0
for k in range(2, 8):
    for s in parts(14, k):
        if all(x % 2 == 0 for x in s):
            p = 1
            for x in s:
                p *= Z(x)
            best = max(best, p)
print('    no full group, at least two classes:', best)
assert best == 1848

# ---------- (5) Statement 10 ----------
def kind(k):
    gs, R = k
    if len(gs) == 1 and R == 0 and all(x % 2 == 0 for x in gs[0]):
        return 'heavy'
    if len(gs) == 1 and all(x % 2 == 0 and x <= 8 for x in gs[0]) and R <= 8:
        return 'iv'
    if k in ((((10, 4, 2, 2, 2),), 2), (((12, 2, 2, 2, 2),), 2)):
        return 'v'
    if sorted(gs) == sorted([(13, 1, 1, 1, 1), (1, 1, 1, 1, 1)]) and R == 0:
        return 'vi'
    return 'other'

kinds = {}
for k, v in t5.items():
    kinds.setdefault(kind(k), []).append((v, k))
for kk in kinds:
    kinds[kk].sort(reverse=True)
    print('(5) kind', kk, len(kinds[kk]), 'structures; from the top:', kinds[kk][:5])
assert kinds['other'][0][0] == 2772
assert kinds['iv'][0][0] == 4100
# the structures with more than 2772 that are 'other': none
assert not [1 for v, k in kinds['other'] if v > 2772]
# is the kind 'iv' always with a full group of five even sizes <= 8 and R <= 8 AND number > 0 -> R even
print('    kind iv with number 0:', len([1 for v, k in kinds['iv'] if v == 0]))
# the two-level sums of N22's Lemma C22 (5): Tool 1 for the lower level + bound for the signings at higher levels
two = {
 '(12,2,2,2,2) and a class of two': (tool1([(12, 2, 2, 2, 2)], 2), 8 * 2 ** 4 * 2),
 '(10,4,2,2,2) and a class of two': (tool1([(10, 4, 2, 2, 2)], 2), 2 * 6 * 2 ** 3 * 2),
 '(10,2,2,2,2) and a class of four': (tool1([(10, 2, 2, 2, 2)], 4), 2 * 2 ** 4 * 6),
 '(10,2,2,2,2) and two classes of two': (tool1([(10, 2, 2, 2, 2)], 4), 2 * 2 ** 4 * 4),
 '(2,2,2,2,2), a class of ten and a class of two': (tool1([(2, 2, 2, 2, 2)], 12), 2 * 2 ** 5 * 2),
 '(2,2,2,2,2) and a class of twelve': (tool1([(2, 2, 2, 2, 2)], 12), 8 * 2 ** 5),
 '(4,2,2,2,2) and a class of ten': (tool1([(4, 2, 2, 2, 2)], 10), 2 * 6 * 2 ** 4),
}
for name, (a, b) in two.items():
    print('    two levels:', name, a, '+', b, '=', a + b)
print('    3360 + 192 + 514 =', 3360 + 192 + 514, '; 3168 + 256 + 4 + 514 =', 3168 + 256 + 4 + 514,
      '; 3432 + 4 + 514 =', 3432 + 4 + 514, '; 2772 + 2796 + 330 + 92 + 8 + 2 =', 2772 + 2796 + 330 + 92 + 8 + 2,
      '; 3552 + 2796 + 330 + 92 + 8 + 2 =', 3552 + 2796 + 330 + 92 + 8 + 2, '; 3466 + 330 + 92 + 8 + 2 =', 3466 + 330 + 92 + 8 + 2)
# (i'): the five lists of H20 with two other elements
for s in [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2)]:
    print('    H20', s, tool1([s], 0), '* Z(2) =', tool1([s], 2))
# heavy numbers
print('    heavy:', sorted([(t5[k], k[0][0]) for k in heavy], reverse=True))
print('all assertions hold')
