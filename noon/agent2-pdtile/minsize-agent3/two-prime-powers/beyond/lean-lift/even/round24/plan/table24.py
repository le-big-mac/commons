"""Plan for twenty-four elements: the table of first splits by the Rules (R0) to (R6) and Remark R4' as T22's statement 1
states them, first for twenty-two elements (to hold my reading of the Rules against T22's printed table: 52 rows, the
first numbers of each row), then for twenty-four.  Every input number is a number of an earlier text, named in
plan24.md, except NP(24), for which NO text exists: the table is printed for NP(24) = X with X = 30928 (the record's
own number of signings outside sum 0 that are bad at a divisor prime to 3; a count from below, NOT a bound) and the
dependence on X is printed.  Nothing here is a proof.
usage: table24.py"""
from math import comb

def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def M(r): return comb(r, r // 2)

# b(r) = all bad signings; O(r): bad outside F_0 (even r) / bad (odd r)
b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654,
     16: 15218, 17: 17394, 18: 57604, 19: 65526, 20: 219190, 21: 248462, 22: 836930, 23: 947100}
O = {r: b[r] - Z(r) for r in b}
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544, 20: 2178, 22: 8206}
NUodd = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1202, 17: 4448, 19: 16668, 21: 62838, 23: 240278}
os22 = {1: 0, 3: 0, 5: 2, 7: 8, 9: 30, 11: 124, 13: 626, 15: 4384, 17: 17394, 19: 65526}            # as T22's Theorem A22 takes them
os24 = dict(os22); os24.update({17: 15344, 19: 57346, 21: 248462})   # T22's Remark OS for 17, 19; 21: trivial (= O(21))
os24s = dict(os24); os24s[21] = 215998                                # O21's Theorem O as returned (3-split not (19,1,1)); (19,1,1): 62838 + 2178 = 65016 by L193 (i) one size up (NOT written)

def splits(m):
    out = [(m,)]
    for a in range(m - 1, 0, -1):
        c = m - a
        if a >= c: out.append((a, c))
    for a in range(m - 2, 0, -1):
        for c in range(min(a, m - a - 1), 0, -1):
            d = m - a - c
            if c >= d >= 1: out.append((a, c, d))
    return out

def Eq(x, y, z):
    tot = 0
    for s in range(-min(x, y, z), min(x, y, z) + 1):
        if s == 0 or (x + s) % 2 or (y + s) % 2 or (z + s) % 2: continue
        tot += comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
    return tot

