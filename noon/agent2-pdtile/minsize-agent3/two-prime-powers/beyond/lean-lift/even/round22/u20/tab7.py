"""U20: the tables that the proofs of Lemma NH22 and Corollary U20c quote, computed by a program of my own (it shares no code
with N22's tab22.py; the numbers n(r), omega(u) are those of N22's paragraph "The numbers" for the powers of 5).
(1) twenty-two elements, the first live level of 7, a full group with a single element: Tool B's number
    2 * prod n(r_t) * W(R) for every structure; ASSERTED: 3466 at ((13,4,1^5); 0), 3432 at ((16,1^6); 0), at most 2796 elsewhere.
(2) twenty-two elements, one level of 5: Tool 1's number of signings outside sum 0 for every structure (full groups with sizes
    of one parity; R other elements, R even); ASSERTED: more than 3552 exactly for the ten heavy lists (R = 0, one full group)
    and for ((4,4,4,4,4); 2), ((6,4,4,4,2); 2), ((6,6,4,2,2); 2), ((8,4,4,2,2); 2) with 4100, 3840, 3600, 3584.
(3) fourteen elements, signings bad at ONE power 5^k (sum 0 included): if some group at level k is full, at most 350 (Tool 1);
    if none is full and the fourteen meet at least two classes modulo 5^k, at most 1848.  ASSERTED.
(4) the sums."""
from math import comb
from itertools import combinations_with_replacement
from functools import lru_cache
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
def parts(total, k, cap=None):
    cap = total if cap is None else cap
    if k == 0:
        if total == 0: yield ()
        return
    for f in range(min(cap, total - (k - 1)), 0, -1):
        if f * k < total: break
        for rest in parts(total - f, k - 1, f): yield (f,) + rest
def show(s):
    out = []; i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]: j += 1
        out.append('%d^%d' % (s[i], j - i) if j - i > 1 else '%d' % s[i]); i = j
    return '(' + ','.join(out) + ')'
# ---- (1)
n5 = dict(zip(range(2, 17), [0, 3, 1, 10, 3, 35, 10, 127, 35, 466, 126, 1733, 462, 6503, 1716]))
om5 = dict(zip(range(1, 16), [0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 252, 3466, 924]))
def groupnum(s):
    w = 2
    for r in s:
        if r >= 2: w *= n5[r]
    return w
@lru_cache(maxsize=None)
def Fbest(u):
    """the largest number of a further full group of 7 with a single element and u elements in all"""
    return max([groupnum(s) for s in parts(u, 7) if 1 in s], default=0)
@lru_cache(maxsize=None)
def W(R):
    if R == 0: return 1
    return max(max(om5[u], Fbest(u)) * W(R - u) for u in range(1, R + 1))
lst = []
for R in range(0, 22 - 7 + 1):
    for s in parts(22 - R, 7):
        if 1 in s: lst.append((groupnum(s) * W(R), s, R))
