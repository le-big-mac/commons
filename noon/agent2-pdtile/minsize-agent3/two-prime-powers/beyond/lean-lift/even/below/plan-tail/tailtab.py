# tailtab.py : the table of first splits for every size from 25 up, in exact integers,
# from R's Statements 4 (even sizes), 2 (odd sizes), 3 (U(m)) and 1 (rule D).  Written anew for the plan of the tail.
# usage: tailtab.py MODE M_TO [SECONDS]     (continues from the checkpoint state-MODE.pkl if there is one)
#        tailtab.py test                    (the tests: twenty-four, the odd sizes 5..23, U(5..39), os)
# MODE: j   NP(m) = 2*floor(0.0046355*2^(m-1))                       (J's numbers, every m)
#       a   sa's NP*(m) for 26..200 (np-star.tsv), sb's min(...) beyond 200
#       b   J's for 26..32; sb: min(0.0034766*2^m, 0.035*C) from 34, and also 0.03281*C from 100
#       c   min(0.0034766*2^m, 0.035*C) from 26 (the planner's needs)
#       nuX NP(m) = X*C(m,m/2) from 26 (X a decimal, e.g. nu0.0117)
#       aX  sa's numbers to 200, then X*C beyond (e.g. a0.0117)
import sys, time, pickle, os, re
from math import comb, isqrt
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
T24 = '/home/agent3/lean/lift-check/even/round24e/t24/result.final.md'
SATSV = '/home/agent3/lean/lift-check/even/below/sa/np-star.tsv'

_cb = {}


def row_of(n):
    r = _cb.get(n)
    if r is None:
        r = [comb(n, k) for k in range(n + 1)]
        _cb[n] = r
    return r


