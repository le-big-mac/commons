# Referee of section 5: everything modulo 3.  "3-bad at d" is tested as "E_d divides S_eps mod 3",
# E_d the polynomial whose roots are the elements of order d (common.order_poly3); the equivalence
# with the definition (vanishing at every element of order d of the closure of F_3) is checked in
# explicit fields GF(3^k), k <= 6.
import itertools, random, sys, time
from fractions import Fraction as F
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from common import *

random.seed(11)
t0 = time.time()
cnt = {}


def bump(k, n=1):
    cnt[k] = cnt.get(k, 0) + n


def fail(*a):
    print("FAIL", *a)
    sys.exit(1)


# ---- 0. identities of cyclotomic polynomials, and E_d = Phi_d mod 3
def compose_pow(poly, s):
    out = [0] * ((len(poly) - 1) * s + 1)
    for i, c in enumerate(poly):
        out[i * s] = c
    return out


for d in range(1, 81):
    if d % 3 == 0:
        continue
    assert tuple(x % 3 for x in cyclo(d)) == order_poly3(d), d
    bump('E_d = Phi_d mod 3')
    # Phi_d(X^3) = Phi_d(X) Phi_3d(X)
    assert compose_pow(list(cyclo(d)), 3) == pmul(list(cyclo(d)), list(cyclo(3 * d))), d
    bump('Phi_d(X^3) = Phi_d Phi_3d')
    # Phi_3d = Phi_d^2 mod 3
    assert [x % 3 for x in cyclo(3 * d)] == pmul(list(cyclo(d)), list(cyclo(d)), mod=3), d
    for i in range(1, 4):
        if 3 ** i * d <= 720:
            assert compose_pow(list(cyclo(3 * d)), 3 ** (i - 1)) == list(cyclo(3 ** i * d)), (d, i)
            bump('Phi_(3^i d)(X) = Phi_3d(X^(3^(i-1)))')
# the first identity does not need 3 not dividing d:
for d in [3, 6, 9, 12, 15]:
    for i in range(1, 3):
        assert compose_pow(list(cyclo(3 * d)), 3 ** (i - 1)) == list(cyclo(3 ** i * d))
print("identities:", {k: v for k, v in cnt.items()})

# ---- 1. explicit fields
fields = {}
etas = {}   # d -> list of power tables (d x k) of the elements of order d


def get_etas(d):
    if d in etas:
        return etas[d]
    k = mult_order(3, d)
    if k > 6:
        return None
    if k not in fields:
        fields[k] = GF3k(k)
    Fq = fields[k]
    els = Fq.elements_of_order(d)
    assert len(els) == phi(d)
    tabs = [Fq.power_table(x, d) for x in els]
    # the "fact": Phi_d vanishes at every element of order d ; and E_d too
    for T in tabs:
        for poly in (cyclo(d), order_poly3(d)):
            val = np.zeros(Fq.k, dtype=np.int64)
            for e, c in enumerate(poly):
                val = (val + c * T[e % d]) % 3
            assert not val.any(), d
    etas[d] = tabs
    return tabs


dlist = [d for d in range(1, 100) if d % 3 and mult_order(3, d) <= 6]
for d in dlist:
    get_etas(d)
print("explicit fields GF(3^k), k <= 6: orders d with all phi(d) elements built:", dlist)


def bad3_direct(exps, d):
    e = np.asarray(exps, dtype=np.int64)
    S = signs(len(e))
    out = np.ones(S.shape[0], dtype=bool)
    for T in get_etas(d):
        out &= ~(((S @ T[e % d]) % 3) != 0).any(axis=1)
    return out


