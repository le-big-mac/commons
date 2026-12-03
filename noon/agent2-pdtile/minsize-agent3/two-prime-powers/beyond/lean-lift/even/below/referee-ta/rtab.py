# Referee ta: the rules of R (Statements 1, 2, 3, 4, Remark O7), written from R's words.
# Exact integers only. No file of the author's is read here.
from math import comb, isqrt
from fractions import Fraction
import re

T24 = '/home/agent3/lean/lift-check/even/round24e/t24/result.final.md'
JTXT = '/home/agent3/lean/lift-check/even/below/j/result.final.md'
RTXT = '/home/agent3/lean/lift-check/even/below/r/result.final.md'


def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def M(r):
    return comb(r, r // 2)


# ---------------------------------------------------------------- inputs, read by program
def ints(s):
    return [int(t) for t in re.findall(r'\d+', s)]


def read_t24_given():
    txt = open(T24, encoding='utf-8').read()
    one = txt.replace('\n', ' ')

    def uniq(pat):
        ms = re.findall(pat, one)
        assert len(ms) == 1, (pat, len(ms))
        return ms[0]
    bs = ints(uniq(r'\*\*b\(r\)\*\* = ([0-9, ]+) for r = 1, …, 23'))
    assert len(bs) == 23
    nps = ints(uniq(r'\*\*NP\(r\)\*\* = ([0-9, ]+) for r = 2, 4, …, 24'))
    assert len(nps) == 12
    nus = ints(uniq(r'\*\*NU\(r\)\*\* = ([0-9, ]+) for r = 1, 3, …, 23'))
    assert len(nus) == 12
    oss = ints(uniq(r'\*\*os\(r\)\*\* = ([0-9, ]+) for r = 3, 5, …, 15'))
    assert len(oss) == 7
    o17, o19 = uniq(r'os\(17\) = (\d+) and os\(19\) = (\d+) \(T22')
    o21 = uniq(r'os\(21\) = (\d+) \(trivial')
    b = {r: bs[r - 1] for r in range(1, 24)}
    NP = {2 * i + 2: nps[i] for i in range(12)}
    NUo = {2 * i + 1: nus[i] for i in range(12)}
    os_ = {2 * i + 3: oss[i] for i in range(7)}
    os_[17] = int(o17)
    os_[19] = int(o19)
    os_[21] = int(o21)
    return b, NP, NUo, os_


def read_t24_table():
    rows = []
    heads = 0
    inside = False
    for line in open(T24, encoding='utf-8'):
        if line.startswith('| 3-split | equal sums | II other | III | N′ | row |'):
            heads += 1
            inside = True
            continue
        if inside and not line.startswith('|'):
            inside = False
        if not inside or not line.startswith('| ('):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        split = tuple(int(t) for t in re.findall(r'\d+', cells[0]))
        vals = []
        two = False
        for c in cells[1:6]:
            if ';' in c:
                two = True
            vals.append(int(re.findall(r'\d+', c)[0]))
        rows.append((split, vals, two, int(re.findall(r'\d+', cells[6])[0])))
    assert heads == 1, heads
    return rows


def read_j_numbers():
    one = open(JTXT, encoding='utf-8').read()
    ms = [l for l in one.split('\n') if l.strip().startswith('| **2·⌊0.0046355·2^(m−1)⌋**')]
    assert len(ms) == 1, len(ms)
    v = ints(ms[0].split('|', 2)[2])
    assert len(v) == 7
    return {26 + 2 * i: v[i] for i in range(7)}


def read_r_U():
    one = open(RTXT, encoding='utf-8').read().replace('\n', ' ')
    ms = re.findall(r'U\(m\) for m = 5, 7, …, 39 \(`psi3_r.py`, exact fractions\): ([0-9, ]+) \(from ([0-9, ]+) patterns\)', one)
    assert len(ms) == 1, len(ms)
    u = ints(ms[0][0])
    c = ints(ms[0][1])
    assert len(u) == 18 and len(c) == 18
    return {5 + 2 * i: u[i] for i in range(18)}, {5 + 2 * i: c[i] for i in range(18)}


def jnp(m):
    # (J3): 2*floor(0.0046355 * 2^(m-1)), in integers
    return 2 * ((46355 * 2 ** (m - 1)) // 10 ** 7)


# ---------------------------------------------------------------- U(m), Statement 3
def primes_upto(n):
    return [p for p in range(5, n + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


def cstar(r):
    return Fraction(M(r), 2 ** r) if r >= 1 else Fraction(1, 2)


def U_of(m):
    ps = primes_upto(m)
    total = Fraction(0)
    count = 0

    def rec(i, chosen):
        nonlocal total, count
        if i == len(ps):
            if not chosen:
                return
            q = max(p for p, j in chosen)
            s = max((j - 1) * (p - 1) for p, j in chosen)
            multi = len(chosen) >= 2
            need = q + 2 * s
            if multi and s == 0:
                need = q + 1
            if need > m:
                return
            kap = s + q - 1
            kp = kap + 1 if multi else kap
            total += Fraction(2) ** (1 - kp) * cstar(m - 2 * kp + 2)
            count += 1
            return
        p = ps[i]
        rec(i + 1, chosen)
        j = 1
        while p + 2 * (j - 1) * (p - 1) <= m:   # need >= p + 2 (j-1)(p-1) whatever else
            rec(i + 1, chosen + [(p, j)])
            j += 1
    rec(0, [])
    val = Fraction(2) ** m * total
    return val.numerator // val.denominator, count


# ---------------------------------------------------------------- the store of numbers
class Store:
    def __init__(self):
        self.b = {}
        self.NP = {}
        self.NUo = {}
        self.os = {}
        self.limit = None      # size at hand: guard against taking a number of the size itself or a larger one
        self.kind = None
        self.taken = set()

    def _g(self, name, r):
        self.taken.add((name, r))
        if self.limit is not None:
            if name in ('b', 'os'):
                assert r < self.limit, (name, r, self.limit)
            else:
                assert r <= self.limit, (name, r, self.limit)

    def B(self, r):
        self._g('b', r)
        return self.b[r]

    def O(self, r):
        self._g('b', r)
        return self.b[r] - Z(r)

    def OS(self, r):
        self._g('os', r)
        return self.os[r]

    def P(self, r):
        # bound for |N'| of r elements, both parities
        if r % 2 == 0:
            self._g('NP', r)
            return self.NP[r]
        self._g('NU', r)
        return self.NUo[r]

    def NU(self, r):
        if r % 2 == 0:
            self._g('NP', r)
            return Z(r) + self.NP[r]
        self._g('NU', r)
        return self.NUo[r]


def parts(m):
    out = [(m,)]
    for c in range(1, m // 2 + 1):
        out.append((m - c, c))
    for z in range(1, m // 3 + 1):
        for y in range(z, (m - z) // 2 + 1):
            x = m - y - z
            if x >= y:
                out.append((x, y, z))
    return out


# ---------------------------------------------------------------- single rules
def Esum(x, y, z, smin):
    # sum over s of the parity of the classes, |s| >= smin, s != 0, of the product of the three binomials
    tot = 0
    par = x % 2
    for s in range(-min(x, y, z), min(x, y, z) + 1):
        if (s - par) % 2 or s == 0 or abs(s) < smin:
            continue
        tot += comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
    return tot


def Sprime(S, x, y, z, opt):
    # (D3) of Statement 1 = (R4), (R4') and rule D; three classes of one parity; P of the pair sizes
    pxy, pxz, pyz = S.P(x + y), S.P(x + z), S.P(y + z)
    tX, tY, tZ = pxy * pxz // 2, pxy * pyz // 2, pxz * pyz // 2
    uX = min(tX, pxy * M(z), pxz * M(y))
    uY = min(tY, pxy * M(z), pyz * M(x))
    uZ = min(tZ, pxz * M(y), pyz * M(x))
    r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
    r4p = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
    delta = min(pxy * 2 ** z, pxz * 2 ** y, pyz * 2 ** x)
    d = uX + uY + uZ + delta
    best, by = r4, 'R4'
    if opt.get('R4p', True) and r4p < best:
        best, by = r4p, "R4'"
    if opt.get('D', True) and d < best:
        best, by = d, 'D'
    return best, by


def R5(S, a, c):
    return 2 * (S.NU(a + 1) // 2) * (S.NU(c + 1) // 2)


def R6(S, x, y, z):
    # X of the one parity, Y, Z of the other
    v1 = S.NU(x + y) * min(S.NU(x + z) // 2, M(z) + S.P(y + z) // 2, 2 ** z)
    v2 = S.NU(x + z) * min(S.NU(x + y) // 2, M(y) + S.P(y + z) // 2, 2 ** y)
    return min(v1, v2)


def R6pp(S, x, y, z):
    return min(S.NU(x + y) * M(z), S.NU(x + z) * M(y)) + S.P(y + z) * 2 ** x


def II_mixed(S, x, y, z, opt):
    v, by = R6(S, x, y, z), 'R6'
    if opt.get('R6pp', True):
        w = R6pp(S, x, y, z)
        if w < v:
            v, by = w, 'R6"'
    return v, by


def PP(S, a, c):
    Oa, Oc = S.O(a), S.O(c)
    oa, oc = S.OS(a), S.OS(c)
    assert oa <= Oa and oc <= Oc, ('os<=O', a, c)
    num = 2 * Oa * Oc - (Oa - oa) * (Oc - oc)
    return num // 2          # the whole expression rounded down


# ---------------------------------------------------------------- an even row, Statement 4 (Rows)
def even_row(S, sp, opt):
    m = sum(sp)
    assert m % 2 == 0
    N = S.P(m)
    odd = [c for c in sp if c % 2]
    ev = [c for c in sp if c % 2 == 0]
    # the six sentences of (Cover): exactly one
    sent = []
    if len(sp) == 1 or (len(sp) == 2 and sp[1] == 1):
        sent.append('R1')
    if len(sp) == 2 and not odd:
        sent.append('R1+R2')
    if len(sp) == 2 and len(odd) == 2 and min(sp) >= 3:
        sent.append('R1+R3')
    if len(sp) == 3 and not odd:
        sent.append('R4')
    if len(sp) == 3 and 1 in sp:
        sent.append('R5')
    if len(sp) == 3 and len(odd) == 2 and len(ev) == 1 and min(odd) >= 3:
        sent.append('R6')
    assert len(sent) == 1, (sp, sent)
    k = sent[0]
    E = II = III = 0
    by = ''
    if k == 'R1':
        pass
    elif k == 'R1+R2':
        a, c = sp
        III = S.B(a) * S.B(c) - Z(a) * Z(c)
    elif k == 'R1+R3':
        a, c = sp
        III = PP(S, a, c)
    elif k == 'R4':
        x, y, z = sp
        E = Esum(x, y, z, 1)
        II, by = Sprime(S, x, y, z, opt)
        III = S.B(x) * S.B(y) * S.B(z) - Z(x) * Z(y) * Z(z)
    elif k == 'R5':
        a, c, one = sp
        assert one == 1
        II = R5(S, a, c)
        by = 'R5'
    else:
        x = ev[0]
        y, z = odd
        II, by = II_mixed(S, x, y, z, opt)
        III = Z(x) * PP(S, y, z) + S.O(x) * S.O(y) * S.O(z)
    return dict(split=sp, kind=k, E=E, II=II, III=III, N=N, num=E + II + III + N, by=by)


# ---------------------------------------------------------------- an odd row, Statement 2 with Remark O7
def odd_row(S, sp, opt):
    m = sum(sp)
    assert m % 2 == 1
    N = S.NU(m)
    odd = [c for c in sp if c % 2]
    ev = [c for c in sp if c % 2 == 0]
    sent = []
    if len(sp) == 1 or (len(sp) == 2 and sp[1] == 1):
        sent.append('O1')
    if len(sp) == 2 and min(sp) >= 2:
        sent.append('O2')
    if len(sp) == 3 and len(odd) == 3 and min(sp) >= 3:
        sent.append('O3')
    if len(sp) == 3 and len(odd) == 1 and odd[0] >= 3:
        sent.append('O4')
    if len(sp) == 3 and 1 in sp:
        sent.append('O5')
    assert len(sent) == 1, (sp, sent)
    k = sent[0]
    E = II = III = 0
    by = ''
    if k == 'O1':
        num = osn = N
    elif k == 'O2':
        a, c = odd[0], ev[0]
        III = S.B(a) * S.B(c)
        num = osn = N + III
        if opt.get('O7', True) and c in (2, 4):
            osn = N + S.B(c) * S.OS(a)
    elif k == 'O3':
        x, y, z = sp
        E = Esum(x, y, z, 1)
        II, by = Sprime(S, x, y, z, opt)
        III = S.B(x) * S.B(y) * S.B(z)
        num = N + E + II + III
        osn = N + Esum(x, y, z, 3) + II + III
    elif k == 'O4':
        x = odd[0]
        y, z = ev
        II, by = II_mixed(S, x, y, z, opt)
        III = S.B(x) * S.B(y) * S.B(z)
        num = osn = N + II + III
    else:
        a, c, one = sp
        assert one == 1
        r5 = R5(S, a, c)
        if a % 2 == 1:
            # a, c odd: (O3) holds beside (O5)
            E = Esum(a, c, 1, 1)
            s, sby = Sprime(S, a, c, 1, opt)
            if E + s < r5:
                num = N + E + s
                II, by = s, sby
            else:
                num = N + r5
                E, II, by = 0, r5, 'R5'
            osn = N + min(s, r5 - 2 * comb(a, (a + 1) // 2) * comb(c, (c + 1) // 2))
        else:
            # a, c even: (O4) with x = 1 holds beside (O5)
            v, vby = II_mixed(S, 1, a, c, opt)
            if v < r5:
                II, by = v, vby
            else:
                II, by = r5, 'R5'
            num = osn = N + II
    assert osn <= num, (sp, osn, num)
    return dict(split=sp, kind=k, E=E, II=II, III=III, N=N, num=num, osn=osn, by=by)


# ---------------------------------------------------------------- the recursion
def base_store(osmode='smaller', b24=3206110, over=None):
    """numbers up to twenty-four. osmode: 'T24' (T24's os for s <= 21), 'smaller' (the smaller of T24's
    and the largest (O6) number with Remark O7, size after size), 'rule' (the rule's number alone)."""
    b, NP, NUo, os_ = read_t24_given()
    S = Store()
    S.b = dict(b)
    S.b[24] = b24
    S.NP = dict(NP)
    S.NUo = dict(NUo)
    if over:
        for (name, r), v in over.items():
            getattr(S, name)[r] = v
    S.os = {}
    S.t24os = dict(os_)
    S.ruleos = {}
    S.rulerow = {}
    opt = {}
    for r in range(3, 24, 2):
        S.limit = r
        rows = [odd_row(S, sp, opt) for sp in parts(r)]
        S.limit = None
        S.rulerow[r] = max(q['num'] for q in rows)
        ro = max(q['osn'] for q in rows)
        S.ruleos[r] = ro
        if osmode == 'T24':
            S.os[r] = os_[r] if r <= 21 else ro
        elif osmode == 'smaller':
            S.os[r] = min(os_[r], ro) if r <= 21 else ro
        else:
            S.os[r] = ro
        S.os[r] = min(S.os[r], S.b[r])
    return S


def run(osmode='smaller', opt=None, top=38, b24=3206110, over=None, npfun=jnp, Uvals=None, keep=False):
    opt = opt or {}
    S = base_store(osmode, b24, over)
    res = {}
    for m in range(25, top + 1):
        if m % 2:
            S.NUo[m] = Uvals[m] if Uvals else U_of(m)[0]
            S.limit = m
            S.taken = set()
            rows = [odd_row(S, sp, opt) for sp in parts(m)]
            S.limit = None
            bm = max(q['num'] for q in rows)
            om = max(q['osn'] for q in rows)
            S.b[m] = bm
            S.os[m] = om
            res[m] = dict(rows=rows if keep else None, n=len(rows), b=bm, os=om, NU=S.NUo[m],
                          at=[q['split'] for q in rows if q['num'] == bm],
                          osat=[q['split'] for q in rows if q['osn'] == om], taken=set(S.taken))
        else:
            S.NP[m] = npfun(m)
            S.limit = m
            S.taken = set()
            rows = [even_row(S, sp, opt) for sp in parts(m)]
            S.limit = None
            big = max(q['num'] for q in rows)
            X = Z(m) + big
            S.b[m] = X
            res[m] = dict(rows=rows if keep else None, n=len(rows), X=X, big=big, NP=S.NP[m],
                          at=[q for q in rows if q['num'] == big], taken=set(S.taken))
    return S, res


def closes(X, m):
    return X * X * m < 4 ** m


def share_up(X, m):
    # X*sqrt(m)/2^m rounded up to five places, in integers
    num = X * X * m * 10 ** 10
    den = 4 ** m
    k = isqrt(num // den)
    while k * k * den < num:
        k += 1
    return k


def share_near(X, m):
    # to the nearest: floor(v*1e5 + 1/2)
    num = X * X * m * 4 * 10 ** 10
    den = 4 ** m
    k = isqrt(num // den)       # floor(2e5 * v)
    return (k + 1) // 2


def fmt5(k):
    return '%d.%05d' % (k // 100000, k % 100000)


def largestX(m):
    x = isqrt((4 ** m - 1) // m)
    assert x * x * m < 4 ** m and (x + 1) * (x + 1) * m >= 4 ** m
    return x
