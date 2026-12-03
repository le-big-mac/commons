# fin_claims.py -- look-ups and numbers for the last replacements (after the three second reports)
import re, sys, time
from l2lib import *

B = '/home/agent3/lean/lift-check/even/below/'
t200 = open(B + 't200/result.final.md').read().replace('\n', ' ')
l1 = open(B + 'l1/result.final.md').read().replace('\n', ' ')
T = load('circ', maxsize=602)
nu, U, W, V = T.nu, T.Ubar, T.Wbar, T.Vbar
# 1. the seventeen numbers b(1..17) in T200's final text, each as a separate number
print('--- 1. b(1), ..., b(17) as separate numbers in T200 final (count; first surroundings)')
for r in range(1, 18):
    v = str(T.b[r])
    hits = [m.start() for m in re.finditer(r'(?<![0-9.,])' + v + r'(?![0-9])', t200)]
    ctx = t200[max(0, hits[0] - 45): hits[0] + len(v) + 25] if hits and len(v) >= 3 else ''
    print('b(%d) = %s: %d%s' % (r, v, len(hits), ('  | ' + ctx) if ctx else ''))
for stem in ('b(5)', '8·b(', 'T24 Given b', 'inputs200', '0, 2, 2, 6, 8, 22'):
    print('stem %r in T200 final: %d' % (stem, t200.count(stem)))
i = t200.find('b(5)')
print('  first b(5): ', t200[max(0, i - 80): i + 60])
# 2. L1's "Given" lines and its sentences
print('--- 2. L1 final')
for st in ('**Statement 1 (B1).**', '**Statement 2 (B2).**', '**Statement 3 (B3).**', '**Statement 4 (B4).**'):
    i = l1.find(st); print(l1[i: i + 190])
