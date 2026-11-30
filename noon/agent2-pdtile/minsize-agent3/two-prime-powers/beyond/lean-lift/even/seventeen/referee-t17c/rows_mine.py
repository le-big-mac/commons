# Referee's recomputation of the table of Lemma S17, written from the formulas of the proof (not from tables17.py).
from math import comb
from fractions import Fraction as F
beta = {2: F(1, 2), 3: F(1, 4), 4: F(3, 8), 5: F(1, 4), 6: F(11, 32), 7: F(7, 32), 8: F(39, 128), 9: F(3, 16),
        10: F(73, 256), 11: F(43, 256), 12: F(539, 2048), 13: F(315, 2048), 14: F(2023, 8192), 15: F(2327, 16384)}
b = {1: 0}
for r, v in beta.items():
    x = v * 2 ** r; assert x.denominator == 1; b[r] = int(x)
print('b(r), r = 1..15:', [b[r] for r in range(1, 16)])
# nu'(r), even r: bound for N' ; nu(r), odd r: bound for N
nup = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34}
nu = {1: 0, 3: 0, 5: 2, 7: 128 // 16, 9: 13 * 512 // 256, 11: 92, 13: 330, 15: 1204}
for r, v in nup.items(): nu[r] = comb(r, r // 2) + v
print('nu(r), r = 1..15:', [nu[r] for r in range(1, 16)])
NB = 4448
def parts3(m):
    out = [(m,)]
    for a in range(m - 1, 0, -1):
        if a >= m - a: out.append((a, m - a))
    for a in range(m - 2, 0, -1):
        for bb in range(min(a, m - a - 1), 0, -1):
            c = m - a - bb
            if 1 <= c <= bb: out.append((a, bb, c))
    return out
def bound(s):
    if len(s) == 1: return (NB, 0, 0, 'no split')
    if len(s) == 2:
        a, c = s
        if c == 1: return (NB, 0, 0, 'single + empty')
        return (NB, 0, b[a] * b[c], 'two classes: II in N')
    a, bb, c = s
    III = b[a] * b[bb] * b[c]
    if c == 1:
        assert nu[a + 1] % 2 == 0 and nu[bb + 1] % 2 == 0
        return (NB, 2 * (nu[a + 1] // 2) * (nu[bb + 1] // 2), III, '(a,b,1)')
    odd = [x for x in s if x % 2]
    if len(odd) == 3:
        M = sum(comb(a, (a + t) // 2) * comb(bb, (bb + t) // 2) * comb(c, (c + t) // 2) for t in range(-c, c + 1, 2))
        II = M + nup[a + bb] * 2 ** c + nup[a + c] * 2 ** bb + nup[bb + c] * 2 ** a
        return (NB, II, III, 'all odd, M=%d' % M)
    assert len(odd) == 1
    o = odd[0]; ev = [x for x in s if x % 2 == 0]
    c1 = nu[ev[0] + o] * 2 ** ev[1]; c2 = nu[ev[1] + o] * 2 ** ev[0]
    return (NB, min(c1, c2), III, 'one odd: %d / %d' % (c1, c2))
S = parts3(17); print('number of 3-splits:', len(S))
mine = {}
for s in S:
    if s == (15, 1, 1): continue
    N, II, III, how = bound(s); mine[s] = (N, II, III, N + II + III)
    print(str(s).replace(' ', '').replace(',)', ')'), N, II, III, N + II + III, ' ', how)
print('largest:', max((v[3], s) for s, v in mine.items()))
# the author's table as printed in result.md
import re
txt = open('/home/agent3/lean/lift-check/even/seventeen/t17/result.md', encoding='utf-8').read()
rows = re.findall(r'^\| \(([0-9,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$', txt, flags=re.M)
auth = {tuple(int(x) for x in r[0].split(',')): tuple(int(x) for x in r[1:]) for r in rows}
print('rows read from result.md:', len(auth))
diff = [(s, mine[s], auth.get(s)) for s in mine if auth.get(s) != mine[s]]
print('rows that differ:', diff); print('rows of result.md not in mine:', [s for s in auth if s not in mine])