lst.sort(reverse=True)
print('(1) twenty-two, level of 7, a full group with a single element (%d structures), from the top: %s' % (len(lst), '; '.join('(%s; %d): %d' % (show(s), R, v) for v, s, R in lst[:12])))
assert lst[0] == (3466, (13, 4, 1, 1, 1, 1, 1), 0) and lst[1] == (3432, (16, 1, 1, 1, 1, 1, 1), 0) and lst[2][0] == 2796 and all(v <= 2796 for v, s, R in lst[2:])
print('    W(R), R = 0..15:', [W(R) for R in range(16)])
print('    with R > 0, from the top: %s' % '; '.join('(%s; %d): %d' % (show(s), R, v) for v, s, R in [t for t in lst if t[2] > 0][:6]))
# ---- (2), (3): Tool 1 for one level of 5
def tool1(m, nonzero):
    """dict (tuple of full groups, R) -> number of signings bad at 5^k that Tool 1 allows (sum != 0 if nonzero), R even"""
    gs = [s for tot in range(5, m + 1) for s in parts(tot, 5) if len({r % 2 for r in s}) == 1]
    out = {}
    for ng in range(1, m // 5 + 1):
        for ch in combinations_with_replacement(gs, ng):
            R = m - sum(sum(g) for g in ch)
            if R < 0: continue
            if R % 2: out[(ch, R)] = 0; continue
            def rec(k, tot):
                if k == len(ch): return 1 if (tot != 0 or not nonzero) else 0
                g = ch[k]; acc = 0
                for s in range(-min(g), min(g) + 1):
                    if (s - g[0]) % 2: continue
                    w = 1
                    for r in g: w *= comb(r, (r + s) // 2)
                    acc += w * rec(k + 1, tot + s)
                return acc
            out[(ch, R)] = rec(0, 0) * Z(R)
    return out
t22 = tool1(22, True)
big = sorted([(v, ch, R) for (ch, R), v in t22.items() if v > 3552], reverse=True)
print('(2) twenty-two, one level of 5, sum not 0 (%d structures); those with more than 3552: %s' % (len(t22), '; '.join('(%s; %d): %d' % (' and '.join(show(g) for g in ch), R, v) for v, ch, R in big)))
heavy = [s for s in parts(22, 5) if all(r % 2 == 0 for r in s)]
assert len(heavy) == 10
want = {((s,), 0) for s in heavy} | {(((4, 4, 4, 4, 4),), 2), (((6, 4, 4, 4, 2),), 2), (((6, 6, 4, 2, 2),), 2), (((8, 4, 4, 2, 2),), 2)}
assert {(ch, R) for v, ch, R in big} == want
assert [t22[(((4, 4, 4, 4, 4),), 2)], t22[(((6, 4, 4, 4, 2),), 2)], t22[(((6, 6, 4, 2, 2),), 2)], t22[(((8, 4, 4, 2, 2),), 2)]] == [4100, 3840, 3600, 3584]
assert t22[(((6, 4, 4, 4, 4),), 0)] == 7692
nxt = sorted([(v, ch, R) for (ch, R), v in t22.items() if v <= 3552], reverse=True)[:4]
print('    the next: %s' % '; '.join('(%s; %d): %d' % (' and '.join(show(g) for g in ch), R, v) for v, ch, R in nxt))
t14 = tool1(14, False)
top14 = sorted([(v, ch, R) for (ch, R), v in t14.items()], reverse=True)[:4]
print('(3) fourteen, one level of 5 with a full group, sum 0 included, from the top: %s' % '; '.join('(%s; %d): %d' % (' and '.join(show(g) for g in ch), R, v) for v, ch, R in top14))
assert top14[0][0] == 350
nofull = max(Z(a) * Z(14 - a) for a in range(2, 13, 2))
best = 0
def evenparts(total, cap):
    if total == 0: yield (); return
    for f in range(min(cap, total), 0, -2):
        for rest in evenparts(total - f, f): yield (f,) + rest
for p in evenparts(14, 14):
    if len(p) >= 2:
        w = 1
        for a in p: w *= Z(a)
        best = max(best, w)
print('    no full group, at least two classes (even sizes, sums 0): at most %d' % best)
assert best == 1848 == nofull
# ---- (4)
print('(4) 3552 + 2796 + 330 + 92 + 8 + 2 =', 3552 + 2796 + 330 + 92 + 8 + 2, '; 4100 + 514 =', 4100 + 514, '; 3466 + 330 + 92 + 8 + 2 =', 3466 + 330 + 92 + 8 + 2)
assert 3552 + 2796 + 330 + 92 + 8 + 2 == 6780
print('    twenty elements: 92 + 26 + 2 =', 92 + 26 + 2, '; 1906 + 120 =', 1906 + 120, '; 2050 + 26 =', 2050 + 26)
# ---- (5) for Statement 10: one level of 5, the structures with more than 2772 that are not heavy
def kind10(ch, R):
    if len(ch) == 1 and R == 0 and all(r % 2 == 0 for r in ch[0]): return 'heavy'
    if len(ch) == 1 and all(r % 2 == 0 and r <= 8 for r in ch[0]) and R <= 8: return 'G5'
    if (ch, R) in ((((10, 4, 2, 2, 2),), 2), (((12, 2, 2, 2, 2),), 2)): return 'v'
    if (tuple(sorted(ch, reverse=True)), R) == (((13, 1, 1, 1, 1), (1, 1, 1, 1, 1)), 0): return 'vi'
    return None
rest = sorted([(v, ch, R) for (ch, R), v in t22.items() if kind10(ch, R) is None], reverse=True)
print('(5) twenty-two, one level of 5, sum not 0: the structures that are not heavy, not (one full group of five even sizes of at most 8 with at most eight other elements), not ((10,4,2^3); 2), ((12,2^4); 2), ((13,1^4) and (1^5); 0), from the top: %s' % '; '.join('(%s; %d): %d' % (' and '.join(show(g) for g in ch), R, v) for v, ch, R in rest[:8]))
assert rest[0][0] == 2772
g5 = sorted([(v, ch, R) for (ch, R), v in t22.items() if kind10(ch, R) == 'G5'], reverse=True)
print('    one full group of five even sizes of at most 8 with at most eight other elements, from the top: %s' % '; '.join('(%s; %d): %d' % (show(ch[0]), R, v) for v, ch, R in g5[:8]))
assert g5[0][0] == 4100
assert t22[(((10, 4, 2, 2, 2),), 2)] == 3360 and t22[(((12, 2, 2, 2, 2),), 2)] == 3168 and [v for (ch, R), v in t22.items() if kind10(ch, R) == 'vi'] == [3432]
# the two-level structures of N22's Lemma C22 (5) that are not heavy: Tool 1 for the lower level + the bound for T(B, i)
two = {'(12,2,2,2,2) and a class of two': t22[(((12, 2, 2, 2, 2),), 2)] + 8 * 2 ** 4 * 2,
       '(10,4,2,2,2) and a class of two': t22[(((10, 4, 2, 2, 2),), 2)] + 2 * 6 * 2 ** 3 * 2,
       '(10,2,2,2,2) and four further elements': t22[(((10, 2, 2, 2, 2),), 4)] + 2 * 2 ** 4 * 6,
       '(2,2,2,2,2), a class of ten and a class of two': t22[(((2, 2, 2, 2, 2),), 12)] + 2 * 2 ** 5 * 2,
       '(2,2,2,2,2) and a class of twelve': t22[(((2, 2, 2, 2, 2),), 12)] + 8 * 2 ** 5,
       '(4,2,2,2,2) and a class of ten': t22[(((4, 2, 2, 2, 2),), 10)] + 2 * 6 * 2 ** 4}
print('    two levels (Tool 1 for the lower level + the bound for T(B, i)):', two)
assert [two[k] for k in two] == [3424, 3552, 2712, 1976, 2104, 2208]
print('    3360 + 192 + 514 =', 3360 + 192 + 514, '; 3168 + 256 + 4 + 514 =', 3168 + 256 + 4 + 514, '; 3432 + 4 + 514 =', 3432 + 4 + 514, '; 2772 + 2796 + 330 + 92 + 8 + 2 =', 2772 + 2796 + 330 + 92 + 8 + 2)
assert 2772 + 2796 + 330 + 92 + 8 + 2 == 6000
# ---- (6) ADDED AFTER THE REPORTS: the numbers of Statement 13 and the case list of Statement 14 (Theorem E)
t7 = sorted(tool1(7, False).values(), reverse=True)[:2]; t12 = max(tool1(12, False).values()); t15 = sorted(set(tool1(15, True).values()), reverse=True)[:2]; t17 = sorted(set(tool1(17, True).values()), reverse=True)[:3]
nf12 = max(Z(a) * Z(12 - a) for a in range(2, 11, 2))
print('(6) one level of 5, Tool 1: seven elements (sum 0 included), the two largest: %s; twelve elements with a full group (sum 0 included): at most %d; twelve elements, no full group, two classes: at most %d; fifteen elements (sum not 0), the two largest: %s; seventeen elements (sum not 0), the three largest: %s' % (t7, t12, nf12, t15, t17))
assert t7 == [6, 4] and t12 == 104 and nf12 == 504 and t15 == [924, 756] and t17 == [3432, 2772, 2520]
print('    2540 / 3 = %.2f; 3 * 924 = %d; 3432 + 432 = %d' % (2540 / 3, 3 * 924, 3432 + 432))
def caseE(ch, R):
    even = [all(r % 2 == 0 for r in g) for g in ch]
    if len(ch) == 1:
        g = ch[0]
        if not even[0]: return 'one odd full group (the number of other elements is odd: no signing)'
        if R == 0: return 'heavy'
        if g[0] + g[-1] <= 12: return 'E3'
        return '(v) for (12,2,2,2,2)'
    key = tuple(sorted(ch, reverse=True))
    if len(ch) == 2 and R == 0 and not any(even): return '(vi)' if key == ((13, 1, 1, 1, 1), (1, 1, 1, 1, 1)) else 'E2'
    if key == ((11, 1, 1, 1, 1), (1, 1, 1, 1, 1)) and R == 2: return 'E4'
    if key == ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)) and R == 12: return 'E5'
    return 'left'
