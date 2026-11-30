# Referee's recomputation of the 37 rows of Theorem A18 from the Rules (R0)-(R6) as the TEXT states them,
# with the numbers O, NP, NU, os derived here from the sources' values (beta(r) as fractions; the quoted lemmas).
from fractions import Fraction as Fr
from math import comb
import re, sys

beta = {2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32), 8: Fr(39, 128),
        9: Fr(3, 16), 10: Fr(73, 256), 11: Fr(43, 256), 12: Fr(539, 2048), 13: Fr(315, 2048),
        14: Fr(2023, 8192), 15: Fr(2327, 16384), 16: Fr(7609, 32768), 17: Fr(8697, 65536)}


def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def M(r):
    return comb(r, r // 2)


O = {1: 0}
for r, b in beta.items():
    x = b * 2 ** r - Z(r)
    assert x.denominator == 1
    O[r] = int(x)
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136}
NUodd = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1202, 17: 4448}
os_ = {1: 0, 3: 0, 5: 2, 7: 8, 9: 30, 11: 124, 13: 626, 15: 4384}
NSTAR = 544


def NU(r):
    return NUodd[r] if r % 2 else Z(r) + NP[r]


def PP(a, b):
    return Fr(O[a] * O[b]) - Fr((O[a] - os_[a]) * (O[b] - os_[b]), 2)


def row(sp, p86=224, use_lemmas=True):
    """returns (E, IIother, III, Nprime, total)"""
    sp = tuple(sp)
    if len(sp) == 1 or sp == (17, 1):
        return (0, 0, 0, NSTAR)
    if len(sp) == 2:
        a, b = sp
        if a % 2 == 0:
            III = (Z(a) + O[a]) * (Z(b) + O[b]) - Z(a) * Z(b)
        else:
            III = PP(a, b)
        return (0, 0, III, NSTAR)
    a, b, c = sp
    if c == 1:
        II = Fr(2) * Fr(NU(a + 1), 2) * Fr(NU(b + 1), 2)
        return (0, II, 0, NSTAR)
    if all(x % 2 == 0 for x in sp):
        E = sum(comb(a, (a + s) // 2) * comb(b, (b + s) // 2) * comb(c, (c + s) // 2)
                for s in range(-c, c + 1, 2) if s != 0)
        ts = []; us = []
        for i in range(3):
            x = sp[i]; y, z = [sp[j] for j in range(3) if j != i]
            t = Fr(NP[x + y] * NP[x + z], 2)
            u = min(t, NP[x + y] * M(z), NP[x + z] * M(y))
            ts.append(t); us.append(u)
        S = min(sum(ts), sum(us) + min(ts))
        III = 1
        for x in sp:
            III *= Z(x) + O[x]
        III -= Z(a) * Z(b) * Z(c)
        if use_lemmas and sp == (8, 6, 4):
            III = Z(4) * p86
        if use_lemmas and sp == (6, 6, 6):
            III = 1248
        return (E, S, III, NSTAR)
    # one even class X, two odd classes Y, Z >= 3
    x = [t for t in sp if t % 2 == 0][0]
    y, z = [t for t in sp if t % 2 == 1]
    best = None
    for (yy, zz) in ((y, z), (z, y)):
        val = NU(x + yy) * min(Fr(NU(x + zz), 2), M(zz) + Fr(NP[yy + zz], 2), 2 ** zz)
        best = val if best is None else min(best, val)
    III = Z(x) * PP(y, z) + O[x] * O[y] * O[z]
    return (0, best, III, NSTAR)


def splits18():
    out = [(18,)]
    out += [(a, 18 - a) for a in range(17, 8, -1)]
    out += [(a, b, 18 - a - b) for a in range(16, 5, -1) for b in range(a, 0, -1) if 0 < 18 - a - b <= b]
    return out


if __name__ == '__main__':
    print('O =', [O[r] for r in range(1, 18)])
    sps = splits18()
    assert len(sps) == 37
    mine = {}
    for sp in sps:
        E, S, III, Np = row(sp)
        tot = E + S + III + Np
        if sp == (6, 6, 6):
            tot = 7184 + 1248 + 552
        assert all(Fr(v).denominator == 1 for v in (E, S, III, Np))
        mine[sp] = (int(E), int(S), int(III), int(Np), int(tot))
    # the text's table
    text = {}
    for line in open(sys.argv[1], encoding='utf-8'):
        m = re.match(r'^\| \(([0-9,]+)\) \| (\d+) \| (\d+)[ ‡]* \| (\d+) \| (\d+)[ ‡]* \| \**(\d+)\**[ ‡]* \| \**(\d+)\** \|', line)
        if m:
            sp = tuple(int(t) for t in m.group(1).split(','))
            if sum(sp) == 18 and sp not in text:
                text[sp] = tuple(int(m.group(i)) for i in range(2, 8))
    print('rows parsed from the text:', len(text))
    diff = 0
    for sp in sps:
        t = text.get(sp)
        ok = t is not None and t[:5] == mine[sp] and t[5] == mine[sp][4] + 48620
        if not ok:
            diff += 1
        print(sp, mine[sp], 'text', t, 'SAME' if ok else 'DIFFERENT')
    print('rows that differ from the text:', diff)
    closed = [sp for sp in sps if mine[sp][4] <= 8984]
    openr = sorted(((mine[sp][4], sp) for sp in sps if mine[sp][4] > 8984), reverse=True)
    print('closed:', len(closed), 'open:', openr)
    print('largest row', max(v[4] for v in mine.values()), '+ 48620 =', max(v[4] for v in mine.values()) + 48620,
          ' as a share:', Fr(max(v[4] for v in mine.values()) + 48620, 2 ** 18), ' old end:', Fr(89204, 2 ** 18), ' lower:', Fr(57604, 2 ** 18))
    print('closed rows by room:', sorted(((8984 - mine[sp][4], sp, mine[sp][4]) for sp in closed))[:6])
    # variants
    print('(8,6,4) with 208 pairs:', sum(row((8, 6, 4), p86=208)))
    print('(8,6,4), (6,6,6) by (R2) alone:', row((8, 6, 4), use_lemmas=False), row((6, 6, 6), use_lemmas=False))
    for o15 in (4384, 4158, 1236):
        os_[15] = o15
        print('os(15) =', o15, ': PP(15,3) =', PP(15, 3), ' row (15,3) =', PP(15, 3) + NSTAR)
    os_[15] = 4384
    for o13 in (626, 594):
        os_[13] = o13
        print('os(13) =', o13, ': rows (13,5), (13,3,2):', sum(row((13, 5))), sum(row((13, 3, 2))))
    os_[13] = 626
