# Referee's tables, written from the text's definitions (Tool 1, Tool B, the "normal and more" count), not from tab22.py.
from math import comb
from functools import lru_cache

def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0

def parts(n, k, lo, hi=None):
    """partitions of n into exactly k parts, each >= lo (and <= hi), descending tuples"""
    if hi is None:
        hi = n
    if k == 0:
        if n == 0:
            yield ()
        return
    for a in range(min(hi, n - lo * (k - 1)), lo - 1, -1):
        if a * k < n:
            break
        for rest in parts(n - a, k - 1, lo, a):
            yield (a,) + rest

def allparts(n, hi=None):
    if hi is None:
        hi = n
    if n == 0:
        yield ()
        return
    for a in range(min(hi, n), 0, -1):
        for rest in allparts(n - a, a):
            yield (a,) + rest

def fmt(s):
    out = []; i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out.append('%d^%d' % (s[i], j - i) if j - i > 2 else ','.join([str(s[i])] * (j - i)))
        i = j
    return '(' + ','.join(out) + ')'

# ---------------- Tool 1 (pure powers of p), signings outside sum 0 ----------------
def full_lists(p, total_max):
    """all size lists of a full group at a level of p (p sizes of one parity) with at most total_max elements"""
    out = []
    for tot in range(p, total_max + 1):
        for s in parts(tot, p, 1):
            if len(set(x % 2 for x in s)) == 1:
                out.append(s)
    return out

def tool1(groups_, R, outside=True):
    """sum over common sums (s_G), with sum != 0 if outside, of the products of binomials, times Z(R)"""
    def rec(j, ssum):
        if j == len(groups_):
            return 1 if (ssum != 0 or not outside) else 0
        g = groups_[j]; tot = 0
        par = g[0] % 2
        for s in range(-min(g), min(g) + 1):
            if (s - par) % 2:
                continue
            pr = 1
            for r in g:
                pr *= comb(r, (r + s) // 2)
            tot += pr * rec(j + 1, ssum + s)
        return tot
    return rec(0, 0) * Z(R)

def pure_table(p, m, outside=True):
    fl = full_lists(p, m)
    res = []
    def rec(start, chosen, left):
        if chosen:
            res.append((tool1(chosen, left, outside), tuple(chosen), left))
        for j in range(start, len(fl)):
            if sum(fl[j]) <= left:
                rec(j, chosen + [fl[j]], left - sum(fl[j]))
    rec(0, [], m)
    res.sort(key=lambda t: (-t[0], t[1]))
    return res

def show(res, k):
    return '; '.join('(%s; %d): %d' % (' and '.join(fmt(g) for g in gs), R, v) for v, gs, R in res[:k])

print('TOOL 1, p = 5, twenty-two, outside sum 0')
t5 = pure_table(5, 22)
heavy = [(v, gs, R) for v, gs, R in t5 if len(gs) == 1 and R == 0]
other = [(v, gs, R) for v, gs, R in t5 if not (len(gs) == 1 and R == 0)]
print('  one full group that is all of B:', show(heavy, 12), ' number of such lists with a number:', sum(1 for h in heavy if h[0]), 'lists in all:', len(heavy))
print('  every other structure, from the top:', show(other, 10))
TEXT_HEAVY = {(6,4,4,4,4): 7692, (6,6,4,4,2): 7200, (8,4,4,4,2): 7168, (6,6,6,2,2): 6750, (8,6,4,2,2): 6720,
              (10,4,4,2,2): 6720, (12,4,2,2,2): 6336, (10,6,2,2,2): 6300, (8,8,2,2,2): 6272, (14,2,2,2,2): 6006}
mine = {gs[0]: v for v, gs, R in heavy if v}
assert mine == TEXT_HEAVY, mine
assert other[0][0] == 4100 and other[0][1] == ((4,4,4,4,4),) and other[0][2] == 2
print('  ASSERTED: the ten heavy numbers; the largest other number is 4100 at ((4^5); 2)')

print('TWO LEVELS OF 5 (Tool 1 for the lower level + the bound for T)')
NP = {10: 2, 12: 8, 14: 34}
def tb(classes):
    pr = 1
    for c in classes:
        pr *= NP[c] if c >= 10 else Z(c)
    return pr
two = [(((14,2,2,2,2),), [], 'heavy'), (((12,4,2,2,2),), [], 'heavy'), (((10,6,2,2,2),), [], 'heavy'), (((10,4,4,2,2),), [], 'heavy'),
       (((12,2,2,2,2),), [2], ''), (((10,4,2,2,2),), [2], ''), (((10,2,2,2,2),), [4], ''), (((10,2,2,2,2),), [2, 2], ''),
       (((2,2,2,2,2),), [10, 2], ''), (((2,2,2,2,2),), [12], ''), (((4,2,2,2,2),), [10], '')]
mx = 0
for gs, outc, tag in two:
    a = tool1(list(gs), sum(outc)); b = tb(list(gs[0]) + outc)
    print('   ', fmt(gs[0]), 'and classes', outc, ':', a, '+', b, '=', a + b, tag)
    if not tag:
        mx = max(mx, a + b)
print('  largest sum outside the heavy lists:', mx); assert mx == 3552

# ---------------- the numbers n(r), omega(u) ----------------
P5 = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 252 + 2, 11: 70, 12: 924 + 8, 13: 252, 14: 3432 + 34, 15: 924, 16: 12870 + 136, 17: 3432}
ALL = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 252 + 2, 11: 92, 12: 924 + 8, 13: 330}
# powers of 7 (1 included): even k <= 12: sum 0; 3, 5: none; 7, 9, 11, 13: Tool 1 for 7, the largest structure number (first live level only)
P7 = {1: 0, 2: 2, 3: 0, 4: 6, 5: 0, 6: 20, 8: 70, 10: 252, 12: 924}
for k in (7, 9, 11, 13):
    t = pure_table(7, k, outside=False)
    P7[k] = t[0][0]
    print('  powers of 7,', k, 'elements:', show(t, 3))
