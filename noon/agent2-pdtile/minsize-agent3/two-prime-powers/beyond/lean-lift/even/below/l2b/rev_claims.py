# rev_claims.py -- numbers of the revision after the referees' reports (exact integers and fractions):
# rooms rounded DOWN; the rows (a, c, 1) with odd a, c with the bound for S' alone; the plan's constant of I9
# with Ubar = 1/4 and 0.2531 and over the pairs of odd classes; single rows far out (lazy numbers above 602).
import sys, time
from l2lib import *

T = load('circ', maxsize=602)
nu, U, W, V = T.nu, T.Ubar, T.Wbar, T.Vbar
PI = Fr(314159, 100000)


def down(fr, places=6):
    q = (fr.numerator * 10**places) // fr.denominator
    return '%d.%0*d' % (q // 10**places, places, q % 10**places)


def ub(r):
    return T.uA + T.uB / r


# 1. rooms rounded down
thS = max(max(Fr(T.b[r], T.Z[r]) for r in range(2, 201, 2)), 1 + U)
wS = max(max(Fr(T.b[r], T.M[r]) for r in range(1, 200, 2)), W)
vS = max(max(Fr(T.os[r], T.M[r]) for r in range(1, 200, 2)), V)
K3 = (wS * wS + 2 * wS * vS - vS * vS) / 2 + (thS - 1) * wS * wS
r2019 = sqrt_up(Fr(20, 19))
f2a = nu + ub(571) * r2019 + K3 * Fr(3, 8) * sqrt_up(Fr(2 * 573) / (PI * 101 * 471)) * r2019
f2b = nu + ub(201) * sqrt_up(Fr(2 * 2021) / (PI * 201 * 1819)) + nu * r2019 + K3 * Fr(1, 2) * sqrt_up(2 / (102 * PI)) * sqrt_up(Fr(2021 * 10, 9 * 2020))
f2b1 = nu + ub(1919) * r2019 + K3 * Fr(1, 2) * sqrt_up(2 / (102 * PI)) * sqrt_up(Fr(2021 * 10, 9 * 2020))
assert (dec(f2a), dec(f2b), dec(f2b1)) == ('0.239028', '0.076865', '0.244136')
print("rooms rounded DOWN: (f')2a %s (estimate %s); (f')2b %s (estimate %s); first form of (f')2b %s (estimate %s)"
      % (down(U - f2a), dec(f2a), down(U - f2b), dec(f2b), down(U - f2b1), dec(f2b1)))
F602 = Fam(T, 602).Ef(11, 11)
print("Ef (11,11) at 602: %s rounded up; room rounded down %s" % (dec(F602), down(U - F602)))
# 2. rows (a, c, 1), a, c odd: NU(m) + the bound for S' alone (the (O3) form of (O6); the sum over |s| >= 3 is empty)
m = 601
s = Sprime(T, 597, 3, 1)
print('601, (597,3,1): NU(m) + S\' alone = %s; with the clause for (a,c,1) %s' % (dec(Fr(T.NU[m] + s, T.M[m])), dec(Fr(T.NU[m] + odd_row(T, (597, 3, 1))[2], T.M[m]))))
cnt = 0; worst = (Fr(0), None); above = 0
for m in range(201, 602, 2):
    for c in range(1, (m - 1) // 2 + 1, 2):
        a = m - 1 - c
        if a % 2 == 0:
            continue
        cnt += 1
        sh = Fr(T.NU[m] + Sprime(T, a, c, 1), T.M[m])
        if sh > V:
            above += 1
        if sh > worst[0]:
            worst = (sh, (a, c, 1), m)
print('rows (a,c,1) with odd a, c of the odd sizes 201 to 601: %d; NU(m) + S\' above 11/20: %d; largest %s at %s of %d'
      % (cnt, above, dec(worst[0]), worst[1], worst[2]))
npz = max((Fr(T.NP[r], T.Z[r]), r) for r in range(2, 201, 2))
print('largest NP(r)/Z(r), even r <= 200: %s at %d; so 4*NP(m-1) + NP(a+1)*M(c) <= %s*(3 + 2/m)*M(m), and with ubar(201): below %s at m = 201'
      % (dec(npz[0]), npz[1], dec(max(npz[0], nu)), dec(ub(201) + max(npz[0], nu) * (3 + Fr(2, 201)))))
# 3. the plan's constant of I9
def planc(Ub):
    return (W * W + 2 * W * V - V * V) / 2 + Ub * W * W
print("(W^2 + 2WV - V^2)/2 + U*W^2: with U = 1/4: %s = %s; with U = 0.2531: %s (rounded up)" % (planc(Fr(1, 4)), down(planc(Fr(1, 4))), dec(planc(Fr(2531, 10000)))))
# over the pairs of odd classes of rows that are not heavy: each class a table size (3..199) or large (above 200)
def wv(s):
    return (W, V) if s == 'L' else (Fr(T.b[s], T.M[s]), Fr(T.os[s], T.M[s]))
pairs = []
odd = list(range(3, 200, 2))
for i, z in enumerate(odd):
    for y in odd[i:]:
        if y + z >= 202:
            pairs.append((y, z))
pairs += [('L', z) for z in odd] + [('L', 'L')]
res = []
for y, z in pairs:
    (wy, vy), (wz, vz) = wv(y), wv(z)
    res.append(((2 * wy * wz - (wy - vy) * (wz - vz)) / 2 + Fr(1, 4) * wy * wz, (y, z)))
big = sorted([r for r in res if r[0] > Fr(69, 100)], reverse=True)
print('pairs of odd classes (two table sizes with at least 202 together, or large with a table size, or two large): %d; constant above 0.69: %d: %s; largest %s; two large: %s'
      % (len(pairs), len(big), ', '.join('%s %s' % (p, dec(c)) for c, p in big), dec(max(res)[0]), down(res[-1][0])))
sys.stdout.flush()


# 4. single rows far out; the numbers of 3.0 formed only for the sizes that a row takes
class Lazy:
    def __init__(self, f):
        self.f = f; self.d = {}

    def __getitem__(self, r):
        v = self.d.get(r)
        if v is None:
            v = self.f(r); self.d[r] = v
        return v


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
# check of the lazy numbers against the integer program at 602 and 601
assert even_row(L, (388, 201, 13)) == even_row(T, (388, 201, 13)) and odd_row(L, (387, 202, 12)) == odd_row(T, (387, 202, 12))
t0 = time.time()
for m in (20000, 30000, 40000, 60000, 100000):
    out = []
    for sp in ((m - 214, 201, 13), (m - 202, 191, 11), (m - 212, 201, 11)):
        k, n = even_row(L, sp)
        assert k == 'e2o'
        out.append('%s %s' % (str(sp).replace(' ', ''), dec(Fr(L.NP[m] + n, L.M[m]))))
    print('m = %d: %s' % (m, '; '.join(out)))
    mo = m + 1
    out = []
    for sp in ((mo - 214, 202, 12), (mo - 202, 190, 12)):
        k, n, o = odd_row(L, sp)
        assert k == 'O4'
        out.append('%s %s' % (str(sp).replace(' ', ''), dec(Fr(L.NU[mo] + n, L.M[mo]))))
    print('m = %d: %s' % (mo, '; '.join(out)))
    sys.stdout.flush()
# the rows near the border of "heavy" at 30000 and 30001: the two small classes with 201 to 230 elements together, the smaller at most 41
for m in (30000, 30001):
    best = (Fr(0), None); n_rows = 0
    for z in range(2, 42):
        for t in range(201, 231):
            y = t - z
            if y < z:
                continue
            sp = (m - t, y, z)
            par = sorted(s % 2 for s in sp)
            if m % 2 == 0 and par != [0, 1, 1]:
                continue
            if m % 2 == 1 and par != [0, 0, 1]:
                continue
            if m % 2 == 1 and sp[0] % 2 == 0 and (y % 2 == 1 and z % 2 == 1):
                continue
            n_rows += 1
            if m % 2 == 0:
                k, n = even_row(L, sp); sh = Fr(L.NP[m] + n, L.M[m])
            else:
                k, n, o = odd_row(L, sp); sh = Fr(L.NU[m] + n, L.M[m])
            if sh > best[0]:
                best = (sh, sp)
    print('m = %d: rows of mixed parity with 201 to 230 elements in the two small classes, the smaller from 2 to 41: %d; largest %s at %s'
          % (m, n_rows, dec(best[0]), str(best[1]).replace(' ', '')))
print('seconds for the rows far out: %.1f' % (time.time() - t0))
print('RESULT: rev_claims done')