def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def M(r):
    return comb(r, r // 2)


# ---------- the numbers of T24's "Given", read from its paragraph ----------
def given24():
    with open(T24, encoding='utf-8') as f:
        s = f.read()
    i = s.index('**Given** (by name and place')
    par = s[i:s.index('\n', i)]

    def lst(key, n):
        k = par.index(key) + len(key)
        mm = re.match(r'([0-9, ]+)', par[k:])
        v = [int(t) for t in mm.group(1).replace(' ', '').split(',') if t]
        assert len(v) == n, (key, len(v))
        return v
    bl = lst('**b(r)** = ', 23)
    npl = lst('**NP(r)** = ', 12)
    nul = lst('**NU(r)** = ', 12)
    osl = lst('**os(r)** = ', 7)
    b = {r: bl[r - 1] for r in range(1, 24)}
    NP = {2 * i + 2: npl[i] for i in range(12)}
    NU = {2 * i + 1: nul[i] for i in range(12)}
    os_ = {2 * i + 3: osl[i] for i in range(7)}
    m17 = re.search(r'os\(17\) = ([0-9]+) and os\(19\) = ([0-9]+)', par)
    os_[17] = int(m17.group(1))
    os_[19] = int(m17.group(2))
    os_[21] = int(re.search(r'os\(21\) = ([0-9]+)', par).group(1))
    return b, NP, NU, os_


def table24():
    with open(T24, encoding='utf-8') as f:
        s = f.read()
    a = s.index('| 3-split | equal sums | II other | III | N′ | row |')
    e = s.index('So **50 of the 61 first splits are closed')
    rows = {}
    for line in s[a:e].split('\n'):
        if not line.startswith('| ('):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        sp = tuple(int(t) for t in cells[0].strip('()').split(','))
        rows[sp] = tuple(int(c.split(';')[0].strip()) for c in cells[1:6])
    assert len(rows) == 61
    return rows


B24 = 3206110   # the joined value for twenty-four (T26's "Given" (4); the brief: "known exactly for m <= 24")


# ---------- U(m), R's Statement 3 ----------
def primes_upto(n):
    sv = bytearray([1]) * (n + 1)
    sv[0:2] = b'\x00\x00'
    for i in range(2, isqrt(n) + 1):
        if sv[i]:
            sv[i * i::i] = bytearray(len(sv[i * i::i]))
    return [i for i in range(n + 1) if sv[i]]


def U_of(m, want_count=False):
    """2^m * sum over the patterns e prime to 3 with need(e) <= m of 2^(1-k)*c*_(m-2k+2), k = kappa+(e).
    Patterns are counted by (largest prime q, s(e) = s, one prime or more): A(q,s) = (1+[s/(q-1)])*prod_{5<=p<q}(2+[s/(p-1)])
    patterns have s(e) <= s.  Every term is an integer, so no rounding."""
    tot = 0
    cnt = 0
    ps = [p for p in primes_upto(m) if p >= 5]
    for qi, q in enumerate(ps):
        smax = (m - q) // 2
        prev = 0
        for s in range(0, smax + 1):
            A = 1 + s // (q - 1)
            for p in ps[:qi]:
                A *= 2 + s // (p - 1)
            G = A - prev
            prev = A
            single = 1 if s % (q - 1) == 0 else 0
            multi = G - single
            # one prime: kappa+ = s+q-1, need = q+2s
            if single and q + 2 * s <= m:
                k = s + q - 1
                r = m - 2 * k + 2
                tot += (1 << (k - 1)) * M(r) if r >= 1 else (1 << (m - k))
                cnt += 1
            if multi:
                need = q + 2 * s if s > 0 else q + 1
                if need <= m:
                    k = s + q
                    r = m - 2 * k + 2
                    tot += multi * ((1 << (k - 1)) * M(r) if r >= 1 else (1 << (m - k)))
                    cnt += multi
    return (tot, cnt) if want_count else tot


# ---------- the pieces of the rules ----------
class Tab:
    def __init__(self):
        self.b = {}
        self.NP = {}     # even sizes
        self.NUo = {}    # odd sizes
        self.os = {}
        self.use_r6pp = True
        self.use_D = True
        self.use_r4p = True

    def NU(self, r):
        return self.NUo[r] if r % 2 else Z(r) + self.NP[r]

    def O(self, r):
        return self.b[r] - Z(r)

    def E_even(self, x, y, z):
        cx, cy, cz = row_of(x), row_of(y), row_of(z)
        return 2 * sum(a * b_ * c for a, b_, c in zip(cx[x // 2 + 1:], cy[y // 2 + 1:], cz[z // 2 + 1:]))

    def E_odd(self, x, y, z, skip1=False):
        cx, cy, cz = row_of(x), row_of(y), row_of(z)
        j0 = 1 if skip1 else 0
        return 2 * sum(a * b_ * c for a, b_, c in zip(cx[(x + 1) // 2 + j0:], cy[(y + 1) // 2 + j0:], cz[(z + 1) // 2 + j0:]))

    def Sprime(self, x, y, z):
        """the bound for S' of three classes of one parity: the least of (R4), (R4'), rule D (Statement 1 (D3))."""
        NP = self.NP
        pxy, pxz, pyz = NP[x + y], NP[x + z], NP[y + z]
        tX, tY, tZ = pxy * pxz // 2, pxy * pyz // 2, pxz * pyz // 2
        Mx, My, Mz = M(x), M(y), M(z)
        uX = min(tX, pxy * Mz, pxz * My)
        uY = min(tY, pxy * Mz, pyz * Mx)
        uZ = min(tZ, pxz * My, pyz * Mx)
        best = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
        by = 'R4'
        if self.use_r4p:
            v = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
            if v < best:
                best, by = v, "R4'"
        if self.use_D:
            d = min(pxy << z, pxz << y, pyz << x)
            v = uX + uY + uZ + d
            if v < best:
                best, by = v, 'D'
        return best, by

    def R6(self, x, y, z):
        """the bound for II: X the class whose parity differs, Y, Z the two others. (R6) and (R6'')."""
        NU = self.NU
        nxy, nxz, pyz = NU(x + y), NU(x + z), self.NP[y + z]
        r6 = min(nxy * min(nxz // 2, M(z) + pyz // 2, 1 << z), nxz * min(nxy // 2, M(y) + pyz // 2, 1 << y))
        if self.use_r6pp:
            r6pp = min(nxy * M(z), nxz * M(y)) + (pyz << x)
            if r6pp < r6:
                return r6pp, "R6''"
        return r6, 'R6'

    def R5(self, a, c):
        return 2 * (self.NU(a + 1) // 2) * (self.NU(c + 1) // 2)

    def PP(self, a, c):
        Oa, Oc, sa, sc = self.b[a], self.b[c], self.os[a], self.os[c]
        return (2 * Oa * Oc - (Oa - sa) * (Oc - sc)) // 2

    # ----- even m: every first split -> (kind, E, S' or II, III, by); the row's number is NP(m)+E+S+III
    def even_rows(self, m):
        b = self.b
        yield (m,), 'one', 0, 0, 0, ''
        yield (m - 1, 1), 'one', 0, 0, 0, ''
        for c in range(2, m // 2 + 1):
            a = m - c
            if c % 2 == 0:
                yield (a, c), '2even', 0, 0, b[a] * b[c] - Z(a) * Z(c), 'R2'
            else:
                yield (a, c), '2odd', 0, 0, self.PP(a, c), 'R3'
        for z in range(1, m // 3 + 1):
            for y in range(z, (m - z) // 2 + 1):
                x = m - y - z
                odd = [t for t in (x, y, z) if t % 2]
                if not odd:
                    s, by = self.Sprime(x, y, z)
                    yield (x, y, z), '3even', self.E_even(x, y, z), s, b[x] * b[y] * b[z] - Z(x) * Z(y) * Z(z), by
                elif z == 1:
                    yield (x, y, z), 'ac1', 0, self.R5(x, y), 0, 'R5'
                else:
                    assert len(odd) == 2
                    ev = [t for t in (x, y, z) if t % 2 == 0][0]
                    yy, zz = odd
                    ii, by = self.R6(ev, yy, zz)
                    yield (x, y, z), 'e2odd', 0, ii, Z(ev) * self.PP(yy, zz) + self.O(ev) * b[yy] * b[zz], by

    # ----- odd m: every first split -> (kind, number without NU(m), os number without NU(m))
    def odd_rows(self, m, o7=True):
        b = self.b
        yield (m,), 'one', 0, 0
        yield (m - 1, 1), 'one', 0, 0
        for c in range(2, m // 2 + 1):
            a = m - c
            v = b[a] * b[c]
            w = v
            if o7:
                od, ev = (a, c) if a % 2 else (c, a)
                if ev in (2, 4):
                    w = b[ev] * self.os[od]
            yield (a, c), 'two', v, w
        for z in range(1, m // 3 + 1):
            for y in range(z, (m - z) // 2 + 1):
                x = m - y - z
                odd = [t for t in (x, y, z) if t % 2]
                if len(odd) == 3:
                    s, _ = self.Sprime(x, y, z)
                    if z == 1:
                        r5 = self.R5(x, y)
                        e = self.E_odd(x, y, z)
                        v = min(r5, e + s)
                        w = min(s, r5 - 2 * comb(x, (x + 1) // 2) * comb(y, (y + 1) // 2))
                        yield (x, y, z), 'ooo1', v, w
                    else:
                        iii = b[x] * b[y] * b[z]
                        yield (x, y, z), 'ooo', self.E_odd(x, y, z) + s + iii, self.E_odd(x, y, z, True) + s + iii
                else:
                    assert len(odd) == 1
                    od = odd[0]
                    yy, zz = [t for t in (x, y, z) if t % 2 == 0]
                    ii, _ = self.R6(od, yy, zz)
                    v = ii + b[x] * b[y] * b[z]
                    if z == 1:
                        v = min(v, self.R5(x, y))
                        yield (x, y, z), 'eeo1', v, v
                    else:
                        yield (x, y, z), 'eeo', v, v


def np_choice(mode):
    sa = {}
    if mode.startswith('a') or mode == 'm':
        with open(SATSV) as f:
            for line in f:
                c = line.split('\t')
                if c[0].isdigit():
                    sa[int(c[0])] = int(c[1])

    sbt = {}
    if mode == 'bs':
        with open('/home/agent3/lean/lift-check/even/below/sb/result.as-returned.md', encoding='utf-8') as f:
            for line in f:
                c = [t.strip() for t in line.strip().strip('|').split('|')]
                if len(c) == 10 and c[0].isdigit() and c[5].isdigit():
                    sbt[int(c[0])] = int(c[5])
        assert sorted(sbt) == list(range(26, 101, 2)), sorted(sbt)

    def even2(num, den):
        return 2 * (num // (2 * den))

    def j(m):
        return 2 * ((46355 * 2 ** (m - 1)) // 10 ** 7)

    def s1(m):
        return min(even2(34766 * 2 ** m, 10 ** 7), even2(35 * Z(m), 1000))

    def sb(m):
        v = s1(m)
        if m >= 100:
            v = min(v, even2(3281 * Z(m), 100000))
        return v

    def f(m):
        if mode == 'j':
            return j(m)
        if mode == 'c':
            return s1(m)
        if mode == 'b':
            return j(m) if m < 34 else sb(m)
        if mode == 'bs':
            return min(j(m), sbt[m], sb(m) if m >= 34 else j(m)) if m <= 100 else sb(m)
        if mode == 'ab':
            return 2 * (sa[m] // 2) if m < 34 else sb(m)
        if mode == 'm':
            v = j(m) if m < 34 else sb(m)
            return min(v, 2 * (sa[m] // 2)) if m <= 200 else v
        if mode.startswith('nu'):
            fr = Fraction(mode[2:])
            return even2(fr.numerator * Z(m), fr.denominator)
        if mode.startswith('a'):
            if m <= 200:
                return 2 * (sa[m] // 2)
            if mode == 'a':
                return sb(m)
            fr = Fraction(mode[1:])
            return even2(fr.numerator * Z(m), fr.denominator)
        raise ValueError(mode)
    return f


def start_state():
    b, NP, NU, os24 = given24()
    T = Tab()
    T.b = dict(b)
    T.b[24] = B24
    T.NP = dict(NP)
    T.NP[0] = 0
    T.NUo = dict(NU)
    # os below 25: the smaller of T24's number and the largest number of (O6) with Remark O7, size after size
    T.os = {1: 0}
    rule = {}
    for r in range(3, 25, 2):
        w = max(row[3] for row in T.odd_rows(r)) + T.NUo[r]
        rule[r] = w
        T.os[r] = min(w, os24[r]) if r in os24 else w
        T.os[r] = min(T.os[r], T.b[r])
    return T, rule, os24


def share_up(X, m, places=5):
    # the least k/10^places with (k/10^places)^2 * 4^m >= X^2 * m
    q = 10 ** places
    k = isqrt(X * X * m * q * q // 4 ** m)
    while k * k * 4 ** m < X * X * m * q * q:
        k += 1
    return k / q


def run(mode, m_to, seconds):
    ck = os.path.join(HERE, 'state-%s.pkl' % mode)
    out = os.path.join(HERE, 'table-%s.tsv' % mode)
    f = np_choice(mode)
    if os.path.exists(ck):
        with open(ck, 'rb') as fh:
            T, m0 = pickle.load(fh)
    else:
        T, _, _ = start_state()
        m0 = 24
        with open(out, 'w') as fh:
            fh.write('# mode ' + mode + '; even: m, rows, NP, NP/Z, largest row, by, E/Z, S/Z, III/Z, X, share(up), closes, room/bound, excess o=(X-Z)/Z, '
                     'room for o, rows>=99 per cent of bound, rows above bound, second row, its share\n'
                     '# odd: r, rows, U, U/M, b, b/M, at, b*sqrt(r)/2^r, os, os/M, at\n')
    t0 = time.time()
    m = m0
    while m < m_to and time.time() - t0 < seconds:
        m += 1
        if m % 2:
            u = U_of(m)
            u -= u % 2
            T.NUo[m] = u
            best = (-1, None)
            bos = (-1, None)
            n = 0
            for sp, kind, v, w in T.odd_rows(m):
                n += 1
                if v > best[0]:
                    best = (v, sp)
                if w > bos[0]:
                    bos = (w, sp)
            T.b[m] = u + best[0]
            T.b[m] -= T.b[m] % 2
            T.os[m] = min(u + bos[0], T.b[m])
            T.os[m] -= T.os[m] % 2
            Mm = M(m)
            line = '%d\t%d\t%d\t%.6f\t%d\t%.6f\t%s\t%.5f\t%d\t%.6f\t%s' % (
                m, n, u, u / Mm, T.b[m], T.b[m] / Mm, best[1], share_up(T.b[m], m), T.os[m], T.os[m] / Mm, bos[1])
        else:
            T.NP[m] = f(m)
            npm = T.NP[m]
            Zm = Z(m)
            bound = isqrt((4 ** m - 1) // m)
            lim99 = 99 * bound
            best = None
            second = None
            n = n99 = nab = 0
            for sp, kind, e, s, iii, by in T.even_rows(m):
                n += 1
                v = npm + e + s + iii
                if 100 * (Zm + v) >= lim99:
                    n99 += 1
                if Zm + v > bound:
                    nab += 1
                if best is None or v > best[0]:
                    second = best
                    best = (v, sp, e, s, iii, by)
                elif second is None or v > second[0]:
                    second = (v, sp, e, s, iii, by)
            X = Zm + best[0]
            T.b[m] = X
            closes = X * X * m < 4 ** m
            line = '%d\t%d\t%d\t%.6f\t%s\t%s\t%.5f\t%.5f\t%.5f\t%d\t%.5f\t%s\t%.5f\t%.5f\t%.5f\t%d\t%d\t%s\t%.5f' % (
                m, n, npm, npm / Zm, best[1], best[5], best[2] / Zm, best[3] / Zm, best[4] / Zm, X, share_up(X, m),
                'closes' if closes else 'FAILS', (bound - X) / bound, best[0] / Zm, (bound - Zm) / Zm, n99, nab,
                second[1], share_up(Zm + second[0], m))
        with open(out, 'a') as fh:
            fh.write(line + '\n')
        if m % 10 == 0 or m >= m_to:
            with open(ck + '.tmp', 'wb') as fh:
                pickle.dump((T, m), fh)
            os.replace(ck + '.tmp', ck)
    with open(ck + '.tmp', 'wb') as fh:
        pickle.dump((T, m), fh)
    os.replace(ck + '.tmp', ck)
    print('RESULT mode %s reached m = %d in %.1f s (this run)' % (mode, m, time.time() - t0))


def tests():
    ok = True
    T, rule, os24 = start_state()
    # (1) U(5..39) against R's printed list and its counts of patterns
    RU = [2, 10, 36, 130, 494, 1780, 6370, 23750, 88876, 330946, 1241204, 4664560, 17713138, 67629926, 259283380,
          996494992, 3844076506, 14857376820]
    RC = [1, 2, 3, 4, 9, 17, 18, 39, 75, 81, 158, 177, 197, 400, 679, 767, 941, 1679]
    with open('/home/agent3/lean/lift-check/even/below/r/result.final.md', encoding='utf-8') as fh:
        rtxt = fh.read()
    assert ', '.join(map(str, RU)) in rtxt and ', '.join(map(str, RC)) in rtxt, 'typed lists are not in R'
    mine = [U_of(m, True) for m in range(5, 41, 2)]
    t = [u for u, c in mine] == RU and [c for u, c in mine] == RC
    ok &= t
    print('RESULT U(5..39) and the counts of patterns equal R\'s printed lists:', t)
    # (2) odd sizes 5..23: largest rows with the Given numbers
    Rodd = [8, 28, 96, 346, 1262, 4668, 17454, 65832, 249772, 953916]
    assert ', '.join(map(str, Rodd)) in rtxt
    got = []
    for r in range(5, 25, 2):
        got.append(T.NUo[r] + max(row[2] for row in T.odd_rows(r)))
    t = got == Rodd
    ok &= t
    print('RESULT largest odd rows 5..23 equal R\'s ten numbers:', t, got)
    print('os by (O6) with O7, 3..23:', [rule[r] for r in range(3, 25, 2)])
    print('os taken, 3..23:', [T.os[r] for r in range(3, 25, 2)])
    t = [T.os[r] for r in (15, 17, 19, 21, 23)] == [3538, 13072, 49036, 184582, 701110]
    ok &= t
    print('RESULT os(15..23) = 3538, 13072, 49036, 184582, 701110 (T26 part 2 (c)):', t)
    # (3) the table for twenty-four: Rules as T24 has them: (R6) without (R6''), no rule D, T24's own os list
    T2, _, _ = start_state()
    T2.os = dict(os24)
    T2.os[1] = 0
    T2.use_r6pp = False
    T2.use_D = False
    tab = table24()
    T2.NP[24] = given24()[1][24]
    bad = 0
    n = 0
    for sp, kind, e, s, iii, by in T2.even_rows(24):
        n += 1
        mine_row = (e, s, iii, T2.NP[24], T2.NP[24] + e + s + iii)
        if tab.get(sp) != mine_row:
            bad += 1
            print('  differs', sp, mine_row, tab.get(sp))
    t = (bad == 0 and n == 61)
    ok &= t
    print('RESULT twenty-four: %d rows, %d differ from T24\'s printed table (five columns):' % (n, bad), t)
    # with rule D and (R6'') switched on: how many rows change at twenty-four
    T3, _, _ = start_state()
    T3.os = dict(os24)
    T3.os[1] = 0
    ch = 0
    for (sp, kind, e, s, iii, by), (sp2, k2, e2, s2, i2, by2) in zip(T3.even_rows(24), T2.even_rows(24)):
        if (e, s, iii) != (e2, s2, i2):
            ch += 1
    print('RESULT twenty-four: rows changed by (R6\'\') and rule D together: %d (R: six by (R6\'\'), none by D)' % ch)
    print('RESULT all tests passed:', ok)


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        tests()
    else:
        run(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else 780.0)