for d in dlist:
    for _ in range(40):
        m = random.randrange(0, 8)
        base = [random.randrange(2 * d) for _ in range(3)]
        exps = [random.choice(base) if random.random() < 0.7 else random.randrange(3 * d) for _ in range(m)]
        if not (bad3_direct(exps, d) == bad3_at(exps, d)).all():
            fail('bad3 direct vs E_d', exps, d)
        bump('3-bad: definition (all roots, explicit field) against E_d | S mod 3')
    if d <= 20:
        for m in range(0, 4):
            for ms in multisets(d, m):
                if not (bad3_direct(ms, d) == bad3_at(ms, d)).all():
                    fail('bad3 direct vs E_d', ms, d)
                bump('3-bad: definition (all roots, explicit field) against E_d | S mod 3')

# ---- 2. Lemma (reduction modulo 3): bad at 3^i d  =>  3-bad at d
nb = 0
for (i, d, mmax) in [(0, 1, 6), (0, 2, 6), (0, 4, 5), (0, 5, 5), (0, 7, 5), (0, 8, 5), (0, 10, 4), (0, 14, 4), (0, 16, 4),
                     (0, 20, 4), (1, 1, 7), (1, 2, 6), (1, 4, 5), (1, 5, 4), (1, 7, 4), (1, 8, 4), (1, 10, 4),
                     (2, 1, 6), (2, 2, 5), (2, 4, 3), (2, 5, 3), (3, 1, 4), (3, 2, 3), (1, 16, 3), (4, 1, 2)]:
    D = 3 ** i * d
    for m in range(0, mmax + 1):
        for ms in multisets(D, m):
            bz = bad_at(ms, D)
            b3 = bad3_at(ms, d)
            if (bz & ~b3).any():
                fail('lemma mod3', ms, i, d)
            nb += int(bz.sum())
            bump('Lemma mod 3: multisets on Z_(3^i d), all signings')
for _ in range(1500):
    i = random.randrange(0, 4)
    d = random.choice([1, 2, 4, 5, 7, 8, 10, 11, 13, 14])
    D = 3 ** i * d
    if D > 300:
        continue
    m = random.randrange(1, 9)
    base = [random.randrange(D) for _ in range(2)]
    step = D // random.choice([x for x in divisors(D)])
    exps = [(random.choice(base) + step * random.randrange(D)) % D + D * random.randrange(3) for _ in range(m)]
    bz = bad_at(exps, D)
    if (bz & ~bad3_at(exps, d)).any():
        fail('lemma mod3 random', exps, i, d)
    nb += int(bz.sum())
    bump('Lemma mod 3: structured random exponents below 3D')
print("Lemma mod 3 holds; signings bad at 3^i d met in total:", nb, " t =", round(time.time() - t0))

# ---- 3. flatness, step-down, pivots modulo 3 (p = 2, 5, 7, 11, 13), by (p, i, d)
nflat = 0
nstep = 0
npiv = 0
pivtight = 0
byp = {}


