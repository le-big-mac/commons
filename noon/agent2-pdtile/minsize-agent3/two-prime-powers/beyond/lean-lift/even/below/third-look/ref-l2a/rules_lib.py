# The numbers and two row rules, written from R's final text (Statement 2 (O2), (O4), Remark O7; Statement 4 (R6), (R6''), (Rows))
# and from part 1 of text a (the hypothesis numbers).  Exact integers.  Reads T200's two files; runs nothing of anyone's.
import ast, hashlib
from math import comb
B = '/home/agent3/lean/lift-check/even/below/'
TSV = B + 't200/numbers-200-circ.tsv'; INP = B + 't200/inputs200.out'
assert hashlib.sha256(open(TSV, 'rb').read()).hexdigest() == '6768bf6d79fdb8c1c68516be8b24f9890af8559b3599db53f44b1d89b31631b3'
assert hashlib.sha256(open(INP, 'rb').read()).hexdigest() == '575c09eb77d7e19142992c2a4033edea5f5e59f250943fa45d2c421d808e2428'
tb, tos, tNP, tNU = {}, {}, {}, {}
L = open(INP, encoding='utf-8').read().split('\n')
assert L[0].startswith('T24 Given b ') and L[1].startswith('NP ') and L[2].startswith('NU ') and L[3].startswith('os ')
gb = ast.literal_eval(L[0][L[0].index('{'):]); gNP = ast.literal_eval(L[1][3:]); gNU = ast.literal_eval(L[2][3:]); gos = ast.literal_eval(L[3][3:])
for r in range(1, 18): tb[r] = gb[r]
for r in range(2, 17, 2): tNP[r] = gNP[r]
for r in range(1, 18, 2): tNU[r] = gNU[r]
for r in range(3, 14, 2): tos[r] = gos[r]
tos[15] = 3538; tos[17] = 13072
T24_OS15 = gos[15]
for ln in open(TSV, encoding='utf-8').read().split('\n'):
    if not ln or ln.startswith('#') or ln.startswith('size'): continue
    f = ln.split('\t'); r = int(f[0])
    assert (f[1] == 'even') == (r % 2 == 0)
    tb[r] = int(f[3])
    if r % 2 == 0: tNP[r] = int(f[2])
    else: tNU[r] = int(f[2]); tos[r] = int(f[7])
assert sorted(tb) == list(range(1, 201)) and sorted(tNP) == list(range(2, 201, 2)) and sorted(tNU) == list(range(1, 200, 2)) and sorted(tos) == list(range(3, 200, 2))
for r in (18, 20, 22, 24): assert tNP[r] == gNP[r]
for r in (19, 21, 23): assert tNU[r] == gNU[r]
P = {'nu_n': 16281, 'nu_d': 10**6, 'U_n': 1, 'U_d': 4, 'uc_n': 85, 'uc_d': 100}
_c = {}
def reset(**kw):
    P.update(kw); _c.clear()
def M(r):
    k = ('M', r)
    if k not in _c: _c[k] = comb(r, r // 2)
    return _c[k]
def Z(r): return M(r) if r % 2 == 0 else 0
def NP(r):
    assert r % 2 == 0
    if r <= 200: return tNP[r]
    return (P['nu_n'] * Z(r)) // P['nu_d']
def NU(r):
    if r % 2 == 0: return Z(r) + NP(r)
    if r <= 200: return tNU[r]
    k = ('NU', r)
    if k not in _c:  # floor((0.190110 + c/r) M(r)),  c = 0.85
        _c[k] = ((190110 * r * P['uc_d'] + 10**6 * P['uc_n']) * M(r)) // (10**6 * P['uc_d'] * r)
    return _c[k]
def b(r):
    if r <= 200: return tb[r]
    if r % 2 == 0: return Z(r) + (P['U_n'] * Z(r)) // P['U_d']
    return (3 * M(r)) // 4
def O(r): return b(r) - Z(r) if r % 2 == 0 else b(r)
def os_(r):
    assert r % 2 == 1
    v = tos[r] if r <= 200 else (11 * M(r)) // 20
    return min(v, O(r))
def PP(a, c):
    return (2 * O(a) * O(c) - (O(a) - os_(a)) * (O(c) - os_(c))) // 2
def II_parts(x, y, z):
    # X the class of the parity other than that of Y, Z
    def inner(yy, zz): return NU(x + yy) * min(NU(x + zz) // 2, M(zz) + NP(yy + zz) // 2, 2 ** zz)
    R6 = min(inner(y, z), inner(z, y))
    R6pp = min(NU(x + y) * M(z), NU(x + z) * M(y)) + NP(y + z) * 2 ** x
    return R6, R6pp
def row_even_mixed(x, y, z):   # x even, y, z odd >= 3: (Rows) NP(m) + min((R6),(R6'')) + Z(x) PP(y,z) + O(x) O(y) O(z)
    assert x % 2 == 0 and y % 2 == 1 and z % 2 == 1 and y >= 3 and z >= 3
    R6, R6pp = II_parts(x, y, z)
    return NP(x + y + z) + min(R6, R6pp) + Z(x) * PP(y, z) + O(x) * O(y) * O(z)
def row_odd_mixed(x, y, z):    # x odd, y, z even >= 2: (O4) NU(m) + min((R6),(R6'')) + b(x) b(y) b(z)
    assert x % 2 == 1 and y % 2 == 0 and z % 2 == 0 and y >= 2 and z >= 2
    R6, R6pp = II_parts(x, y, z)
    return NU(x + y + z) + min(R6, R6pp) + b(x) * b(y) * b(z), R6, R6pp
def dec(num, den, places=6, up=False):
    q = (num * 10 ** places) // den
    if up and (num * 10 ** places) % den: q += 1
    s = str(q).rjust(places + 1, '0')
    return s[:-places] + '.' + s[-places:]
