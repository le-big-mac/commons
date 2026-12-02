# Referee, second look: small look-ups and one scenario
import copy, re
from math import comb
import mytable as mt
t = open('../../round24/plan/plan24.md', encoding='utf-8').read().split('\n')[116]
i = t.find('15184'); print('plan24.md line 117:', t[max(0, i - 330):i + 120])
t = open('../../round22/t22/result.final.md', encoding='utf-8').read().split('\n')[126]
for m in re.finditer(r'[^.;]*\b(alone|13[0-9]{4})\b[^.;]*', t):
    s = m.group(0)
    if '(ii)' in s or 'row' in s: print('T22 Remark R1642\':', s.strip()[:300])
g0 = mt.base(); S = mt.splits(); rows0 = mt.table(g0)
def tab(f):
    g = copy.deepcopy(g0); f(g); return mt.table(g)
r = tab(lambda g: g['b'].__setitem__(18, comb(18, 9) + 9772))
print('O(18) = 9772 (T18 as returned, by T22\'s Remark B): (18,6)', mt.fmt(r[(18, 6)]['row']), '(18,3,3)', mt.fmt(r[(18, 3, 3)]['row']), '(18,4,2)', mt.fmt(r[(18, 4, 2)]['row']))
r = tab(lambda g: g['b'].__setitem__(20, comb(20, 10) + 35558))
print('O(20) = 35558 (T20 as returned): (20,4)', mt.fmt(r[(20, 4)]['row']))
# T14's row (7,4,3) and T16's rows (9,4,3), (7,5,4): the count there against (R6'') in the same order and with the minimum
T = mt.T(g0)
def r6pp_one(x, y, z): return T.NU(x + y) * comb(z, z // 2) + T.NP(y + z) * 2 ** x
for (txt, x, y, z, there) in (('T14 (7,4,3)', 4, 3, 7, 312), ('T16 (9,4,3)', 4, 3, 9, 1136), ('T16 (7,5,4)', 4, 5, 7, 1038)):
    print(txt, ': NU(x+y) M(z) + NP(y+z) 2^x =', T.NU(x + y) * comb(z, z // 2), '+', T.NP(y + z) * 2 ** x, '=', r6pp_one(x, y, z), '; the text there has', there,
          '; with the two orders:', min(r6pp_one(x, y, z), r6pp_one(x, z, y)), '; T18\'s (R6) for the row:',
          mt.fmt(min(T.NU(x + a) * min(mt.Fr(T.NU(x + b), 2), comb(b, b // 2) + mt.Fr(T.NP(a + b), 2), 2 ** b) for a, b in ((y, z), (z, y)))))
    assert r6pp_one(x, y, z) == there
