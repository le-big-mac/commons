# Referee, second look: the numbers of the clauses added after the reports, computed by mytable.py and
# ASSERTED to stand in the line of the revised text where the clause is.
import copy
from math import comb
from fractions import Fraction as Fr
import mytable as mt
TARGET = mt.TARGET
L = open('../t24/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
S = mt.splits(); g0 = mt.base(); rows0 = mt.table(g0)
closed0 = [s for s in S if rows0[s]['row'] <= TARGET]
def tab(f):
    g = copy.deepcopy(g0); f(g); return mt.table(g)
def limit(setter, start):
    def opens(v):
        r = tab(lambda g: setter(g, v)); return any(r[s]['row'] > TARGET for s in closed0)
    lo, hi = start, start + 4000000
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if opens(mid): hi = mid
        else: lo = mid
    return lo
def f4(T, o, T2, o2): return Fr(T * T2) - Fr((T - o) * (T2 - o2), 2)
checks = []   # (line number, what, value)
# Statement 11 (line 116)
checks += [(116, 'O21 row (19,2)', 62838 + 2 * g0['b'][19]), (116, 'O21 row (18,3)', 62838 + 2 * g0['b'][18]),
           (116, 'trace', ((TARGET - 30928) // 2 - 62838) // 2), (116, 'list (2) for b(19)', limit(lambda g, v: g['b'].__setitem__(19, v), g0['b'][19])),
           (116, 'b(18) limit', limit(lambda g, v: g['b'].__setitem__(18, v), g0['b'][18]))]
r = tab(lambda g: g['b'].__setitem__(18, comb(18, 9) + 9278))
checks += [(116, '(18,6) with 9278', r[(18, 6)]['row']), (116, '(18,3,3) with 9278', r[(18, 3, 3)]['row']), (116, '(18,4,2) with 9278', r[(18, 4, 2)]['row'])]
r = tab(lambda g: g['b'].__setitem__(20, comb(20, 10) + 35538)); checks += [(116, '(20,4) with 35538', r[(20, 4)]['row'])]
r = tab(lambda g: g['b'].__setitem__(22, 851172)); checks += [(116, '(22,2) with 851172', r[(22, 2)]['row'])]
nu23 = limit(lambda g, v: g['NUodd'].__setitem__(23, v), g0['NUodd'][23])
checks += [(116, 'NU(23) limit', nu23), (116, 'NU(23) room', nu23 - g0['NUodd'][23]), (116, '(18,4,2) by (iii)', 350064 + 13068 + 12 * 8468 + 30928)]
# Statement 13 (line 120)
r = tab(lambda g: g['os'].__setitem__(17, 15280)); checks += [(120, '(17,7) with 15280', r[(17, 7)]['row'])]
checks += [(120, '(17,7) by OS\' with 15280', max(f4(17394, 4584, 28, 8), f4(15280, 15280, 28, 8)) + 30928)]
r = tab(lambda g: g['os'].__setitem__(15, 4158)); checks += [(120, '(15,9) with 4158', r[(15, 9)]['row'])]
checks += [(120, '(15,9) by OS\' with 4158', max(f4(4654, 1236, 96, 30), f4(4158, 4158, 96, 30)) + 30928)]
a, b = f4(65526, 17212, 8, 2), f4(57346, 57346, 8, 2)
checks += [(120, 'f(65526,17212,8,2)', a), (120, 'f(57346,57346,8,2)', b), (120, '(19,5) row', max(a, b) + 30928), (120, '(19,5) room', TARGET - max(a, b) - 30928),
           (120, '(19,5) by L195', rows0[(19, 5)]['row']), (120, '(21,3) by case', max(f4(248462, 65016, 2, 0), f4(215998, 215998, 2, 0))),
           (120, 'OS\' (17,7)', max(f4(17394, 4584, 28, 8), f4(15344, 15344, 28, 8))), (120, 'OS\' (15,9)', max(f4(4654, 1236, 96, 30), f4(4384, 4384, 96, 30)))]
# Statement 10 (line 114), Statement 12 (line 118)
checks += [(114, '(R4) alone for (10,8,6)', min(rows0[(10, 8, 6)]['II_parts'][:2])), (114, '(R4\') for (10,8,6)', rows0[(10, 8, 6)]['II']),
           (114, 'upper end', rows0[(10, 8, 6)]['row'] + mt.F0), (118, 'column III of (22,2)', rows0[(22, 2)]['III'])]
# the end of Theorem A24 (line 112)
r = tab(lambda g: g['b'].__setitem__(7, 29))
checks += [(112, 'os(17) limit', limit(lambda g, v: g['os'].__setitem__(17, v), 15344)), (112, '(17,7) with b(7) = 29', r[(17, 7)]['row']),
           (112, 'b(17) limit', limit(lambda g, v: g['b'].__setitem__(17, v), g0['b'][17])), (112, 'os(7) limit', 'os(7) ≤ %d' % limit(lambda g, v: g['os'].__setitem__(7, v), 8)),
           (112, 'row without the two remarks', 350064 + 13068 + 12 * 8558 + 30928), (112, 'its room', TARGET - (350064 + 13068 + 12 * 8558 + 30928)),
           (112, 'O1 limit', (TARGET - 30928) // 2), (112, '(17,7) trivial os(17)', 17394 * 28 + 30928)]
# Statement 5 (line 38), Statement 8 (line 44)
for s in [(13, 7, 4), (11, 9, 4), (11, 7, 6), (10, 7, 7), (9, 8, 7)]:
    checks.append((38, '(R6\'\') row %s' % mt.nm(s), rows0[s]['E'] + rows0[s]['R6pp'] + rows0[s]['III'] + rows0[s]['N']))
checks += [(44, 'under (ii) alone', 350064 + 10888 + 107808 + 30928), (44, 'its room', TARGET - (350064 + 10888 + 107808 + 30928)),
           (44, '12*8558', 12 * 8558), (44, 'row', 350064 + 13068 + 12 * 8558 + 30928), (44, 'room', TARGET - (350064 + 13068 + 12 * 8558 + 30928)),
           (44, '10888 - 10248', 10888 - 10248), (44, '4*1026 + 6*1024', 4 * 1026 + 6 * 1024)]
# part 0 (line 7): the same numbers again
for v in (10248, 499688, 395096, 371812, 386108, 399952, 380660, 496756, 5198, 102696, 7660, 3261692, 3206024, 3201616, 3167080, 495676, 6278, 501868, 490232):
    checks.append((7, 'part 0', v))
nbad = 0
for ln, what, v in checks:
    sv = v if isinstance(v, str) else mt.fmt(v)
    ok = sv in L[ln - 1]
    if not ok:
        nbad += 1; print('NOT IN LINE', ln, what, sv)
print('numbers computed and looked up in their lines of the revised text:', len(checks), '; not found:', nbad)
assert nbad == 0
