# reflib.py -- referee's own reading of R's rules and of the numbers (written without the author's l2lib.py)
from fractions import Fraction as Fr
from math import comb, isqrt
import functools

TSV = '/home/agent3/lean/lift-check/even/below/t200/numbers-200-circ.tsv'
NU_BAR = Fr(16281, 1000000)
UBAR = Fr(1, 4); WBAR = Fr(3, 4); VBAR = Fr(11, 20)
UA = Fr(190110, 1000000); UB = Fr(85, 100)

def ub(r):
    return UA + UB / r

@functools.lru_cache(maxsize=None)
def M(r):
    return comb(r, r // 2)

def Z(r):
    return M(r) if r % 2 == 0 else 0

# below 18: T200's final text, "Given" (4) (NP, NU, os as printed there; os(15), os(17) as its (b), (c) say);
# b(1..17): NOT printed in T200's final text; taken from the line "T24 Given b" of t200/inputs200.out
NP_T = dict(zip(range(2, 25, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]))
NU_T = dict(zip(range(1, 24, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]))
OS_T = dict(zip(range(3, 14, 2), [0, 2, 8, 30, 124, 626])); OS_T[15] = 3538; OS_T[17] = 13072
B_T = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260,
       14: 4046, 15: 4654, 16: 15218, 17: 17394}

def load_table():
    nrows = 0
    for line in open(TSV, encoding='utf-8'):
        if line.startswith('#') or line.startswith('size'):
            continue
        f = line.rstrip('\n').split('\t')
        s = int(f[0]); par = f[1]
        nrows += 1
        if par == 'even':
            assert s % 2 == 0
            if s in NP_T:
                assert NP_T[s] == int(f[2]), s
            NP_T[s] = int(f[2]); B_T[s] = int(f[3])
        else:
            assert s % 2 == 1 and par == 'odd'
            if s in NU_T:
                assert NU_T[s] == int(f[2]), s
            NU_T[s] = int(f[2]); B_T[s] = int(f[3]); OS_T[s] = int(f[7])
    assert nrows == 183, nrows
    for s in range(1, 201):
        assert s in B_T
        if s % 2 == 0:
            assert s in NP_T and B_T[s] >= Z(s)
        else:
            assert s in NU_T
            if s >= 3:
                assert s in OS_T and OS_T[s] <= B_T[s], s
    return nrows

# the numbers for every size: table up to 200, the integer parts of the hypothesis bounds beyond
@functools.lru_cache(maxsize=None)
def b(s):
    if s <= 200:
        return B_T[s]
    if s % 2 == 0:
        return Z(s) + Z(s) // 4
    return (3 * M(s)) // 4

def O(s):
    return b(s) - Z(s) if s % 2 == 0 else b(s)

@functools.lru_cache(maxsize=None)
def os_(s):
    assert s % 2 == 1 and s >= 3
    if s <= 200:
        return OS_T[s]
    return (11 * M(s)) // 20

@functools.lru_cache(maxsize=None)
def NP(s):
    assert s % 2 == 0
    if s <= 200:
        return NP_T[s]
    return (16281 * Z(s)) // 1000000

@functools.lru_cache(maxsize=None)
def NU(s):
    if s % 2 == 0:
        return Z(s) + NP(s)
    if s <= 200:
        return NU_T[s]
    # floor((0.190110 + 0.85/s) * M(s))
    return ((19011 * s + 85000) * M(s)) // (100000 * s)

def PP(a, c):
    Oa, Oc, sa, sc = O(a), O(c), os_(a), os_(c)
    assert sa <= Oa and sc <= Oc
    return (2 * Oa * Oc - (Oa - sa) * (Oc - sc)) // 2

def E_sum(x, y, z, smin):
    # sum over s of the parity of the classes, |s| >= smin, s != 0, of the product of the three binomials
    par = x % 2
    tot = 0
    s = smin if smin % 2 == par else smin + 1
    if s == 0:
        s = 2
    lim = min(x, y, z)
    while s <= lim:
        tot += comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
        s += 2
    return 2 * tot

