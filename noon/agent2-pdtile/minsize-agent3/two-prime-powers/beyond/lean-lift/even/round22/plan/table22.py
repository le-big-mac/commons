"""Plan for twenty-two elements: the table of first splits by T20's Rules (R0) to (R6) as T20's text states them,
first for twenty elements (to hold my reading of the Rules against T20's printed table), then for twenty-two.
Every input number is a number of an earlier text, named in plan22.md; nothing here is a proof.
usage: table22.py"""
from math import comb

def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def M(r): return comb(r, r // 2)

# O(r): bad signings outside F_0 (even r) / bad signings (odd r), from beta(2..21)
O = {1: 0, 2: 0, 3: 2, 4: 0, 5: 8, 6: 2, 7: 28, 8: 8, 9: 96, 10: 40, 11: 344, 12: 154, 13: 1260, 14: 614, 15: 4654,
     16: 2348, 17: 17394, 18: 8984, 19: 65526, 20: 34434, 21: 248462}
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544, 20: 2178, 22: 8206}
NUodd = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1202, 17: 4448, 19: 16668, 21: 62838}
os_ = {1: 0, 3: 0, 5: 2, 7: 8, 9: 30, 11: 124, 13: 626, 15: 4384, 17: 17394, 19: 65526}   # 17, 19: trivial (= O)

def NU(r): return NUodd[r] if r % 2 else Z(r) + NP[r]
def PP(a, b): return O[a] * O[b] - (O[a] - os_[a]) * (O[b] - os_[b]) // 2

def splits(m):
    out = [(m,)]
    for a in range(m - 1, 0, -1):
        b = m - a
        if a >= b: out.append((a, b))
    for a in range(m - 2, 0, -1):
        for b in range(min(a, m - a - 1), 0, -1):
            c = m - a - b
            if b >= c >= 1: out.append((a, b, c))
    return out

def Eq(x, y, z):
    tot = 0
    for s in range(-min(x, y, z), min(x, y, z) + 1):
        if s == 0: continue
        if (x + s) % 2 or (y + s) % 2 or (z + s) % 2: continue
        tot += comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
    return tot

def S_R4(x, y, z, sharper=True):
    def t(a, b, c): return NP[a + b] * NP[a + c] // 2
    def u(a, b, c): return min(t(a, b, c), NP[a + b] * M(c), NP[a + c] * M(b))
    tX, tY, tZ = t(x, y, z), t(y, x, z), t(z, x, y)
    uX, uY, uZ = u(x, y, z), u(y, x, z), u(z, x, y)
    r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
    r4p = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)      # Remark R4'
    return (min(r4, r4p) if sharper else r4), r4

def row(sp, m):
    """returns (E, IIother, III, N') by the Rules alone"""
    n = NP[m]
    if len(sp) == 1 or (len(sp) == 2 and sp[1] == 1): return (0, 0, 0, n)
    if len(sp) == 2:
        a, b = sp
        if a % 2 == 0: return (0, 0, (Z(a) + O[a]) * (Z(b) + O[b]) - Z(a) * Z(b), n)
        return (0, 0, PP(a, b), n)
    a, b, c = sp
    if c == 1:
        return (0, 2 * NU(a + 1) * NU(b + 1) // 4, 0, n)
    ev = [r for r in sp if r % 2 == 0]; od = [r for r in sp if r % 2]
    if len(ev) == 3:
        III = 1
        for r in sp: III *= Z(r) + O[r]
        III -= Z(a) * Z(b) * Z(c)
        return (Eq(a, b, c), S_R4(a, b, c)[0], III, n)
    x = ev[0]; y, z = od
    def one(y, z): return NU(x + y) * min(NU(x + z) / 2, M(z) + NP[y + z] / 2, 2 ** z)
    II = int(min(one(y, z), one(z, y)))
    III = Z(x) * PP(y, z) + O[x] * O[y] * O[z]
    return (0, II, III, n)

def table(m, target, lemmas):
    rows = []
    for sp in splits(m):
        E, S, III, n = row(sp, m)
        tot = E + S + III + n
        note = ''
        if sp in lemmas:
            E2, S2, III2, n2, why = lemmas[sp]
            tot2 = (E if E2 is None else E2) + (S if S2 is None else S2) + (III if III2 is None else III2) + (n if n2 is None else n2)
            note = ' | with %s: %d (%+d)' % (why, tot2, tot2 - target)
            rows.append((sp, E, S, III, n, tot, tot2, note))
        else:
            rows.append((sp, E, S, III, n, tot, tot, note))
    return rows

if __name__ == '__main__':
    # twenty: hold against T20's printed table (Rules alone)
    printed20 = {(20,): 2178, (19, 1): 2178, (18, 2): 20146, (17, 3): 36966, (16, 4): 16266, (15, 5): 38600, (14, 6): 22550, (13, 7): 31118,
                 (12, 8): 21582, (11, 9): 27942, (10, 10): 23938, (18, 1, 1): 18846, (17, 2, 1): 2178, (16, 3, 1): 15522, (16, 2, 2): 35538,
                 (15, 4, 1): 15184, (15, 3, 2): 24702, (14, 5, 1): 14198, (14, 4, 2): 34386, (14, 3, 3): 24842, (13, 6, 1): 16042,
                 (13, 5, 2): 23342, (13, 4, 3): 27766, (12, 7, 1): 13728, (12, 6, 2): 37090, (12, 5, 3): 25902, (12, 4, 4): 34872,
                 (11, 8, 1): 14294, (11, 7, 2): 21332, (11, 6, 3): 25368, (11, 5, 4): 28510, (10, 9, 1): 13862, (10, 8, 2): 37050,
                 (10, 7, 3): 25370, (10, 6, 4): 38006, (10, 5, 5): 29552, (9, 9, 2): 20486, (9, 8, 3): 24494, (9, 7, 4): 29526,
                 (9, 6, 5): 28270, (8, 8, 4): 37058, (8, 7, 5): 28320, (8, 6, 6): 40012, (7, 7, 6): 32586}
    bad = 0
    for sp in splits(20):
        E, S, III, n = row(sp, 20)
        S_old = S
        if len(sp) == 3 and all(r % 2 == 0 for r in sp): S_old = S_R4(*sp)[1]      # the table's first numbers are without R4'
        tot = E + S_old + III + n
        if tot != printed20[sp]: bad += 1; print('TWENTY differs', sp, tot, printed20[sp])
    print('twenty: %d first splits, %d differ from the first numbers of T20\'s printed table (Rules alone, without R4\')' % (len(splits(20)), bad))

    target = 836930 - comb(22, 11)
    print('twenty-two: Z(22) = %d, the number to reach outside F_0 is %d' % (comb(22, 11), target))
    rows = table(22, target, {})
    opn = []
    print('| 3-split | equal sums | II other | III | N\' | row (Rules alone) | above(+)/below(-) %d |' % target)
    print('|---|---|---|---|---|---|---|')
    for sp, E, S, III, n, tot, tot2, note in rows:
        print('| %s | %d | %d | %d | %d | %d | %+d %s |' % (str(sp).replace(' ', ''), E, S, III, n, tot, tot - target, 'closed' if tot <= target else '**open**'))
        if tot > target: opn.append((tot - target, sp))
    print('%d first splits; %d closed by the Rules alone with the existing numbers, %d open' % (len(rows), len(rows) - len(opn), len(opn)))
    for d, sp in sorted(opn, reverse=True): print('  open', sp, '+%d' % d)
