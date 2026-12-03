# A table of first splits written from R's Statements 1, 2, 4 and Remark O7 (read in R's final text), for the third look at T26.
# Not the author's program, not a referee's. Exact integers.
import re, sys
from math import comb, isqrt
D = '/home/agent3/lean/lift-check/even/below/t26/'
TXT = open(D + 'result.final.md', encoding='utf-8').read()

def lst(pat, n):
    m = re.findall(pat, TXT)
    assert len(m) == 1, (pat, len(m))
    v = [int(x) for x in m[0].split(',')]
    assert len(v) == n, (pat, len(v))
    return v
gb = lst(r'\*\*b\(r\)\*\* = ([\d, ]+) for r = 1, …, 23', 23)
gnp = lst(r'\*\*NP\(r\)\*\* = ([\d, ]+) for r = 2, 4, …, 24', 12)
gnu = lst(r'\*\*NU\(r\)\*\* = ([\d, ]+) for r = 1, 3, …, 23', 12)
gos = lst(r'\*\*os\(r\)\*\* = ([\d, ]+) for r = 3, 5, …, 15', 7)
gu = lst(r'> U\(m\) for m = 5, 7, …, 39 \(`psi3_r\.py`, exact fractions\): ([\d, ]+) \(from', 18)
GB = {r + 1: gb[r] for r in range(23)}
GNP = {2 * i + 2: gnp[i] for i in range(12)}
GNU = {2 * i + 1: gnu[i] for i in range(12)}
GOS = {2 * i + 3: gos[i] for i in range(7)}
GOS[17] = 15344; GOS[19] = 57346; GOS[21] = 248462   # T24's list as quoted in the text (used only in named variants)
for s in ('os(17) = 15344', 'os(19) = 57346', 'os(21) = 248462'):
    assert s in TXT
