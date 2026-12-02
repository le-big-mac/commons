# Second look.  (1) Lemma W7: W for every laying of Y and Z on the classes of 7, for the seven lists, from the text's formula,
# checked against a direct count over the signs; (2) the table of one level of 7 for twenty-four elements (signings outside
# sum 0 with seven equal sums in every group), every structure; (3) Lemma S+: the placements with y, z even and proper.
from math import comb
from itertools import product, combinations_with_replacement
import rformulas as rf
def Cb(n, k2):
    if k2 % 2: return 0
    k = k2 // 2
    return comb(n, k) if 0 <= k <= n else 0
def Zc(r): return comb(r, r // 2) if r % 2 == 0 else 0
L7 = [(4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2), (8,6,2,2,2,2,2), (10,4,2,2,2,2,2), (12,2,2,2,2,2,2)]
allp = set(tuple(sorted(p, reverse=True)) for p in product(range(2, 13, 2), repeat=7) if sum(p) == 24)
assert allp == set(L7), len(allp)
print('lists of seven even sizes with sum 24:', len(allp))
def vec4(k):
    out = []
    def rec(pre, left, slots):
        if slots == 1: out.append(pre + (left,)); return
        for x in range(left + 1): rec(pre + (x,), left - x, slots - 1)
    rec((), 4, k); return out
V7 = vec4(7)
def Wval(s, y, z):
    tot = 0
    for u in (1, -1):
        p = 1; p0 = 1
        for g in range(7):
            c = s[g] - y[g] - z[g]
            p *= sum(Cb(y[g], y[g] + r) * Cb(c, c + 2 * u + r) * Cb(z[g], z[g] + r) for r in range(-4, 5))
            p0 *= Zc(y[g]) * Cb(c, c + 2 * u) * Zc(z[g])
        tot += p - p0
    return tot
def Wdirect(s, y, z):
    # enumerate the signs of Y and Z (2^8), the signs of C by binomials: for each u, for each class the sum of C is fixed
    import itertools
    ypos = [g for g in range(7) for _ in range(y[g])]; zpos = [g for g in range(7) for _ in range(z[g])]
    tot = 0
    for sy in itertools.product((1, -1), repeat=4):
        ys = [0] * 7
        for g, v in zip(ypos, sy): ys[g] += v
        for sz in itertools.product((1, -1), repeat=4):
            zs = [0] * 7
            for g, v in zip(zpos, sz): zs[g] += v
            if ys != zs or not any(ys): continue
            for u in (1, -1):
                p = 1
                for g in range(7):
                    c = s[g] - y[g] - z[g]
                    p *= Cb(c, c + 2 * u + ys[g])
                tot += p
    return tot
TEXTW = dict(zip(L7, (128, 256, 256, 512, 480, 264, 232)))
nlay = 0; nchk = 0
for s in L7:
    best = -1; where = []; npos = 0
    for y in V7:
        if any(y[g] > s[g] for g in range(7)): continue
        for z in V7:
            if any(y[g] + z[g] > s[g] for g in range(7)): continue
            nlay += 1
            w = Wval(s, y, z)
            if w > 0:
                npos += 1; nchk += 1
                assert w == Wdirect(s, y, z), (s, y, z)
            if w > best: best = w; where = [(y, z)]
            elif w == best: where.append((y, z))
    # the layings with the largest W, up to the order of classes of equal size
    kinds = set()
    for y, z in where:
        kinds.add(tuple(sorted(zip(s, y, z), reverse=True)))
    print(s, ': largest W =', best, '(text %d)' % TEXTW[s], '; layings with it:', len(where), ', up to classes of equal size:', len(kinds), ':', [tuple((a, b, c) for a, b, c in k if b or c) for k in sorted(kinds)], '; layings with W > 0:', npos)
    assert best == TEXTW[s]
    if s == (8,4,4,2,2,2,2):
        assert len(where) == 1 and where[0] == ((4,0,0,0,0,0,0), (4,0,0,0,0,0,0))
print('layings formed:', nlay, '; W checked against a direct count on', nchk, 'layings with W > 0')

# (2) one level of 7: structures = a set of full groups (seven positive sizes of one parity each) and R other elements
def parts7(total, parity):
    # partitions of total into exactly 7 parts, each of the given parity (1 = odd, 0 = even), parts >= 1
    out = []
    def rec(pre, left, slots, mx):
        if slots == 0:
            if left == 0: out.append(tuple(pre))
            return
        lo = 1 if parity else 2
        for x in range(min(mx, left - lo * (slots - 1)), lo - 1, -1):
            if x % 2 != parity: continue
            rec(pre + [x], left - x, slots - 1, x)
    rec([], total, 7, total); return out
groups = []
for tot in range(7, 25):
    for par in (0, 1):
        for p in parts7(tot, par): groups.append(p)
print('full groups of seven sizes of one parity with at most twenty-four elements:', len(groups))
def sums_of(g):
    # dict common sum c -> number of signings of the group with seven equal sums c
    out = {}
    m = min(g)
    for c in range(-m, m + 1):
        v = 1
        for x in g: v *= Cb(x, x + c)
        if v: out[c] = v
    return out
SG = {g: sums_of(g) for g in groups}
best_by = []
for k in (1, 2, 3):
    for combo in combinations_with_replacement(groups, k):
        n = sum(sum(g) for g in combo)
        if n > 24: continue
        R = 24 - n
        tot = 0
        for cs in product(*[list(SG[g].items()) for g in combo]):
            if sum(c for c, v in cs) != 0:
                p = 1
                for c, v in cs: p *= v
                tot += p
        tot *= Zc(R)      # the other elements: subclasses of sum 0, at most Z(R) patterns
        best_by.append((tot, combo, R))
best_by.sort(key=lambda t: -t[0])
print('structures of one level of 7 (one to three full groups):', len(best_by))
print('from the top:')
for tot, combo, R in best_by[:12]: print('   ', combo, '; other elements', R, ':', tot)
top7 = {combo[0]: tot for tot, combo, R in best_by if len(combo) == 1 and R == 0 and combo[0] in set(L7)}
assert [top7[s] for s in L7] == [2048, 1920, 1800, 1792, 1680, 1680, 1584], top7
rest = [t for t in best_by if not (len(t[1]) == 1 and t[2] == 0 and t[1][0] in set(L7))]
assert max(t[0] for t in rest) == 1024, max(t[0] for t in rest)
print('the seven lists (all of B):', [top7[s] for s in L7], '; every other structure at most', max(t[0] for t in rest), ', at', [(t[1], t[2]) for t in rest if t[0] == 1024])
# the case sums of Theorem R1644+
cases = {'kind 11 or 13': 156 + 2056, 'not one of the seven lists': 512 + 1024 + 252 + 76 + 6 + 2, '(8,6,2^5)': 512 + 1688, '(4,4,4,4,4,2,2)': 128 + 2056, '(6,4,4,4,2,2,2)': 256 + 1928, '(6,6,4,2,2,2,2)': 256 + 1808, '(8,4,4,2,2,2,2)': 512 + 1800, '(10,4,2^5)': 264 + 2016, '(12,2^6)': 232 + 2016}
print('case sums:', cases, '; largest', max(cases.values()))
assert max(cases.values()) == 2312 and sorted(cases.values())[-2] == 2280
print('with Remark T7\'s numbers as returned for the four lists:', [256 + 2056, 256 + 1928, 480 + 1808, 512 + 1800])
print('498506 + 2312 =', 498506 + 2312, '; 2704156 + 500818 =', 2704156 + 500818, '; 3206110 - 3204974 =', 3206110 - 3204974, '; 498506 + 648 + 2312 =', 498506 + 648 + 2312, '; 2312 - 480 =', 2312 - 480)
# (3) Lemma S+
V5 = [v for v in product(range(5), repeat=5) if sum(v) == 4]
H20 = {(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2)}
nep = 0; bad = 0; col = []
for s in rf.N24:
    bh = 0
    for y in V5:
        for z in V5:
            if any(y[t] + z[t] > s[t] for t in range(5)): continue
            if not (rf.even_proper(s, y) and rf.even_proper(s, z)): continue
            nep += 1
            a = tuple(sorted((s[t] - z[t] for t in range(5)), reverse=True)); a2 = tuple(sorted((s[t] - y[t] for t in range(5)), reverse=True))
            # the case (iii): one union (4,4,4,4,4), the other (10,4,2,2,2) or (12,2,2,2,2)
            if (a == (4,4,4,4,4) and a2 in ((10,4,2,2,2), (12,2,2,2,2))) or (a2 == (4,4,4,4,4) and a in ((10,4,2,2,2), (12,2,2,2,2))): bad += 1
            e = 512 if (a in H20 or a2 in H20) else 768
            bh = max(bh, rf.F(s, y, z) + e + 6 * rf.t_of(a) + 6 * rf.t_of(a2))
    col.append(bh)
print('placements with y and z even and proper:', nep, '; with one union (4,4,4,4,4) beside (10,4,2,2,2) or (12,2,2,2,2):', bad)
print('the column "both unions heavy" without the term 2:', col)
assert nep == 574 and bad == 0 and col == [4608, 8706, 4736, 4352, 8192, 4496, 5280, 5376, 7712, 7680, 5484, 5592, 8640]
