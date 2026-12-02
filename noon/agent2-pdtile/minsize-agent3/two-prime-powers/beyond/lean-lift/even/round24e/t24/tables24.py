"""T24: the table of the 61 first splits of twenty-four elements by the Rules (R0) to (R6) with (R4'), the case lists of
Lemmas L213, L195, the rule (R6'') of Lemma L996, and the row (18,4,2).  Arithmetic on numbers of the texts named in
the text's "Given"; nothing here is a proof.  My own writing of the Rules; held (asserted) against T22's printed table
for twenty-two (the 52 first numbers, read from T22's final text) and against the planner's table24.out for twenty-four.
usage: tables24.py"""
from math import comb
import re
TARGET = 501954
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def M(r): return comb(r, r // 2)
b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654,
     16: 15218, 17: 17394, 18: 57604, 19: 65526, 20: 219190, 21: 248462, 22: 836930, 23: 947100}
O = {r: b[r] - Z(r) for r in b}
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544, 20: 2178, 22: 8206, 24: 30928}
NUo = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1202, 17: 4448, 19: 16668, 21: 62838, 23: 240278}
OS22 = {1: 0, 3: 0, 5: 2, 7: 8, 9: 30, 11: 124, 13: 626, 15: 4384, 17: 17394, 19: 65526}
OS24 = dict(OS22); OS24.update({17: 15344, 19: 57346, 21: 248462})        # T22's Remark OS; os(21) trivial (it enters no closed row)
def splits(m):
    out = [(m,)] + [(a, m - a) for a in range(m - 1, 0, -1) if a >= m - a]
    for a in range(m - 2, 0, -1):
        for c in range(min(a, m - a - 1), 0, -1):
            if c >= m - a - c >= 1: out.append((a, c, m - a - c))
    return out
def Eq(x, y, z):
    return sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-min(x, y, z), min(x, y, z) + 1)
               if s != 0 and (x + s) % 2 == 0 and (y + s) % 2 == 0 and (z + s) % 2 == 0)