U = {2 * i + 5: gu[i] for i in range(18)}
def JNP(m): return 2 * ((46355 * 2 ** (m - 1)) // 10 ** 7)
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def M(r): return comb(r, r // 2)

def splits(m):
    out = [(m,)]
    for c in range(1, m // 2 + 1):
        out.append((m - c, c))
    for z in range(1, m // 3 + 1):
        for y in range(z, (m - z) // 2 + 1):
            x = m - y - z
            if x >= y: out.append((x, y, z))
    return out

class Tab:
    def __init__(self, start, b24=None, opt=None, npover=None, osgiven=None):
        # start: the first size that the table forms itself; below it b of the "Given" (and b24 for (II)).
        self.o = dict(R6pp=True, D=True, R4p=True, O7=True)
        if opt: self.o.update(opt)
        self.b = {}; self.os = {}; self.NP = {}; self.NUo = {}
        self.rows = {}; self.osrows = {}; self.at = {}; self.osat = {}
        for r in range(2, 25, 2): self.NP[r] = GNP[r]
        for r in range(26, 44, 2): self.NP[r] = JNP(r)
        if npover: self.NP.update(npover)
        for r in range(1, 24, 2): self.NUo[r] = GNU[r]
        for r in range(25, 40, 2): self.NUo[r] = U[r]
        for r in range(1, start): self.b[r] = GB[r] if r <= 23 else b24
        for r in range(3, 14, 2): self.os[r] = GOS[r]
        if osgiven: self.os.update(osgiven)
        self.start = start
        for r in range(15, 39):
            if r % 2:
                bb, at, oo, oat = self.odd(r)
                if r >= start: self.b[r] = bb; self.at[r] = at
                if r not in self.os: self.os[r] = oo; self.osat[r] = oat
            elif r >= start:
                x, at = self.even(r)
                self.b[r] = Z(r) + x; self.at[r] = at
    def NU(self, r): return self.NUo[r] if r % 2 else Z(r) + self.NP[r]
    def P(self, r): return self.NU(r) if r % 2 else self.NP[r]
    def O(self, r): return self.b[r] - Z(r)
    def osm(self, r): return min(self.os[r], self.b[r])
    def PP(self, a, c):
        Oa, Oc = self.b[a], self.b[c]
        return (2 * Oa * Oc - (Oa - self.osm(a)) * (Oc - self.osm(c))) // 2
    def Sp(self, x, y, z):
        P = self.P
        pxy, pxz, pyz = P(x + y), P(x + z), P(y + z)
        tX, tY, tZ = pxy * pxz // 2, pxy * pyz // 2, pxz * pyz // 2
        uX = min(tX, pxy * M(z), pxz * M(y)); uY = min(tY, pxy * M(z), pyz * M(x)); uZ = min(tZ, pxz * M(y), pyz * M(x))
        c = [tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ)]
        if self.o['R4p']: c += [tX + uY + uZ, tY + uX + uZ, tZ + uX + uY]
        if self.o['D']: c.append(uX + uY + uZ + min(pxy * 2 ** z, pxz * 2 ** y, pyz * 2 ** x))
        return min(c)
    def E(self, x, y, z, lo):
        tot = 0
        for s in range(-min(x, y, z), min(x, y, z) + 1):
            if (s - x) % 2 or abs(s) < lo: continue
            tot += comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
        return tot
    def II6(self, x, y, z):
        # X the class of the other parity, Y and Z the two alike
        NU, NP = self.NU, self.NP
        r6 = min(NU(x + y) * min(NU(x + z) // 2, M(z) + NP[y + z] // 2, 2 ** z),
                 NU(x + z) * min(NU(x + y) // 2, M(y) + NP[y + z] // 2, 2 ** y))
        if self.o['R6pp']:
            r6 = min(r6, min(NU(x + y) * M(z), NU(x + z) * M(y)) + NP[y + z] * 2 ** x)
        return r6
    def R5(self, a, c): return 2 * (self.NU(a + 1) // 2) * (self.NU(c + 1) // 2)
    def even(self, m):
        best = (-1, None); rows = {}
        b, NP = self.b, self.NP
        for sp in splits(m):
            if len(sp) == 1 or sp[-1] == 1 and len(sp) == 2: v = NP[m]
            elif len(sp) == 2:
                a, c = sp
                v = NP[m] + (b[a] * b[c] - Z(a) * Z(c) if a % 2 == 0 else self.PP(a, c))
            else:
                x, y, z = sp
                if z == 1: v = NP[m] + self.R5(x, y)
                elif x % 2 == 0 and y % 2 == 0 and z % 2 == 0:
                    v = NP[m] + self.E(x, y, z, 2) + self.Sp(x, y, z) + b[x] * b[y] * b[z] - Z(x) * Z(y) * Z(z)
                else:
                    ev = [t for t in sp if t % 2 == 0]; od = [t for t in sp if t % 2]
                    assert len(ev) == 1 and len(od) == 2
                    e, (p, q) = ev[0], od
                    v = NP[m] + self.II6(e, p, q) + Z(e) * self.PP(p, q) + self.O(e) * b[p] * b[q]
            rows[sp] = v
            if v > best[0]: best = (v, sp)
        self.rows[m] = rows
        return best
    def odd(self, m):
        b, NP = self.b, self.NP; NUm = self.NU(m)
        rows = {}; osr = {}
        for sp in splits(m):
            if len(sp) == 1 or len(sp) == 2 and sp[1] == 1: v = w = NUm
            elif len(sp) == 2:
                a, c = sp
                v = w = NUm + b[a] * b[c]
                if self.o['O7'] and c in (2, 4): w = NUm + b[c] * self.osm(a)
            else:
                x, y, z = sp
                if x % 2 and y % 2 and z % 2:
                    s = self.Sp(x, y, z); III = b[x] * b[y] * b[z]
                    v = NUm + self.E(x, y, z, 1) + s + III
                    w = NUm + self.E(x, y, z, 3) + s + III
                    if z == 1:
                        r5 = self.R5(x, y)
                        v = min(v, NUm + r5)
                        w = NUm + min(s, r5 - 2 * comb(x, (x + 1) // 2) * comb(y, (y + 1) // 2))
                else:
                    od = [t for t in sp if t % 2]; ev = [t for t in sp if t % 2 == 0]
                    assert len(od) == 1 and len(ev) == 2
                    o, (p, q) = od[0], ev
                    v = NUm + self.II6(o, p, q) + b[o] * b[p] * b[q]
                    if o == 1: v = min(v, NUm + self.R5(p, q))
                    w = v
            rows[sp] = v; osr[sp] = w
        self.rows[m] = rows; self.osrows[m] = osr
        bv = max(rows.values()); ov = max(osr.values())
        return bv, [k for k in rows if rows[k] == bv][0], ov, [k for k in osr if osr[k] == ov][0]

def share(X, m):
    N = X * X * m * 10 ** 10; Dn = 4 ** m
    k = isqrt(N // Dn)
    while k * k * Dn < N: k += 1
    return '%d.%05d' % (k // 10 ** 5, k % 10 ** 5)
def near(X, m):
    # to the nearest, five places, by integers: k with |X*sqrt(m)*1e5/2^m - k| least
    N = 4 * X * X * m * 10 ** 10; Dn = 4 ** m      # (2*share*1e5)^2
    t = isqrt(N // Dn)                               # floor of 2*share*1e5
    k = (t + 1) // 2
    return '%d.%05d' % (k // 10 ** 5, k % 10 ** 5)
EV = [26, 28, 30, 32, 34, 36, 38]
def closes(t): return [m for m in EV if not t.b[m] ** 2 * m < 4 ** m]

if __name__ == '__main__':
    ok = True
    def res(name, cond, extra=''):
        global ok
        ok = ok and bool(cond)
        print('RESULT %-90s %s %s' % (name, 'holds' if cond else 'FAILS', extra))
    I = Tab(18); II = Tab(25, b24=3206110)
    XI = [12895052, 49766588, 194620736, 752257948, 2915874494, 11408821218, 44519516880]
    XII = XI[:6] + [44392644048]
    for x in XI + XII: assert str(x) in TXT
    res('X_I(26..38) are the text\'s seven', [I.b[m] for m in EV] == XI, str([I.b[m] for m in EV]))
    res('X_II(26..38) are the text\'s seven', [II.b[m] for m in EV] == XII)
    res('(I) closes at all seven; (II) closes at all seven', closes(I) == [] and closes(II) == [])
    res('b_I(18..24) = 59092, 65832, 224768, 249772, 861204, 953916, 3297596', [I.b[r] for r in range(18, 25)] == [59092, 65832, 224768, 249772, 861204, 953916, 3297596])
    trI = {19: (65832, 49036), 21: (249772, 184582), 23: (953916, 713014), 25: (3976288, 3039348), 27: (15376242, 11554192), 29: (59074070, 44093906), 31: (227724776, 170790342), 33: (880273090, 657416084), 35: (3409738494, 2553460880), 37: (13237760940, 9862140090)}
    res('(I) (b): the ten pairs (b_I(r), os_I(r))', all((I.b[r], I.os[r]) == trI[r] for r in trI), 'os(15), os(17) = %d, %d at %s, %s' % (I.os[15], I.os[17], I.osat[15], I.osat[17]))
    trII = {25: (3976288, 2994724), 27: (15376242, 11360000), 29: (59074070, 43503242), 31: (227724776, 170790342), 33: (880273090, 657416084), 35: (3409738494, 2553460880), 37: (13237760940, 9862140090)}
    res('(II) (b): the seven pairs; os(15..23) = 3538, 13072, 49036, 184582, 701110', all((II.b[r], II.os[r]) == trII[r] for r in trII) and [II.os[r] for r in (15, 17, 19, 21, 23)] == [3538, 13072, 49036, 184582, 701110])
    res('largest rows the same in (I) and (II) at all seven sizes', all(I.at[m] == II.at[m] for m in EV), str([I.at[m] for m in EV]))
    res('shares (I) 0.97979 0.98102 0.99278 0.99080 0.98967 0.99613 0.99840', [share(I.b[m], m) for m in EV] == '0.97979 0.98102 0.99278 0.99080 0.98967 0.99613 0.99840'.split())
    res('every number of (I) up to 38 even', all(v % 2 == 0 for v in list(I.b.values()) + list(I.os.values())))
    res('os(r) <= b(r) at every odd size, (I) and (II)', all(t.os[r] <= t.b[r] for t in (I, II) for r in range(3, 38, 2)))
    # which largest rows take b of sizes above 16
    print('largest rows (I):', {m: I.at[m] for m in EV})
    # second largest row at each size in (I) and (II): does any other row overtake between (I) and (II)?
    for m in EV:
        r1 = sorted(I.rows[m].items(), key=lambda kv: -kv[1])[:2]; r2 = sorted(II.rows[m].items(), key=lambda kv: -kv[1])[:2]
        print('  %d: (I) %s %s | (II) %s %s' % (m, r1[0][0], [k for k, v in r1[1:]], r2[0][0], [k for k, v in r2[1:]]))
    print()
    # V1: (I) with T24's os(15), os(17)
    V = Tab(18, osgiven={15: 4384, 17: 15344})
    res('V1 (I) with os(15) = 4384, os(17) = 15344: X_I(m), b_I(r) for 18..38, os_I(r) for r >= 19 all the same',
        all(V.b[r] == I.b[r] for r in range(18, 39)) and all(V.os[r] == I.os[r] for r in range(19, 38, 2)))
    # V2: without (R6'') and without rule D
    A = Tab(18, opt={'R6pp': False}); B2 = Tab(25, b24=3206110, opt={'R6pp': False})
    sa = [share(A.b[m], m) for m in EV]; sb = [share(B2.b[m], m) for m in EV]
    print('without (R6\'\'): (I)', sa, 'fail', closes(A), '| (II)', sb, 'fail', closes(B2))
    res('V2 without (R6\'\'): (I) at 34 is 1.07639, (II) 1.07624; the six others equal', sa[4] == '1.07639' and sb[4] == '1.07624' and [s for i, s in enumerate(sa) if i != 4] == [s for i, s in enumerate(sb) if i != 4])
    res('V2 (II) without (R6\'\') is the text\'s 0.99971, 1.03668, 1.03232, 1.03845, 1.07624, 1.07668, 1.08348', sb == '0.99971 1.03668 1.03232 1.03845 1.07624 1.07668 1.08348'.split())
    A = Tab(18, opt={'D': False}); B2 = Tab(25, b24=3206110, opt={'D': False})
    sa = [share(A.b[m], m) for m in EV]; sb = [share(B2.b[m], m) for m in EV]
    print('without rule D: (I)', sa, 'fail', closes(A), '| (II)', sb, 'fail', closes(B2))
    res('V2 without rule D: (I) and (II) the same at 36, 38 (1.01727, 1.08641); first five as with it in (II)', sa[5:] == sb[5:] == ['1.01727', '1.08641'] and sb[:5] == [share(II.b[m], m) for m in EV[:5]], 'first five (I) as with it: %s' % (sa[:5] == [share(I.b[m], m) for m in EV[:5]]))
    # V3: largest row with a class of odd size
    def oddrow(t):
        out = []
        for m in EV:
            c = [(v, k) for k, v in t.rows[m].items() if any(x % 2 for x in k)]
            v, k = max(c)
            out.append((k, share(Z(m) + v, m)))
        return out
    o1, o2 = oddrow(I), oddrow(II)
    print('odd-class rows (I):', o1); print('odd-class rows (II):', o2)
    res('V3 (I): 0.95086, 0.95362, 0.96459, 0.96482, 0.96422, 0.96433, 0.96417 at the same rows as (II)', [s for k, s in o1] == '0.95086 0.95362 0.96459 0.96482 0.96422 0.96433 0.96417'.split() and [k for k, s in o1] == [k for k, s in o2])
    res('V3 (II): 0.95036, 0.95274, 0.96390, 0.96405, 0.96362, 0.96433, 0.96417', [s for k, s in o2] == '0.95036 0.95274 0.96390 0.96405 0.96362 0.96433 0.96417'.split())
    # V4: J's formula at sixteen alone
    print('J formula at 16:', JNP(16), '; at 18..24:', [JNP(r) for r in (18, 20, 22, 24)])
    V = Tab(18, npover={16: JNP(16)})
    sv = [share(V.b[m], m) for m in EV]
    print('NP(16) = %d alone in (I): shares %s; do not close %s' % (JNP(16), sv, closes(V)))
    res('V4 J formula at sixteen is 302; alone it loses 38 and no other size; share at 38 is 1.00067', JNP(16) == 302 and closes(V) == [38] and sv[6] == '1.00067')
    V = Tab(18, npover={16: 292}); V2 = Tab(18, npover={16: 294})
    res('V4b all seven close with NP(16) = 292 and not with 294', closes(V) == [] and closes(V2) != [], str(closes(V2)))
    for r in (18, 20, 22, 24):
        V = Tab(18, npover={r: JNP(r)})
        print('   J formula at %d alone (%d): loses %s' % (r, JNP(r), closes(V)))
    V = Tab(18, npover={r: JNP(r) for r in (18, 20, 22, 24)})
    print('   J formula at 18..24 together: shares', [share(V.b[m], m) for m in EV], 'loses', closes(V))
    # V5: rows of 25..38 that differ between (I) and (II)
    n = tot = 0
    for m in range(25, 39):
        for k in I.rows[m]:
            tot += 1
            d = I.rows[m][k] != II.rows[m][k]
            if m % 2 and I.osrows[m][k] != II.osrows[m][k]: d = True
            n += d
    res('V5 rows of 25..38: 1406; number or os number differs between (I) and (II) in 540', tot == 1406 and n == 540, '%d of %d' % (n, tot))
    # V6: rows (a, c, 1) of the odd sizes 19..37 and of other kinds with a class of one element
    c_odd = sum(1 for m in range(19, 38, 2) for k in splits(m) if len(k) == 3 and k[2] == 1)
    c_oo = sum(1 for m in range(19, 38, 2) for k in splits(m) if len(k) == 3 and k[2] == 1 and k[0] % 2)
    c_all = sum(1 for m in range(18, 39) for k in splits(m) if k[-1] == 1 and len(k) > 1)
    c_ev3 = sum(1 for m in range(18, 39, 2) for k in splits(m) if len(k) == 3 and k[2] == 1)
    print('rows (a,c,1) of odd sizes 19..37: %d (a, c odd: %d; even: %d); rows (a,c,1) of even sizes 18..38: %d; all rows of 18..38 with a class of one element: %d' % (c_odd, c_oo, c_odd - c_oo, c_ev3, c_all))
    print('rows of 18..38:', sum(len(splits(m)) for m in range(18, 39)), '; of 25..38:', sum(len(splits(m)) for m in range(25, 39)), '; of 15 and 17:', len(splits(15)) + len(splits(17)))
    # V7: shares at twenty-four
    print('share of 3297596 at 24: up %s, nearest %s; of 3206110: up %s, nearest %s' % (share(3297596, 24), near(3297596, 24), share(3206110, 24), near(3206110, 24)))
    res('V7 0.96290 is the share of 3297596 at 24 to the nearest, 0.93619 that of 3206110', near(3297596, 24) == '0.96290' and near(3206110, 24) == '0.93619')
    lo = hi = 3297596
    while near(lo - 2, 24) == '0.96290': lo -= 2
    while near(hi + 2, 24) == '0.96290': hi += 2
    print('   even X with the share 0.96290 at 24 to the nearest: %d to %d (%d even numbers)' % (lo, hi, (hi - lo) // 2 + 1))
    # the largest row at 24 by the Rules, with the exact inputs of T24's "Given" (b up to 23) and in (I)
    T24t = Tab(24)   # b(1..23) of the "Given", 24 formed
    print('   24 with the b(r), r <= 23, of the "Given": Z + largest row = %d at %s (os below as the rule forms it); in (I): %d at %s' % (T24t.b[24], T24t.at[24], I.b[24], I.at[24]))
    # rooms
    for name, t in (('I', I), ('II', II)):
        print('room (%s):' % name, [isqrt((4 ** m - 1) // m) - t.b[m] for m in EV])
    print('ALL HOLD' if ok else 'SOME FAIL')