def Sprime(x, y, z):
    # three classes of one parity: least of (R4), (R4'), rule D ((D3) of R's Statement 1)
    Pxy, Pxz, Pyz = NP(x + y), NP(x + z), NP(y + z)
    tX = (Pxy * Pxz) // 2; tY = (Pxy * Pyz) // 2; tZ = (Pxz * Pyz) // 2
    uX = min(tX, Pxy * M(z), Pxz * M(y))
    uY = min(tY, Pxy * M(z), Pyz * M(x))
    uZ = min(tZ, Pxz * M(y), Pyz * M(x))
    d = min(Pxy << z, Pxz << y, Pyz << x)
    return min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ, d), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)

def II_mixed(x, y, z):
    # class X of the parity other than Y, Z: min((R6), (R6''))
    Nxy, Nxz, Pyz = NU(x + y), NU(x + z), NP(y + z)
    r6 = min(Nxy * min(Nxz // 2, M(z) + Pyz // 2, 1 << z), Nxz * min(Nxy // 2, M(y) + Pyz // 2, 1 << y))
    r6pp = min(Nxy * M(z), Nxz * M(y)) + (Pyz << x)
    return min(r6, r6pp), r6, r6pp

def R5(a, c):
    return 2 * (NU(a + 1) // 2) * (NU(c + 1) // 2)

def even_row(cl):
    # cl: the classes of an even m; returns (kind, row's number of the clause (Rows) without NP(m))
    cl = sorted(cl, reverse=True)
    if len(cl) == 1 or (len(cl) == 2 and cl[1] == 1):
        return 'R1', 0
    if len(cl) == 2:
        a, c = cl
        if a % 2 == 0:
            return '2e', b(a) * b(c) - Z(a) * Z(c)
        return '2o', PP(a, c)
    p, q, r = cl
    if r == 1:
        return 'ac1', R5(p, q)
    if p % 2 == 0 and q % 2 == 0 and r % 2 == 0:
        return '3e', E_sum(p, q, r, 2) + Sprime(p, q, r) + b(p) * b(q) * b(r) - Z(p) * Z(q) * Z(r)
    ev = [t for t in cl if t % 2 == 0]; od = [t for t in cl if t % 2 == 1]
    assert len(ev) == 1 and len(od) == 2 and min(od) >= 3
    x = ev[0]; y, z = od
    return 'e2o', II_mixed(x, y, z)[0] + Z(x) * PP(y, z) + O(x) * O(y) * O(z)

def odd_row(cl):
    # returns (kind, row's number without NU(m), number of (O6) without NU(m))
    cl = sorted(cl, reverse=True)
    if len(cl) == 1 or (len(cl) == 2 and cl[1] == 1):
        return 'O1', 0, 0
    if len(cl) == 2:
        a, c = cl
        row = b(a) * b(c)
        osn = row
        if c in (2, 4):
            osn = b(c) * os_(a)          # Remark O7 (a is odd then)
        return 'O2', row, osn
    p, q, r = cl
    if r == 1:
        if p % 2 == 1:
            e_all = E_sum(p, q, 1, 1); sp = Sprime(p, q, 1); r5 = R5(p, q)
            assert e_all == 2 * comb(p, (p + 1) // 2) * comb(q, (q + 1) // 2)
            return 'O5o', min(r5, e_all + sp), min(sp, r5 - e_all)
        v = min(R5(p, q), II_mixed(1, p, q)[0])
        return 'O5e', v, v
    if p % 2 == 1 and q % 2 == 1 and r % 2 == 1:
        sp = Sprime(p, q, r); iii = b(p) * b(q) * b(r)
        return 'O3', E_sum(p, q, r, 1) + sp + iii, E_sum(p, q, r, 3) + sp + iii
    od = [t for t in cl if t % 2 == 1]; ev = [t for t in cl if t % 2 == 0]
    assert len(od) == 1 and len(ev) == 2
    x = od[0]; y, z = ev
    v = II_mixed(x, y, z)[0] + b(x) * b(y) * b(z)
    return 'O4', v, v

def sqrt_up(q, k=40):
    q = Fr(q)
    n = -((-q.numerator * 10 ** (2 * k)) // q.denominator)      # ceil(q * 10^(2k))
    r = isqrt(n)
    if r * r < n:
        r += 1
    return Fr(r, 10 ** k)

def dec_up(q, places=6):
    q = Fr(q)
    n = -((-q.numerator * 10 ** places) // q.denominator)
    s = '%0*d' % (places + 1, n)
    return s[:-places] + '.' + s[-places:]