class Rules:
    def __init__(self, m, NPm, os_):
        self.m = m; self.NP = dict(NP); self.NP[m] = NPm; self.os = os_
    def NU(self, r): return NUodd[r] if r % 2 else Z(r) + self.NP[r]
    def PP(self, a, c): return O[a] * O[c] - (O[a] - self.os[a]) * (O[c] - self.os[c]) // 2
    def S_R4(self, x, y, z):
        NPd = self.NP
        def t(a, c, d): return NPd[a + c] * NPd[a + d] // 2
        def u(a, c, d): return min(t(a, c, d), NPd[a + c] * M(d), NPd[a + d] * M(c))
        tX, tY, tZ = t(x, y, z), t(y, x, z), t(z, x, y)
        uX, uY, uZ = u(x, y, z), u(y, x, z), u(z, x, y)
        r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
        r4p = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
        return min(r4, r4p), r4
    def row(self, sp):
        """(E, II other, III) by the Rules alone; N' is added by the caller"""
        if len(sp) == 1 or (len(sp) == 2 and sp[1] == 1): return (0, 0, 0)
        if len(sp) == 2:
            a, c = sp
            if a % 2 == 0: return (0, 0, (Z(a) + O[a]) * (Z(c) + O[c]) - Z(a) * Z(c))
            return (0, 0, self.PP(a, c))
        a, c, d = sp
        if d == 1: return (0, 2 * self.NU(a + 1) * self.NU(c + 1) // 4, 0)
        ev = [r for r in sp if r % 2 == 0]; od = [r for r in sp if r % 2]
        if len(ev) == 3:
            III = 1
            for r in sp: III *= Z(r) + O[r]
            III -= Z(a) * Z(c) * Z(d)
            return (Eq(a, c, d), self.S_R4(a, c, d)[0], III)
        x = ev[0]; y, z = od
        def one(y, z): return self.NU(x + y) * min(self.NU(x + z) / 2, M(z) + self.NP[y + z] / 2, 2 ** z)
        II = int(min(one(y, z), one(z, y)))
        return (0, II, Z(x) * self.PP(y, z) + O[x] * O[y] * O[z])

# pair lemmas as they stand: pairs (eta, eta') of bad signings of two classes, bad at one common divisor, not both of sum 0
PAIR = {(14, 6): (14616, "T22's Lemma P146"), (12, 8): (13276, "T22's Lemma P128"), (10, 10): (14184, "T22's Lemma P1010"),
        (12, 6): (3704, "T20's Lemma P126"), (10, 8): (3504, "T20's Lemma P108"), (8, 8): (752, "T20's Lemma P88'"), (10, 6): (928, "T20's Lemma P106'")}
PAIRs = dict(PAIR); PAIRs[(14, 6)] = (14216, "T22's Remark P146'"); PAIRs[(10, 10)] = (14008, "T22's Remark P1010'")

def III_lemma(sp, pair):
    """the best bound for III minus F_0 of a row of three even classes from the existing pair lemmas, as T22's Theorem A22 and
    Remark C use them: a class of 2 or 4 has only bad signings of sum 0 (2 or 6 of them); otherwise pairs * b(third) + Z*Z*O(third)."""
    best = None
    for i in range(3):
        k = sp[i]; rest = tuple(sorted((sp[j] for j in range(3) if j != i), reverse=True))
        if rest not in pair: continue
        p, why = pair[rest]
        if k in (2, 4): val = b[k] * p
        else: val = p * b[k] + Z(rest[0]) * Z(rest[1]) * O[k]
        if best is None or val < best[0]: best = (val, why)
    return best

if __name__ == '__main__':
    # twenty-two: hold against the first numbers of T22's printed table (Rules alone, with R4')
    printed22 = {(22,): 8206, (21, 1): 8206, (20, 2): 77074, (19, 3): 139258, (18, 4): 62110, (17, 5): 147358, (16, 6): 85602, (15, 7): 135818,
        (14, 8): 83554, (13, 9): 108244, (12, 10): 90134, (11, 11): 102342, (20, 1, 1): 71044, (19, 2, 1): 8206, (18, 3, 1): 58210, (18, 2, 2): 136014,
        (17, 4, 1): 57370, (17, 3, 2): 94450, (16, 5, 1): 52686, (16, 4, 2): 131166, (16, 3, 3): 93342, (15, 6, 1): 60230, (15, 5, 2): 98842,
        (15, 4, 3): 116090, (14, 7, 1): 50276, (14, 6, 2): 141760, (14, 5, 3): 96830, (14, 4, 4): 133674, (13, 8, 1): 53264, (13, 7, 2): 81712,
        (13, 6, 3): 97350, (13, 5, 4): 108962, (12, 9, 1): 50116, (12, 8, 2): 139980, (12, 7, 3): 93366, (12, 6, 4): 144002, (12, 5, 5): 109494,
        (11, 10, 1): 51078, (11, 9, 2): 74914, (11, 8, 3): 90538, (11, 7, 4): 108090, (11, 6, 5): 104310, (10, 10, 2): 143990, (10, 9, 3): 90538,
        (10, 8, 4): 144354, (10, 7, 5): 105372, (10, 6, 6): 155772, (9, 9, 4): 104884, (9, 8, 5): 101440, (9, 7, 6): 118162, (8, 8, 6): 152872, (8, 7, 7): 117862}
    R22 = Rules(22, 8206, os22); bad = 0
    for sp in splits(22):
        E, S, III = R22.row(sp)
        if E + S + III + 8206 != printed22[sp]: bad += 1; print('TWENTY-TWO differs', sp, E + S + III + 8206, printed22[sp])
    print('twenty-two: %d first splits, %d differ from the first numbers of T22\'s printed table' % (len(splits(22)), bad))
    for sp, want in (((14, 6, 2), 130248), ((12, 8, 2), 127724), ((10, 10, 2), 128838), ((12, 6, 4), 134810), ((10, 8, 4), 134562), ((8, 8, 6), 143368), ((10, 6, 6), 145740)):
        E, S, III = R22.row(sp); got = E + S + III_lemma(sp, PAIR)[0] + 8206
        print('   twenty-two with the pair lemmas, %s: %d (T22 prints %d) %s' % (sp, got, want, 'same' if got == want else 'DIFFERS'))

    X = 30928
    target = 3205822 - comb(24, 12)
    print('twenty-four: Z(24) = %d; the number to reach outside F_0 is %d; N\' is taken as X = %d (NO text has a bound for it)' % (comb(24, 12), target, X))
    R = Rules(24, X, os24); Rs = Rules(24, X, os24s)
    rows = []; nopen = nopen2 = 0
    print('| 3-split | equal sums | II other | III (Rules) | III (existing lemma) | row without N\' | row at X = 30928 | against %d | closed while X is at most |' % target)
    print('|---|---|---|---|---|---|---|---|---|')
    for sp in splits(24):
        E, S, III = R.row(sp)
        lem = None
        if len(sp) == 3 and all(r % 2 == 0 for r in sp): lem = III_lemma(sp, PAIR)
        III2 = min(III, lem[0]) if lem else III
        base = E + S + III2
        tot = base + X
        st = 'closed' if tot <= target else '**open**'
        if E + S + III + X > target: nopen += 1
        if tot > target: nopen2 += 1
        rows.append((sp, E, S, III, lem, base, tot))
        print('| %s | %d | %d | %d | %s | %d | %d | %+d %s | %d |' % (str(sp).replace(' ', ''), E, S, III, ('%d (%s)' % lem) if lem else '-', base, tot, tot - target, st, target - base))
    print('%d first splits; by the Rules alone at X = %d: %d closed, %d open; with the existing pair lemmas: %d closed, %d open' % (len(rows), X, len(rows) - nopen, nopen, len(rows) - nopen2, nopen2))
    print('open rows (with the existing lemmas), by how much:')
    for sp, E, S, III, lem, base, tot in sorted(rows, key=lambda r: -r[6]):
        if tot > target: print('   %s: %d, +%d; left for (II other) + III after E and X: %d' % (sp, tot, tot - target, target - E - X))
    print('largest row: %d; so with a bound X for N\'(24) the table alone gives at most %d + (X - 30928) + %d bad signings' % (max(r[6] for r in rows), max(r[6] for r in rows), comb(24, 12)))
    # sensitivity: sharper remarks, os(21), and N'(24) larger
    print('with T22\'s Remarks P146\', P1010\' (14216, 14008):')
    for sp in ((14, 6, 4), (10, 10, 4)):
        E, S, III = R.row(sp); l = III_lemma(sp, PAIRs); print('   %s: %d (%+d)' % (sp, E + S + l[0] + X, E + S + l[0] + X - target))
    for sp in ((21, 3), (19, 5), (17, 7), (15, 9), (13, 11)):
        E, S, III = R.row(sp); E2, S2, III2 = Rs.row(sp)
        print('   two odd classes %s: III by (R3) = %d (row %+d); with os(21) = 215998: %d (row %+d)' % (sp, III, III + X - target, III2, III2 + X - target))
    # what the closed rows nearest to the number allow for X
    near = sorted((target - r[5], r[0]) for r in rows if r[6] <= target)[:8]
    print('closed rows with the least room for X: ' + '; '.join('%s up to %d' % (sp, x) for x, sp in near))
    # numbers that the Rules take from twenty-two and twenty-three elements
    print('O(22) = %d enters (22,2): III = %d; NU(23) = %d enters (22,1,1): II = %d; NP(22) = %d enters S\' of the rows (m,2,2)...: (20,2,2): %d' % (O[22], R.row((22, 2))[2], NUodd[23], R.row((22, 1, 1))[1], NP[22], R.row((20, 2, 2))[1]))
    for sp in ((20, 2, 2), (18, 4, 2), (16, 6, 2), (16, 4, 4), (14, 8, 2), (14, 6, 4), (12, 10, 2), (12, 8, 4), (12, 6, 6), (10, 10, 4), (10, 8, 6), (8, 8, 8)):
        E, S, III = R.row(sp); r4, r4old = R.S_R4(*sp)
        need_pairs = ''
        print('   %s: E = %d, S\' <= %d (R4 alone %d), III (R2) = %d; left for S\' + III at X: %d; for III at the Rules\' S\': %d' % (sp, E, S, r4old, III, target - E - X, target - E - X - S))
