"""T22: the 52 rows by the Rules, a second time: written from the Rules as part 1 of result.md states them, without
the planner's function `row` (only the numbers b, NP, NU, os are taken from tables22.py).  ASSERTED: every row by the
Rules alone equals the number of tables22.rows22() (column 'first'), column by column."""
from math import comb
from itertools import permutations
import tables22 as T
b, NP, NUo, os_ = T.b, T.NP, T.NUodd, T.os_
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
M = lambda r: comb(r, r // 2)
O = lambda r: b[r] - Z(r)
NU = lambda r: NUo[r] if r % 2 else Z(r) + NP[r]
PP = lambda a, c: O(a) * O(c) - ((O(a) - os_[a]) * (O(c) - os_[c])) // 2
def r2(sizes):
    p = q = 1
    for r in sizes: p *= Z(r) + O(r); q *= Z(r)
    return p - q
def rules(s):
    """(E, II other, III) for the 3-split s of twenty-two elements"""
    if len(s) == 1: return 0, 0, 0                                   # (R1)
    if len(s) == 2:
        a, c = s
        if c == 1: return 0, 0, 0                                    # (R1): (21,1)
        return (0, 0, r2(s)) if a % 2 == 0 else (0, 0, PP(a, c))     # (R2), (R3); II outside F_0 lies in N'
    if 1 in s:                                                       # (R5)
        a, c = [r for r in s if r != 1][:2] if s.count(1) == 1 else (s[0], 1)
        return 0, 2 * (NU(a + 1) // 2) * (NU(c + 1) // 2), 0
    if all(r % 2 == 0 for r in s):                                   # (R4) with (R4')
        E = 0
        for sm in range(-min(s), min(s) + 1, 2):
            if sm: E += comb(s[0], (s[0] + sm) // 2) * comb(s[1], (s[1] + sm) // 2) * comb(s[2], (s[2] + sm) // 2)
        t = {}; u = {}
        for i in range(3):
            j, k = [x for x in range(3) if x != i]
            t[i] = NP[s[i] + s[j]] * NP[s[i] + s[k]] / 2
            u[i] = min(t[i], NP[s[i] + s[j]] * M(s[k]), NP[s[i] + s[k]] * M(s[j]))
        r4 = min(t[0] + t[1] + t[2], u[0] + u[1] + u[2] + min(t.values()))
        r4p = min(t[i] + sum(u[j] for j in range(3) if j != i) for i in range(3))
        return E, int(min(r4, r4p)), r2(s)
    x = [r for r in s if r % 2 == 0][0]; odd = [r for r in s if r % 2]      # (R6)
    II = min(NU(x + y) * min(NU(x + z) / 2, M(z) + NP[y + z] / 2, 2 ** z) for y, z in permutations(odd))
    return 0, int(II), Z(x) * PP(odd[0], odd[1]) + O(x) * O(odd[0]) * O(odd[1])
rows = {r[0]: r for r in T.rows22()}; assert len(rows) == 52
for s, (sp, E, S, III, III2, n, first, tot, why) in rows.items():
    e2, s2, iii2 = rules(s)
    assert (e2, s2, iii2) == (E, S, III) and first == E + S + III + 8206, (s, (e2, s2, iii2), (E, S, III))
print('the 52 rows by the Rules, evaluated a second time from the text of the Rules: equal to tables22.py column by column (asserted)')