i = l1.find('one classical fact'); print('classical fact (found %d): ' % l1.count('one classical fact'), l1[i - 30: i + 160])
qq = 'U(r)/M(r) ≤ 0.190110 + 0.8197/r for every odd r ≥ 201, and 0.190110 + 0.8196/r fails at r = 201'
i6 = l1.find('**Statement 6 (Lemma Uo).**'); i7 = l1.find('**Statement 7')
print('the (ii\') words: %d times; inside Statement 6 itself: %d; before part 1: %d' % (l1.count(qq), l1[i6:i7].count(qq), l1[:l1.find('## 1.')].count(qq)))
j = l1[i6:i7].find('(ii′)'); print('  Statement 6 (ii\') as stated: ', l1[i6:i7][j: j + 330])
i = l1.find('At short second looks the two referees required'); print(l1[i: i + 170])
i = t200.find('the text as revised (`result.as-at-second-look.md`)'); print(t200[i: i + 330])
sys.stdout.flush()
# 3. rows of three odd classes, each at least three, whose row's number is above 11/20 (odd m, 201 to 601)
print('--- 3. rows of three odd classes of at least three with the row above 11/20')
n_rows = 0; above = {}; worst_os = (Fr(0), None)
for m in range(201, 602, 2):
    for z in range(3, m // 3 + 1, 2):
        for y in range(z, (m - z) // 2 + 1, 2):
            sp = (m - y - z, y, z)
            if sp[0] % 2 == 0:
                continue
            n_rows += 1
            k, n, o = odd_row(T, sp)
            assert k == 'O3'
            if 20 * (T.NU[m] + n) > 11 * T.M[m]:
                above.setdefault((y, z), []).append(m)
                sh = Fr(T.NU[m] + o, T.M[m])
                assert sh <= V
                if sh > worst_os[0]:
                    worst_os = (sh, (sp, m))
print('rows of three odd classes of at least three, odd m from 201 to 601: %d; with the row\'s number above 11/20: %d' % (n_rows, sum(len(v) for v in above.values())))
for key in sorted(above):
    ms = above[key]
    print('  small classes %s: at %d sizes, from %d to %d; ' % (key, len(ms), ms[0], ms[-1]))
print('  the largest number of (O6) among them: %s at %s' % (dec(worst_os[0]), worst_os[1]))
k, n, o = odd_row(T, (595, 3, 3))
print('  601, (595,3,3): row %s; number of (O6) %s' % (dec(Fr(T.NU[601] + n, T.M[601])), dec(Fr(T.NU[601] + o, T.M[601]))))
sys.stdout.flush()


class Lazy:
    def __init__(self, f):
        self.f = f; self.d = {}

    def __getitem__(self, r):
        v = self.d.get(r)
        if v is None:
            v = self.f(r); self.d[r] = v
        return v


def ub(r):
    return T.uA + T.uB / r


L = Tab()
L.M = Lazy(lambda r: T.M[r] if r <= 602 else comb(r, r // 2))
L.Z = Lazy(lambda r: L.M[r] if r % 2 == 0 else 0)
L.NP = Lazy(lambda r: T.NP[r] if r <= 200 else (nu.numerator * L.Z[r]) // nu.denominator)
def _nu(r):
    if r <= 200:
        return T.NU[r]
    if r % 2 == 0:
        return L.Z[r] + L.NP[r]
    u = ub(r)
    return (u.numerator * L.M[r]) // u.denominator
L.NU = Lazy(_nu)
L.O = Lazy(lambda r: T.O[r] if r <= 200 else ((L.Z[r] // 4) if r % 2 == 0 else (3 * L.M[r]) // 4))
L.b = Lazy(lambda r: T.b[r] if r <= 200 else (L.Z[r] + L.O[r] if r % 2 == 0 else L.O[r]))
L.os = Lazy(lambda r: T.os[r] if r <= 200 else (11 * L.M[r]) // 20)
L.C = {}
L.iterE = True
# the row (m - 6, 3, 3) far out
for m in (1001, 10001, 100001):
    k, n, o = odd_row(L, (m - 6, 3, 3))
    print('  %d, (%d,3,3): row %s; number of (O6) %s' % (m, m - 6, dec(Fr(L.NU[m] + n, L.M[m])), dec(Fr(L.NU[m] + o, L.M[m]))))
sys.stdout.flush()
# 4. the rows (a, c, 1), odd a, c: exact NU + S', the hand chain, and the clause against S' alone
print('--- 4. rows (a, c, 1) with odd a, c')
npz = max(Fr(T.NP[r], T.Z[r]) for r in range(2, 201, 2))
assert dec(npz) == '0.023338'
K = Fr(23338, 10**6)
less = 0; tot = 0
for m in range(201, 602, 2):
    for c in range(1, (m - 1) // 2 + 1, 2):
        a = m - 1 - c
        tot += 1
        s = Sprime(T, a, c, 1)
        cl = R5(T, a, c) - 2 * comb(a, (a + 1) // 2) * comb(c, (c + 1) // 2)
        if cl < s:
            less += 1
print('odd sizes 201 to 601: rows %d; the clause for (a, c, 1) gives less than the bound for S\' alone in %d' % (tot, less))
for m, cs in ((201, None), (601, None), (2001, None), (10001, None), (100001, (1, 3, 5, 7, 9, 11, 13))):
    cs = cs or range(1, (m - 1) // 2 + 1, 2)
    e1 = e2 = Fr(0); nrow = 0; chain_ok = True
    for c in cs:
        a = m - 1 - c
        nrow += 1
        s = Sprime(L, a, c, 1)
        h = 4 * L.NP[m - 1] + L.NP[a + 1] * L.M[c]
        if s > h or Fr(h, L.M[m]) > K * (3 + Fr(2, m)):
            chain_ok = False
        e1 = max(e1, Fr(L.NU[m] + s, L.M[m])); e2 = max(e2, Fr(L.NU[m] + h, L.M[m]))
    e3 = Fr(L.NU[m], L.M[m]) + K * (3 + Fr(2, m))
    print('m = %d: rows %d; largest exact NU + S\' %s; largest NU + 4NP(m-1) + NP(a+1)M(c) %s; NU/M + 0.023338(3 + 2/m) %s; chain holds at every row: %s'
          % (m, nrow, dec(e1), dec(e2), dec(e3), chain_ok))
    sys.stdout.flush()
# 5. the pairs of odd classes: above 0.6849
def wv(s):
    return (W, V) if s == 'L' else (Fr(T.b[s], T.M[s]), Fr(T.os[s], T.M[s]))
odd = list(range(3, 200, 2))
pairs = [(y, z) for i, z in enumerate(odd) for y in odd[i:] if y + z >= 202] + [('L', z) for z in odd] + [('L', 'L')]
res = []
for y, z in pairs:
    (wy, vy), (wz, vz) = wv(y), wv(z)
    res.append(((2 * wy * wz - (wy - vy) * (wz - vz)) / 2 + Fr(1, 4) * wy * wz, (y, z)))
a6849 = sorted([r for r in res if r[0] > Fr(6849, 10000)], reverse=True)
print('--- 5. pairs %d; above 0.6849: %d: %s; above 0.69: %d' % (len(pairs), len(a6849), ', '.join('%s %s' % (p, dec(c)) for c, p in a6849), sum(1 for r in res if r[0] > Fr(69, 100))))
# 6. the two referees' reading of the limit, as arithmetic: R -> 1, ubar -> 0.190110, (R6'') left out, the numbers of 3.0 without rounding
def num(r):
    "(b, os, NP or None, M, Z) of a small class or pair, as fractions (the bounds of 3.0 without the integer parts above 200)"
    if r <= 200:
        return Fr(T.b[r]), (Fr(T.os[r]) if r % 2 else None), (Fr(T.NP[r]) if r % 2 == 0 else None)
    M = comb(r, r // 2)
    if r % 2 == 0:
        return (1 + U) * M, None, nu * M
    return W * M, V * M, None
def lim_even(y, z):       # the family (m - y - z, y, z), y, z odd, of an even m
    by, osy, _ = num(y); bz, osz, _ = num(z); NPt = num(y + z)[2]
    ky = min(1, (comb(y, y // 2) + NPt / 2) / 2**y); kz = min(1, (comb(z, z // 2) + NPt / 2) / 2**z)
    pp = by * bz - (by - osy) * (bz - osz) / 2
    return nu + T.uA * min(ky, kz) + (pp + U * by * bz) / 2**(y + z)
def lim_odd(y, z):        # the family (m - y - z, y, z), y, z even, of an odd m
    by = num(y)[0]; bz = num(z)[0]; NPt = num(y + z)[2]
    ky = min(1, (comb(y, y // 2) + NPt / 2) / 2**y); kz = min(1, (comb(z, z // 2) + NPt / 2) / 2**z)
    return T.uA + T.uA * min(ky, kz) + W * by * bz / 2**(y + z)
print('--- 6. the limit reading as arithmetic (rounded up): even (201,13) %s; (191,11) %s; (201,11) %s; odd (202,12) %s; (190,12) %s'
      % (dec(lim_even(201, 13)), dec(lim_even(191, 11)), dec(lim_even(201, 11)), dec(lim_odd(202, 12)), dec(lim_odd(190, 12))))
k, n = even_row(L, (99786, 201, 13)); k2, n2, o2 = odd_row(L, (99787, 202, 12))
print('rows above that arithmetic: (99786,201,13) of 100000 by %s; (99787,202,12) of 100001 by %s'
      % (dec(Fr(L.NP[100000] + n, L.M[100000]) - lim_even(201, 13)), dec(Fr(L.NU[100001] + n2, L.M[100001]) - lim_odd(202, 12))))
print('RESULT: fin_claims done')