class Rules:
    def __init__(self, np_, os_, nu15=1202):
        self.NP = np_; self.os = os_; self.NUo = dict(NUo); self.NUo[15] = nu15
    def NU(self, r): return self.NUo[r] if r % 2 else Z(r) + self.NP[r]
    def PP(self, a, c): return O[a] * O[c] - (O[a] - self.os[a]) * (O[c] - self.os[c]) // 2
    def R4(self, x, y, z):
        N = self.NP
        t = lambda a, c, d: -(-(N[a + c] * N[a + d]) // 2)          # halves are not rounded down (after the first referee's R2 (c)): the Rules as they are written
        u = lambda a, c, d: min(t(a, c, d), N[a + c] * M(d), N[a + d] * M(c))
        tX, tY, tZ = t(x, y, z), t(y, x, z), t(z, x, y); uX, uY, uZ = u(x, y, z), u(y, x, z), u(z, x, y)
        r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ)); r4p = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
        return min(r4, r4p), r4
    def R6(self, x, y, z):
        one = lambda y, z: self.NU(x + y) * min(self.NU(x + z) / 2, M(z) + self.NP[y + z] / 2, 2 ** z)
        return int(-(-min(one(y, z), one(z, y)) // 1))
    def R6pp(self, x, y, z):
        """Lemma L996 (R6''): |II| <= min(NU(x+y) M(z), NU(x+z) M(y)) + NP(y+z) 2^x"""
        return min(self.NU(x + y) * M(z), self.NU(x + z) * M(y)) + self.NP[y + z] * 2 ** x
    def row(self, sp):
        """(E, II other, III, rule) by the Rules alone"""
        if len(sp) == 1 or sp[1:] == (1,): return (0, 0, 0, 'R1')
        if len(sp) == 2:
            a, c = sp
            if a % 2 == 0: return (0, 0, (Z(a) + O[a]) * (Z(c) + O[c]) - Z(a) * Z(c), 'R1, R2')
            return (0, 0, self.PP(a, c), 'R1, R3')
        a, c, d = sp
        if d == 1: return (0, (self.NU(a + 1) * self.NU(c + 1) + 1) // 2, 0, 'R5')
        if all(r % 2 == 0 for r in sp):
            III = 1
            for r in sp: III *= Z(r) + O[r]
            return (Eq(a, c, d), self.R4(a, c, d)[0], III - Z(a) * Z(c) * Z(d), 'R4, R2')
        x = [r for r in sp if r % 2 == 0][0]; y, z = [r for r in sp if r % 2]
        return (0, self.R6(x, y, z), Z(x) * self.PP(y, z) + O[x] * O[y] * O[z], 'R6')
# the case lists
def L213():
    i = 62838 + 2178
    return i, max(b[21] + i, 2 * 215998), b[21] + i, 2 * 215998
def L195(nn=False):
    """the case list of Lemma L195: T22's L175 with nineteen for seventeen; nn: without the pairs 'N with N' (T22's Remark NN)"""
    NC, BC, OC = 16668, 65526, 57346
    mC = max((b[a] * b[19 - a], (a, 19 - a)) for a in range(10, 19))            # two classes
    for sp in splits(19):
        if len(sp) == 3 and sp != (17, 1, 1): mC = max(mC, (b[sp[0]] * b[sp[1]] * b[sp[2]], sp))
    m = mC[0]; s3 = 2 * comb(17, 9); oth = 544
    cs = {}
    cs['K (3,1,1), j_K < j_C'] = (6 if nn else 8) * NC
    cs['K (3,1,1), j_K = j_C, C (17,1,1)'] = (0 if nn else 2 * NC) + 3 * s3 + 6 * oth
    cs['K (3,1,1), j_K = j_C'] = (0 if nn else 2 * NC) + 6 * OC
    cs['K (3,1,1), j_K > j_C'] = 2 * BC + 6 * m
    cs['K (3,2), j_K >= j_C'] = 2 * BC + 4 * m
    cs['K (3,2), j_K < j_C'] = (0 if nn else 2 * NC) + 4 * BC
    cs['K another 3-split'] = 2 * BC
    return max(cs.values()), cs, mC
PAIR = {(14, 6): (14616, "T22's Lemma P146"), (12, 8): (13276, "T22's Lemma P128"), (10, 10): (14184, "T22's Lemma P1010"),
        (12, 6): (3704, "T20's Lemma P126"), (10, 8): (3504, "T20's Lemma P108"), (8, 8): (752, "T20's Lemma P88'"), (10, 6): (928, "T20's Lemma P106'")}
def III_lemma(sp):
    best = None
    for i in range(3):
        k = sp[i]; rest = tuple(sorted((sp[j] for j in range(3) if j != i), reverse=True))
        if rest not in PAIR: continue
        p, why = PAIR[rest]
        val = b[k] * p if k in (2, 4) else p * b[k] + Z(rest[0]) * Z(rest[1]) * O[k]
        if best is None or val < best[0]: best = (val, why)
    return best
OWN = {(20, 2, 2): 'the main row: round24d', (16, 4, 4): 'R1644', (14, 6, 4): 'R1464', (12, 8, 4): 'R1284', (10, 10, 4): 'R10104', (12, 6, 6): 'R1266', (10, 8, 6): 'R1086', (8, 8, 8): 'R888',
       (16, 6, 2): 'P24 (P166)', (14, 8, 2): 'P24 (P148)', (12, 10, 2): 'P24 (P1210)'}
def rows24(nu15=1202):
    """the rows of Theorem A24: (sp, E, II, III by the Rules, III taken, N', row by the Rules, row, how)"""
    R = Rules(NP, OS24, nu15); out = []
    for sp in splits(24):
        E, S, III, rule = R.row(sp); S2, III2, how = S, III, ''
        if sp == (21, 3): III2 = L213()[1]; how = 'Lemma L213'
        elif sp == (19, 5): III2 = L195()[0]; how = 'Lemma L195'
        elif sp == (9, 9, 6): S2 = R.R6pp(6, 9, 9); how = 'Lemma L996'
        elif len(sp) == 3 and all(r % 2 == 0 for r in sp):
            l = III_lemma(sp)
            if l and l[0] < III: III2, how = l
        out.append((sp, E, S, S2, III, III2, NP[24], E + S + III + NP[24], E + S2 + III2 + NP[24], how, rule))
    return out
if __name__ == '__main__':
    # (1) twenty-two: the first numbers of T22's printed table, read from T22's final text
    txt = open('/home/agent3/lean/lift-check/even/round22/t22/result.final.md').read()
    printed = {}
    for mm in re.finditer(r'^\| \(([0-9,]+)\) \| (\d+) \| (\d+) \| (\d+)(?:; \d+ †)? \| 8206 \| (\d+)', txt, re.M):
        printed[tuple(int(x) for x in mm.group(1).split(','))] = tuple(int(mm.group(i)) for i in (2, 3, 4, 5))
    NP22 = dict(NP); R22 = Rules(NP22, OS22); bad = 0
    for sp in splits(22):
        E, S, III, _ = R22.row(sp)
        if (E, S, III, E + S + III + 8206) != printed[sp]: bad += 1; print('DIFFERS', sp, (E, S, III), printed[sp])
    print('(1) twenty-two: %d first splits; rows of T22\'s printed table read: %d; rows in which (E, II other, III by the Rules, row) differ from mine: %d' % (len(splits(22)), len(printed), bad))
    assert len(printed) == 52 == len(splits(22)) and bad == 0
    # (2) twenty-four against the planner's table24.out
    pl = {}
    for line in open('/home/agent3/lean/lift-check/even/round24/plan/table24.out'):
        mm = re.match(r'^\| \(([0-9,]+)\) \| (\d+) \| (\d+) \| (\d+) \|', line)
        if mm: pl[tuple(int(x) for x in mm.group(1).strip(',').split(','))] = tuple(int(mm.group(i)) for i in (2, 3, 4))
    rows = rows24(); bad = 0
    for sp, E, S, S2, III, III2, X, r0, r1, how, rule in rows:
        if (E, S, III) != pl[sp]: bad += 1; print('DIFFERS from the planner', sp, (E, S, III), pl[sp])
    print('(2) twenty-four: %d first splits; rows of the planner\'s table24.out read: %d; rows in which (E, II other, III by the Rules) differ from mine: %d' % (len(rows), len(pl), bad))
    assert len(pl) == 61 == len(rows) and bad == 0
    # (3) the lemmas
    i, ii, a1, a2 = L213(); print('(3) L213: (i) %d; (ii) max(%d, %d) = %d; row (21,3): %d (%d to spare); by (R3) with os(21) <= max(%d, 215998) = 215998: PP(21,3) = %d' % (i, a1, a2, ii, ii + NP[24], TARGET - ii - NP[24], i, O[21] * 2 - (O[21] - 215998) * 2 // 2))
    assert i == 65016 and ii == 431996
    v, cs, mC = L195(); print('    L195: m(C) <= %d at %s; cases: %s; the largest %d; row (19,5): %d (%d to spare)' % (mC[0], mC[1], '; '.join('%s: %d' % kv for kv in cs.items()), v, v + NP[24], TARGET - v - NP[24]))
    assert v == 377412 and mC[0] == 34788
    vn, csn, _ = L195(nn=True); print('    L195 without the pairs "N with N" (T22\'s Remark NN one size up): cases: %s; the largest %d; row %d' % ('; '.join('%s: %d' % kv for kv in csn.items()), vn, vn + NP[24]))
    R = Rules(NP, OS24)
    print('    L996: (R6) %d = 1202*398; (R6\'\') 1202*126 + 544*64 = %d; needed %d; III = %d; row (9,9,6): %d (%d to spare); with 1204 for 1202: %d' % (R.R6(6, 9, 9), R.R6pp(6, 9, 9), TARGET - NP[24] - R.row((9, 9, 6))[2], R.row((9, 9, 6))[2], R.R6pp(6, 9, 9) + R.row((9, 9, 6))[2] + NP[24], TARGET - (R.R6pp(6, 9, 9) + R.row((9, 9, 6))[2] + NP[24]), Rules(NP, OS24, 1204).R6pp(6, 9, 9)))
    assert R.R6pp(6, 9, 9) == 186268
    print('    (R6\'\') against (R6) in the rows of one even and two odd classes (x; y, z):')
    for sp in splits(24):
        if len(sp) == 3 and sp[2] > 1 and not all(r % 2 == 0 for r in sp):
            x = [r for r in sp if r % 2 == 0][0]; y, z = [r for r in sp if r % 2]
            print('       %s: (R6) %d, (R6\'\') %d, the smaller %d' % (str(sp).replace(' ', '').replace(',)', ')'), R.R6(x, y, z), R.R6pp(x, y, z), min(R.R6(x, y, z), R.R6pp(x, y, z))))
    # (4) the table
    print('(4) Theorem A24.  | 3-split | equal sums | II other | III | N\' | row | row + 2704156 | |')
    ncl = nrules = 0; openrows = []; closedrows = []
    for sp, E, S, S2, III, III2, X, r0, r1, how, rule in rows:
        f = lambda a, c: ('%d' % a) if a == c else ('%d; %d †' % (a, c))
        st = ('closed (%d to spare)' % (TARGET - r1)) if r1 <= TARGET else ('**open** (%d above)' % (r1 - TARGET))
        if how: st += '; † ' + how
        if sp in OWN and r1 > TARGET: st += '; ' + OWN[sp]
        print('| %s | %d | %s | %s | %d | %s | %d | %s |' % (str(sp).replace(' ', '').replace(',)', ')'), E, f(S, S2), f(III, III2), X, f(r0, r1), r1 + Z(24), st))
        ncl += r1 <= TARGET; nrules += r0 <= TARGET
        (closedrows if r1 <= TARGET else openrows).append((r1, sp, r0))
    print('%d rows; closed by the Rules alone: %d; closed with the lemmas: %d; open: %d' % (len(rows), nrules, ncl, len(rows) - ncl))
    print('closed only by a lemma of this text: ' + ', '.join(str(sp).replace(' ', '').replace(',)', ')') for r1, sp, r0 in closedrows if r0 > TARGET))
    print('closed rows nearest to %d: ' % TARGET + '; '.join('%s %d (%d to spare)' % (str(sp).replace(' ', '').replace(',)', ')'), r1, TARGET - r1) for r1, sp, r0 in sorted(closedrows, reverse=True)[:8]))
    print('open rows: ' + '; '.join('%s %d (+%d)' % (str(sp).replace(' ', '').replace(',)', ')'), r1, r1 - TARGET) for r1, sp, r0 in sorted(openrows, reverse=True)))
    print('the largest row: %d; so every multiset of twenty-four elements has at most %d bad signings' % (max(r[8] for r in rows), max(r[8] for r in rows) + Z(24)))
    assert ncl == 50 and nrules == 47
    # (5) sensitivities
    Rt = Rules(NP, {**OS24, 17: 17394, 19: 65526})
    print('(5) with the trivial os(17), os(19): (17,7) %d; (19,5) by (R3) %d; (21,3) by (R3) with os(21) = 215998: %d' % (Rt.row((17, 7))[2] + NP[24], Rt.row((19, 5))[2] + NP[24], Rules(NP, {**OS24, 21: 215998}).row((21, 3))[2] + NP[24]))
    print('    (17,7) with os(17) = 15344: %d (%d to spare); (15,9): %d' % (R.row((17, 7))[2] + NP[24], TARGET - R.row((17, 7))[2] - NP[24], R.row((15, 9))[2] + NP[24]))
    E, S, III, _ = R.row((18, 4, 2))
    print('    (18,4,2): %d + %d + %d + %d = %d (%d to spare); with 12*8468 = %d for III outside N\'(B): %d (%d to spare); S\' with congruent elements in the class of two: 4*2178 + 2*1088 = %d, the row then %d and %d' % (E, S, III, NP[24], E + S + III + NP[24], TARGET - (E + S + III + NP[24]), 12 * 8468, E + S + 12 * 8468 + NP[24], TARGET - (E + S + 12 * 8468 + NP[24]), 4 * 2178 + 2 * 1088, E + 10888 + III + NP[24], E + 10888 + 12 * 8468 + NP[24]))
    assert E == 2 * comb(18, 10) * 4 == 350064 and S == 2178 * 6 and III == 12 * 8984