def slices_test(exps, p, i, d):
    global nflat, nstep, npiv, pivtight
    D = p ** i * d
    m = len(exps)
    e = np.asarray(exps, dtype=np.int64)
    S = signs(m)
    b3 = bad3_at(exps, D)
    nb3 = int(b3.sum())
    lv = live(exps, p, i)
    if lv:
        rk = rank(exps, p, i)
        if nb3 * 2 ** ((p - 1) * rk) > 2 ** m:
            fail('pivots3', exps, p, i, d, nb3, rk)
        npiv += 1
        pivtight += (nb3 * 2 ** ((p - 1) * rk) == 2 ** m)
        byp[(p, 'pivots: live cases')] = byp.get((p, 'pivots: live cases'), 0) + 1
    else:
        if (b3 & ~bad3_at(exps, D // p)).any():
            fail('stepdown3', exps, p, i, d)
        nstep += nb3
        byp[(p, 'step-down: 3-bad signings')] = byp.get((p, 'step-down: 3-bad signings'), 0) + nb3
    if nb3 and get_etas(d) is not None:
        Sb = S[b3]
        M, L = p ** i, p ** (i - 1)
        for T in get_etas(d):
            vals = T[e % d]
            sums = []
            for r in range(M):
                idx = np.nonzero(e % M == r)[0]
                sums.append((Sb[:, idx] @ vals[idx]) % 3 if len(idx) else np.zeros((Sb.shape[0], vals.shape[1]), dtype=np.int64))
            for r in range(L):
                for t in range(1, p):
                    if (sums[r] != sums[r + t * L]).any():
                        fail('flat3', exps, p, i, d)
        nflat += nb3
        byp[(p, 'flatness: 3-bad signings')] = byp.get((p, 'flatness: 3-bad signings'), 0) + nb3


jobs = [(2, 1, 1, 7), (2, 2, 1, 6), (2, 3, 1, 5), (2, 4, 1, 4), (2, 1, 5, 5), (2, 2, 5, 4), (2, 3, 5, 3), (2, 1, 7, 4),
        (2, 2, 7, 3), (2, 1, 11, 3), (2, 1, 13, 3), (2, 1, 25, 3), (2, 1, 35, 3),
        (5, 1, 1, 7), (5, 2, 1, 4), (5, 1, 2, 5), (5, 1, 4, 4), (5, 1, 8, 3), (5, 1, 7, 3), (5, 1, 14, 3),
        (7, 1, 1, 7), (7, 1, 2, 4), (7, 1, 4, 3), (7, 1, 5, 3), (7, 2, 1, 3), (11, 1, 1, 4), (13, 1, 1, 4), (11, 1, 2, 3)]
for (p, i, d, mmax) in jobs:
    D = p ** i * d
    for m in range(0, mmax + 1):
        for ms in multisets(D, m):
            slices_test(ms, p, i, d)
            bump('slices mod 3 (flat, step-down, pivots): multisets on Z_(p^i d), all signings')
    if time.time() - t0 > 250:
        print("time guard in slices at", (p, i, d))
        break
# larger m with live levels of p = 5, 7 (needs m >= p): random structured
for _ in range(2500):
    if time.time() - t0 > 300:
        break
    p, i, d = random.choice([(5, 1, 1), (5, 1, 2), (5, 1, 4), (5, 2, 1), (7, 1, 1), (7, 1, 2), (5, 1, 7), (7, 1, 5), (2, 2, 5),
                             (2, 3, 5), (2, 1, 35), (2, 2, 7), (5, 2, 2), (5, 1, 8), (2, 4, 5), (2, 5, 1), (2, 3, 7)])
    D = p ** i * d
    m = random.randrange(p, p + 5) if p > 2 else random.randrange(2, 10)
    c0 = random.randrange(D)
    exps = [(c0 + (D // p) * random.randrange(p) + (D * random.randrange(2) if random.random() < 0.2 else 0)
             + (random.randrange(D) if random.random() < 0.15 else 0)) for _ in range(m)]
    slices_test(exps, p, i, d)
    bump('slices mod 3: structured random exponents')
print("by prime:", sorted(byp.items()))
print("flatness mod 3: 3-bad signings checked at every root of order d:", nflat,
      "; step-down: 3-bad signings at a level not live:", nstep,
      "; pivots: cases with the level live:", npiv, "of which the bound is attained:", pivtight, " t =", round(time.time() - t0))

# ---- 4. sum3, ladder, the proposition for 3 not dividing n
def b_(u):
    r = 1
    for p in range(5, 2 * u + 2):
        if all(p % q for q in range(2, int(p ** 0.5) + 1)):
            r *= 1 + (2 * u) // (p - 1)
    return r


W40 = sum(F(b_(u) - b_(u - 1), 4 ** u) for u in range(1, 41))


def Tm(m):
    return (2 ** m + 2 * (-1) ** m) // 3


def split2(n):
    K = 0
    while n % 2 == 0:
        n //= 2
        K += 1
    return K, n


nprop = 0
nDst = 0
proptight = {}


def prop_test(exps, n):
    global nprop, nDst
    m = len(exps)
    S = signs(m)
    K, N = split2(n)
    b1 = bad3_at(exps, 1)
    if not (b1 == ((S.sum(axis=1) % 3) == 0)).all() or int(b1.sum()) != Tm(m):
        fail('sum3', exps)
    per = {dd: bad3_at(exps, dd) for dd in divisors(n)}
    # ladder for every odd t | N
    for t in divisors(N):
        lad = np.zeros(2 ** m, dtype=bool)
        for j in range(K + 1):
            lad |= per[2 ** j * t]
            if int(lad.sum()) > 2 * int(per[t].sum()):
                fail('ladder3', exps, t, j)
    union = np.zeros(2 ** m, dtype=bool)
    for dd in per:
        union |= per[dd]
    Ds = Dstar(exps, N)
    # (i) descent at each j
    for j in range(K + 1):
        target = per[2 ** j].copy()
        for t2 in Ds:
            target |= per[2 ** j * t2]
        for t in divisors(N):
            if (per[2 ** j * t] & ~target).any():
                fail('descent (i)', exps, n, j, t)
    # (ii)
    for t in Ds:
        if m < 5:
            fail('(ii) m >= 5', exps, n)
        ft = flat(exps, t)
        if ft <= 1 or gcd(ft, 6) != 1:
            fail('(ii) flat', exps, n, t)
        if int(per[t].sum()) * 2 ** mu(ft) > 2 ** m:
            fail('(ii) count', exps, n, t)
    if len(set(flat(exps, t) for t in Ds)) != len(Ds):
        fail('flat injective', exps, n)
    c = int(union.sum())
    if c > 2 * Tm(m) + 2 * sum(int(per[t].sum()) for t in Ds):
        fail('(16)', exps, n)
    if m >= 3:
        if m <= 4 and c > 2 * Tm(m):
            fail('prop m<=4', exps, n, c)
        if m >= 5 and c > 2 * Tm(m) + 2 * W40 * 2 ** m:
            fail('prop m>=5', exps, n, c)
        if m <= 4 and c == 2 * Tm(m):
            proptight[m] = proptight.get(m, 0) + 1
        nprop += 1
        nDst += bool(Ds)


for (n, mmax) in [(1, 9), (2, 8), (4, 7), (5, 8), (7, 7), (8, 6), (10, 7), (14, 5), (16, 5), (20, 5), (11, 5), (13, 5),
                  (25, 4), (22, 4), (28, 3), (32, 3), (35, 3), (40, 3), (26, 3), (50, 3), (56, 3)]:
    for m in range(0, mmax + 1):
        for ms in multisets(n, m):
            prop_test(ms, n)
            bump('sum3, ladder, descent, (ii), (16), proposition: multisets on Z_n (3 not dividing n), all signings')
    if time.time() - t0 > 470:
        print("time guard in the proposition at n =", n)
        break
for _ in range(1500):
    if time.time() - t0 > 530:
        break
    n = random.choice([10, 20, 40, 25, 50, 35, 70, 14, 28, 100, 140, 175, 350])
    p = random.choice([q for q in (5, 7) if n % q == 0])
    m = random.randrange(p, 10)
    c0 = random.randrange(n)
    exps = [(c0 + (n // p) * random.randrange(p) + (random.randrange(n) if random.random() < 0.2 else 0)
             + n * random.randrange(2)) for _ in range(m)]
    prop_test(exps, n)
    bump('proposition: structured random exponents (live levels of 5 or 7)')
print("sum3, ladder, descent (i), (ii), count (16), proposition: all hold. cases with m >= 3:", nprop,
      "; of these with D*(N) not empty:", nDst, "; bound 2T_m attained (m: cases):", proptight)
for k, v in cnt.items():
    print("  ", k, ":", v)
print("seconds:", round(time.time() - t0))
