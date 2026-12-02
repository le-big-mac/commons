# Referee's own table of the 61 first splits of twenty-four elements,
# written from Statement 1 of the text (the Rules) and its "Given" numbers.
# Not from the author's tables24.py nor from the planner's programs.
import sys, re
from math import comb
from fractions import Fraction as Fr

TARGET = 501954
F0 = comb(24, 12)

def base():
    g = {}
    g['b'] = dict(zip(range(1, 24), [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654,
                                      15218, 17394, 57604, 65526, 219190, 248462, 836930, 947100]))
    g['NP'] = dict(zip(range(2, 25, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]))
    g['NUodd'] = dict(zip(range(1, 24, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]))
    g['os'] = dict(zip(range(3, 22, 2), [0, 2, 8, 30, 124, 626, 4384, 15344, 57346, 248462]))
    g['os'][1] = 0
    g['L213'] = None      # filled by lemma arithmetic
    g['S19'] = 57346
    g['O1'] = 215998
    g['pair'] = {(14, 6): 14616, (12, 8): 13276, (10, 10): 14184, (12, 6): 3704, (10, 8): 3504, (8, 8): 752}
    return g

def Zf(r):
    return comb(r, r // 2) if r % 2 == 0 else 0

def M(r):
    return comb(r, r // 2)

class T:
    def __init__(self, g):
        self.g = g
    def O(self, r):
        return self.g['b'][r] - Zf(r)
    def NP(self, r):
        return self.g['NP'][r]
    def NU(self, r):
        if r % 2 == 1:
            return self.g['NUodd'][r]
        return Zf(r) + self.g['NP'][r]
    def os(self, r):
        return self.g['os'][r]
    def PP(self, a, c):
        return Fr(self.O(a) * self.O(c)) - Fr((self.O(a) - self.os(a)) * (self.O(c) - self.os(c)), 2)
    # lemma numbers, each from the text's own formula
    def L213i(self):
        return self.NU(21) + self.NP(20)
    def L213ii(self):
        return max(self.g['b'][21] + self.L213i(), 2 * self.g['O1'])
    def mC19(self):
        best = 0; arg = None
        for a in range(19, 0, -1):
            for c in range(min(a, 19 - a), -1, -1):
                d = 19 - a - c
                if d < 0 or d > c: continue
                parts = [p for p in (a, c, d) if p > 0]
                if len(parts) == 1: continue
                if parts == [17, 1, 1]: continue
                pr = 1
                for p in parts: pr *= self.g['b'][p]
                if pr > best: best, arg = pr, tuple(parts)
        return best, arg
    def L195(self):
        b19 = self.g['b'][19]; N19 = self.NU(19); S19 = self.g['S19']; m, _ = self.mC19()
        cases = {}
        cases['K311 jK<jC'] = 8 * N19
        cases['K311 jK=jC C(17,1,1)'] = 2 * N19 + 3 * 2 * comb(17, 9) + 6 * self.NP(18)
        cases['K311 jK=jC other'] = 2 * N19 + 6 * S19
        cases['K311 jK>jC'] = 2 * b19 + 6 * m
        cases['K32 jK>=jC'] = 2 * b19 + 4 * m
        cases['K32 jK<jC'] = 2 * N19 + 4 * b19
        cases['K other'] = 2 * b19
        return max(cases.values()), cases
    def L996(self):
        return min(self.NU(15) * M(9), self.NU(15) * M(9)) + self.NP(18) * 2 ** 6

    def row(self, split):
        """returns dict with E, II, III (Rules), III2/II2 (with lemma) and name of rule"""
        p = list(split)
        NP24 = self.NP(24)
        r = dict(E=0, II=0, III=0, N=NP24, rule='', lemma='', II2=None, III2=None)
        if len(p) == 1:
            r['rule'] = 'R1'
        elif len(p) == 2:
            a, c = p
            if c == 1:
                r['rule'] = 'R1'
            elif a % 2 == 0:
                r['rule'] = 'R1+R2'
                r['III'] = (Zf(a) + self.O(a)) * (Zf(c) + self.O(c)) - Zf(a) * Zf(c)
            else:
                r['rule'] = 'R1+R3'
                r['III'] = self.PP(a, c)
                if (a, c) == (21, 3):
                    r['III2'] = self.L213ii(); r['lemma'] = 'L213'
                if (a, c) == (19, 5):
                    r['III2'] = self.L195()[0]; r['lemma'] = 'L195'
        else:
            a, c, d = p
            odd = [q for q in p if q % 2 == 1]
            if not odd:
                r['rule'] = 'R4+R2'
                x, y, z = p
                E = 0
                for s in range(-24, 25):
                    if s == 0: continue
                    ok = all((q + s) % 2 == 0 and abs(s) <= q for q in p)
                    if ok:
                        E += comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
                r['E'] = E
                def t(i):
                    X = p[i]; Y, Z_ = [p[j] for j in range(3) if j != i]
                    return Fr(self.NP(X + Y) * self.NP(X + Z_), 2)
                def u(i):
                    X = p[i]; Y, Z_ = [p[j] for j in range(3) if j != i]
                    return min(t(i), self.NP(X + Y) * M(Z_), self.NP(X + Z_) * M(Y))
                ts = [t(i) for i in range(3)]; us = [u(i) for i in range(3)]
                c1 = sum(ts)
                c2 = sum(us) + min(ts)
                c3 = min(ts[i] + sum(us[j] for j in range(3) if j != i) for i in range(3))
                r['II'] = min(c1, c2, c3)
                r['II_parts'] = (c1, c2, c3)
                pr = 1; pz = 1
                for q in p:
                    pr *= (Zf(q) + self.O(q)); pz *= Zf(q)
                r['III'] = pr - pz
                key = None
                if p[2] == 4 and (p[0], p[1]) in self.g['pair']:
                    r['III2'] = 6 * self.g['pair'][(p[0], p[1])]; r['lemma'] = 'pair*6'
                if tuple(p) == (12, 6, 6):
                    r['III2'] = self.g['pair'][(12, 6)] * self.g['b'][6] + Zf(12) * Zf(6) * self.O(6); r['lemma'] = 'C:P126'
                if tuple(p) == (10, 8, 6):
                    r['III2'] = self.g['pair'][(10, 8)] * self.g['b'][6] + Zf(10) * Zf(8) * self.O(6); r['lemma'] = 'C:P108'
                if tuple(p) == (8, 8, 8):
                    r['III2'] = self.g['pair'][(8, 8)] * self.g['b'][8] + Zf(8) * Zf(8) * self.O(8); r['lemma'] = "C:P88'"
            elif d == 1:
                r['rule'] = 'R5'
                r['II'] = Fr(2 * self.NU(a + 1) * self.NU(c + 1), 4)
            else:
                r['rule'] = 'R6'
                x = [q for q in p if q % 2 == 0][0]
                y, z = odd
                best = None
                for (yy, zz) in ((y, z), (z, y)):
                    v = self.NU(x + yy) * min(Fr(self.NU(x + zz), 2), M(zz) + Fr(self.NP(yy + zz), 2), 2 ** zz)
                    best = v if best is None else min(best, v)
                r['II'] = best
                r['III'] = Zf(x) * self.PP(y, z) + self.O(x) * self.O(y) * self.O(z)
                r['R6pp'] = min(self.NU(x + y) * M(z), self.NU(x + z) * M(y)) + self.NP(y + z) * 2 ** x
                if tuple(p) == (9, 9, 6):
                    r['II2'] = self.L996(); r['lemma'] = 'L996'
        r['row1'] = r['E'] + r['II'] + r['III'] + r['N']
        II = r['II2'] if r['II2'] is not None else r['II']
        III = r['III2'] if r['III2'] is not None else r['III']
        r['row'] = r['E'] + II + III + r['N']
        return r

def splits():
    out = [(24,)]
    for a in range(23, 11, -1):
        out.append((a, 24 - a))
    for a in range(22, 7, -1):
        for c in range(min(a, 24 - a - 1), 0, -1):
            d = 24 - a - c
            if d < 1 or d > c: continue
            out.append((a, c, d))
    return out

def nm(s):
    return '(' + ','.join(str(q) for q in s) + ')'

def fmt(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else str(float(v))

def table(g):
    t = T(g)
    rows = {}
    for s in splits():
        rows[s] = t.row(s)
    return rows

def main():
    g = base()
    t = T(g)
    S = splits()
    print('number of partitions of 24 into at most three parts:', len(S), '; distinct:', len(set(S)))
    # each falls under exactly one rule
    cnt = {}
    rows = table(g)
    for s in S:
        cnt[rows[s]['rule']] = cnt.get(rows[s]['rule'], 0) + 1
    print('rules used:', cnt)
    print('L213 (i):', t.L213i(), ' (ii): max(', g['b'][21] + t.L213i(), ',', 2 * g['O1'], ') =', t.L213ii())
    print('L195:', t.L195(), ' m(C):', t.mC19())
    print('L996:', t.L996(), ' needed:', TARGET - g['NP'][24] - rows[(9, 9, 6)]['III'])
    print('PP(21,3) with os(21)=215998:', g['b'][21] * 2 - Fr((g['b'][21] - 215998) * (2 - 0), 2))
    print()
    print('| split | rule | E | II | III | N | row(Rules) | with lemma: II | III | row | row+F0 | state | room |')
    nclosed = 0; nclosed_rules = 0
    for s in S:
        r = rows[s]
        st = 'closed' if r['row'] <= TARGET else 'OPEN'
        if r['row'] <= TARGET: nclosed += 1
        if r['row1'] <= TARGET: nclosed_rules += 1
        print('|', nm(s), '|', r['rule'], '|', fmt(r['E']), '|', fmt(r['II']), '|', fmt(r['III']), '|', r['N'], '|', fmt(r['row1']), '|',
              fmt(r['II2']) if r['II2'] is not None else '', '|', fmt(r['III2']) if r['III2'] is not None else '', '|', fmt(r['row']), '|',
              fmt(r['row'] + F0), '|', st, '|', fmt(TARGET - r['row']), '|', r['lemma'])
    print('closed with the lemmas:', nclosed, 'of', len(S), '; closed by the Rules alone:', nclosed_rules)
    # compare with the text's table
    txt = open(sys.argv[1], encoding='utf-8').read().split('\n')
    found = {}
    for line in txt:
        m = re.match(r'^\| \(([0-9,]+)\) \|(.*)\|$', line)
        if not m: continue
        s = tuple(int(q) for q in m.group(1).split(','))
        if sum(s) != 24: continue
        if s in found:
            print('SECOND table line for', s); continue
        found[s] = [c.strip() for c in m.group(2).split('|')]
    print('rows of the text\'s table read:', len(found), '; splits of mine missing there:', [s for s in S if s not in found], '; there and not mine:', [s for s in found if s not in rows])
    ndiff = 0
    def two(cell):
        cell = cell.replace('†', '').strip()
        q = [c.strip() for c in cell.split(';')]
        return [int(c) for c in q]
    for s in S:
        if s not in found: continue
        c = found[s]; r = rows[s]
        E = int(c[0]); II = two(c[1]); III = two(c[2]); N = int(c[3]); row = two(c[4]); tot = int(c[5]); last = c[6]
        mine_II = [r['II']] + ([r['II2']] if r['II2'] is not None else [])
        mine_III = [r['III']] + ([r['III2']] if r['III2'] is not None else [])
        mine_row = [r['row1']] + ([r['row']] if r['row'] != r['row1'] or r['lemma'] else [])
        d = []
        if E != r['E']: d.append(('E', E, r['E']))
        if II != mine_II: d.append(('II', II, mine_II))
        if III != mine_III: d.append(('III', III, mine_III))
        if N != r['N']: d.append(('N', N, r['N']))
        if row != mine_row: d.append(('row', row, mine_row))
        if tot != r['row'] + F0: d.append(('row+F0', tot, r['row'] + F0))
        room = TARGET - r['row']
        if room >= 0:
            exp = 'closed (%d to spare)' % room
            if not last.startswith(exp): d.append(('last', last, exp))
        else:
            exp = '**open** (%d above)' % (-room)
            if not last.startswith(exp): d.append(('last', last, exp))
        if d:
            ndiff += 1
            print('DIFFERS', nm(s), d)
    print('rows of the text\'s table that differ from mine in any column:', ndiff)

if __name__ == '__main__':
    main()