from collections import Counter as _C
cases = _C(caseE(ch, R) for (ch, R) in t22); mx = {}
for (ch, R), v in t22.items(): mx[caseE(ch, R)] = max(mx.get(caseE(ch, R), 0), v)
print('    the 197 structures by the case of Statement 14 (number of structures; largest number of Tool 1):', sorted((c, cases[c], mx[c]) for c in cases))
assert sum(cases.values()) == 197 and cases['(v) for (12,2,2,2,2)'] == 1 and t22[(((12, 2, 2, 2, 2),), 2)] == 3168 and mx['one odd full group (the number of other elements is odd: no signing)'] == 0
assert mx['left'] <= 1512 and mx['E2'] <= 2772 and all(len(ch) >= 2 for (ch, R) in t22 if caseE(ch, R) == 'left')
def tbound(ch, R):
    g = ch[0]; best = 0
    def evp(total, cap):
        if total == 0: yield (); return
        for f in range(min(cap, total), 0, -2):
            for rest in evp(total - f, f): yield (f,) + rest
    for p in evp(R, R):
        p1 = 1; p0 = 1
        for x in list(g) + list(p): p1 *= Z(x) + {10: 2, 12: 8}.get(x, 0); p0 *= Z(x)
        best = max(best, p1 - p0)
    return best
e3 = sorted([(v + tbound(ch, R) + 514, v, tbound(ch, R), ch, R) for (ch, R), v in t22.items() if caseE(ch, R) == 'E3'], reverse=True)
print('    E3: Tool 1 + the bound for the higher levels + 514, from the top: %s' % '; '.join('(%s; %d): %d + %d + 514 = %d' % (show(ch[0]), R, v, tb, tot) for tot, v, tb, ch, R in e3[:6]))
assert e3[0][0] == 4614 and e3[1][0] <= 4354 + 0 and all(tb <= 256 for tot, v, tb, ch, R in e3)
print('    the largest: E2: %d + 514 = %d; E4: %d + 514 = %d; E5: %d + 514 = %d; left: %d + 2540 + 432 = %d' % (mx['E2'], mx['E2'] + 514, mx['E4'], mx['E4'] + 514, mx['E5'], mx['E5'] + 514, mx['left'], mx['left'] + 2540 + 432))
assert mx['E4'] == 1848 and mx['E5'] == 1848 and mx['left'] + 2540 + 432 <= 4614
print('all assertions hold')