assert [P7[k] for k in (7, 9, 11, 13)] == [2, 6, 20, 70]
P711 = dict(P7); P711[11] = 22
P11 = {k: Z(k) for k in range(1, 11)}; P11[11] = 2
def nw(P):
    return (lambda r: P[r + 1] // 2), (lambda u: P[u])
print('  n for the powers of 5:', [P5[r + 1] // 2 for r in range(2, 17)], ' omega:', [P5[u] for u in range(1, 16)])
assert [P5[r + 1] // 2 for r in range(2, 17)] == [0, 3, 1, 10, 3, 35, 10, 127, 35, 466, 126, 1733, 462, 6503, 1716]
assert [P5[u] for u in range(1, 16)] == [0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 252, 3466, 924]
assert [ALL[r + 1] // 2 for r in range(2, 13)] == [0, 3, 1, 10, 4, 35, 13, 127, 46, 466, 165]
assert [ALL[u] for u in range(1, 12)] == [0, 2, 0, 6, 2, 20, 8, 70, 26, 254, 92]
assert [P7[r + 1] // 2 for r in range(2, 13)] == [0, 3, 0, 10, 1, 35, 3, 126, 10, 462, 35]
assert [P7[u] for u in range(1, 12)] == [0, 2, 0, 6, 0, 20, 2, 70, 6, 252, 20]
print('  ASSERTED: the three lists of n and omega of the text')

# ---------------- Tool B ----------------
def toolB(q, m, P, second_full=True):
    n, w = nw(P)
    def nn(r):
        return n(r) if (r + 1) in P else None
    @lru_cache(None)
    def W(R):
        best = 1 if R == 0 else 0
        for pt in allparts(R):
            if all(u in P for u in pt):
                pr = 1
                for u in pt:
                    pr *= w(u)
                best = max(best, pr)
        if second_full:
            for g in range(q, R + 1):
                for s in parts(g, q, 1):
                    if s[-1] != 1:
                        continue
                    pr = 2
                    for r in s:
                        if r >= 2:
                            pr *= n(r)
                    best = max(best, pr * W(R - g))
        return best
    res = []
    for g in range(q, m + 1):
        for s in parts(g, q, 1):
            if s[-1] != 1:
                continue
            pr = 2
            for r in s:
                if r >= 2:
                    pr *= n(r)
            res.append((pr * W(m - g), (s,), m - g))
    res.sort(key=lambda t: (-t[0], t[1]))
    return res

def singles(s):
    return sum(1 for x in s if x == 1)

print('TOOL B')
t = toolB(7, 22, P5); print('  7, cofactor a power of 5:', show(t, 12))
assert (t[0][0], t[0][1][0]) == (3466, (13, 4, 1, 1, 1, 1, 1)) and (t[1][0], t[1][1][0]) == (3432, (16,) + (1,) * 6)
t = toolB(11, 22, ALL); print('  11, all divisors prime to 3:', show(t, 10), ' structures with a number:', sum(1 for x in t if x[0]))
assert t[0][0] == 330 and t[0][1][0] == (12,) + (1,) * 10
t = toolB(13, 22, ALL); print('  13:', show(t, 8)); assert t[0][0] == 92
t = toolB(17, 22, ALL); print('  17:', show(t, 4)); assert t[0][0] == 8
t = toolB(19, 22, ALL); print('  19:', show(t, 2)); assert t[0][0] == 2 and t[1][0] == 0
t = toolB(11, 22, P7, second_full=False); nz = [x for x in t if x[0]]
print('  11, cofactor a power of 7:', show(t, 18))
print('     least number of single elements among the structures with a number:', min(singles(x[1][0]) for x in nz),
      '; largest number with at most eight single elements:', max(x[0] for x in nz if singles(x[1][0]) <= 8),
      '; largest with at most nine:', max(x[0] for x in nz if singles(x[1][0]) <= 9), '; number of structures with a number:', len(nz))
assert t[0][0] == 70 and min(singles(x[1][0]) for x in nz) == 7 and max(x[0] for x in nz if singles(x[1][0]) <= 8) == 60
t = toolB(13, 22, P711); nz = [x for x in t if x[0]]
print('  13, cofactor 7^b 11^a:', show(t, 9), ' least number of single elements:', min(singles(x[1][0]) for x in nz))
assert t[0][0] == 22 and min(singles(x[1][0]) for x in nz) == 10
t = toolB(13, 22, P11); nz = [x for x in t if x[0]]
print('  13, cofactor a power of 11:', show(nz, 5)); assert len(nz) == 1 and nz[0][0] == 2 and nz[0][1][0] == (10,) + (1,) * 12
t = toolB(17, 22, P7); nz = [x for x in t if x[0]]
print('  17, at divisors prime to 15:', show(nz, 5)); assert len(nz) == 1 and nz[0][0] == 2 and nz[0][1][0] == (6,) + (1,) * 16
t = toolB(19, 22, P7); nz = [x for x in t if x[0]]; print('  19, at divisors prime to 15:', show(nz, 5) or 'none'); assert not nz

print('PURE POWERS OF 7, twenty-two, outside sum 0')
t7 = pure_table(7, 22); print('  ', show(t7, 12))
assert [x[0] for x in t7[:6]] == [512, 480, 450, 448, 420, 256]
assert [x[1] for x in t7[:5]] == [((4,4,4,4,2,2,2),), ((6,4,4,2,2,2,2),), ((6,6,2,2,2,2,2),), ((8,4,2,2,2,2,2),), ((10,2,2,2,2,2,2),)]
print('SIXTEEN at divisors prime to 15')
t = pure_table(7, 16); print('  pure powers of 7:', show(t, 4))
a = toolB(11, 16, P7); b = toolB(13, 16, P711)
print('  level of 11:', show([x for x in a if x[0]], 3), '; level of 13:', show([x for x in b if x[0]], 3) or 'none', '; sum of the largest:', t[0][0] + a[0][0] + b[0][0])
assert t[0][0] + a[0][0] + b[0][0] == 10

# ---------------- the level of 7 without a single element ("normal" and "more") ----------------
print('LEVEL OF 7, THE FULL GROUP WITHOUT A SINGLE ELEMENT')
wR = {0: 1, 1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70}
# check wR from P5
for R in range(9):
    best = 1 if R == 0 else 0
    for pt in allparts(R):
        pr = 1
        for u in pt:
            pr *= P5[u]
        best = max(best, pr)
    assert best == wR[R], (R, best)
normal2 = {2: 1, 4: 4, 6: 15, 8: 56, 10: 210}
normal0 = {2: 2, 4: 6, 6: 20, 8: 70, 10: 252}
more2 = {8: 1, 10: 4, 3: 1, 5: 3, 7: 10, 9: 35}
more0 = {8: 1, 10: 4, 3: 0, 5: 3, 7: 10, 9: 35}
res = []
for g in range(14, 23):
    R = 22 - g
    for s in parts(g, 7, 2):
        if s[-1] >= 3:
            if s == (4, 3, 3, 3, 3, 3, 3):
                res.append((6 * 3 ** 5, (s,), R))
            else:
                res.append((0, (s,), R))
            continue
        T = s[:-1]
        if any(r > 10 for r in T):
            res.append((None, (s,), R)); continue
        pa = 1; pn = 1; pb = 1
        for r in T:
            pa *= normal2.get(r, 0) + more2.get(r, 0)
            pb *= normal0.get(r, 0) + more0.get(r, 0)
            pn *= normal0.get(r, 0)
        alleven = all(r % 2 == 0 for r in T)
        v = 2 * pa * wR[R]
        if alleven and R not in (5, 7):
            v += 2 * (pb - pn) * wR[R]
        else:
            v += 2 * pb * wR[R]
        res.append((v, (s,), R))
assert all(x[0] is not None for x in res)
res.sort(key=lambda t: (-t[0], t[1]))
print('  ', show(res, 14), ' number of structures:', len(res), 'with a number:', sum(1 for x in res if x[0]))
assert [x[0] for x in res[:5]] == [1458, 1020, 936, 684, 648]
print('SUMS:', 7692 + 3466 + 330 + 92 + 8 + 2, 4100 + 3466 + 330 + 92 + 8 + 2, 3466 + 330 + 92 + 8 + 2, 3432 + 330 + 92 + 8 + 2, 4100 + 330 + 92 + 8 + 2)
for hv, v in TEXT_HEAVY.items():
    tbv = {(10,4,4,2,2): 288, (12,4,2,2,2): 384, (10,6,2,2,2): 320, (14,2,2,2,2): 544}.get(hv, 0)
    t2 = {(12,4,2,2,2): 8, (14,2,2,2,2): 80}.get(hv, 0)
    print('  ', hv, v, '+', tbv, '+', t2, '+ 514 =', v + tbv + t2 + 514)
print('all assertions hold')
