"""Corollaries 2, 3 (i) and 4 (i) on composite odd moduli, signing by signing, exact (integer reduction modulo Phi_d).
usage: test_cor.py no3 seed count rmax | with3 seed count rmax | self
For a decoration D on Z_L:  every v_d (d | L) for every signing; then
 (C2) for each prime q >= 5 dividing L: E #{distinct v = v_(q^i), i >= 1, v != v_1, v = r mod 2} < kappa_q, other parity <= 2^-(q-2)
 (C3) #V_same <= 1 + sum_q n_q + #{d > 1 not a power of a prime of Q : v_d new at d, v_d = r mod 2}, Q = the primes >= 5 of L (also with Q = {5} alone)
 (C4) (3 | L, n_1, n_2 in {2, 4}) #V_same(D) <= 1 + [v_3 exists, != v_1] + sum_q n_q + #{d: 9 not | d, d != 1, 3, not a power of q in Q, new, parity}
        + [sigma(D_1) = sigma(D_2) = 0] (#V_same(D') - 1)"""
import sys, random, time
import numpy as np
from fractions import Fraction as Fr
from core import signs, kappa, floatcheck, K_of
t0 = time.time()

def divisors(L): return [d for d in range(1, L + 1) if L % d == 0]
def prime_factors(n):
    out = []; p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    if n > 1: out.append(n)
    return out
_phi = {}
def cyclo(d):
    """coefficients of Phi_d, lowest first (integers)."""
    if d in _phi: return _phi[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            den = cyclo(e); q = [0] * (len(num) - len(den) + 1); num = num[:]
            for k in range(len(q) - 1, -1, -1):
                c = num[k + len(den) - 1]; q[k] = c
                for i, b in enumerate(den): num[k + i] -= c * b
            assert all(x == 0 for x in num[:len(den) - 1]); num = q
    _phi[d] = num; return num

def all_values(S, D, L):
    """S: (N, r) signs; returns {d: (exists, value)} for all d | L (value = v_d where it exists)."""
    N = S.shape[0]; out = {}
    for d in divisors(L):
        M = np.zeros((len(D), d), dtype=np.int64)
        for k, b in enumerate(D): M[k, b % d] = 1
        C = S.astype(np.int64) @ M
        ph = np.array(cyclo(d), dtype=np.int64); deg = len(ph) - 1
        for k in range(d - 1, deg - 1, -1):
            c = C[:, k].copy()
            C[:, k - deg:k + 1] -= c[:, None] * ph[None, :]
        ex = (C[:, 1:deg] == 0).all(axis=1) if deg > 1 else np.ones(N, dtype=bool)
        out[d] = (ex, -C[:, 0])
    return out

def count_same(vals, ds, r, exclude=None):
    """per signing: number of distinct values = r mod 2 among v_d, d in ds (ascending); exclude: an array of values not to count."""
    N = len(next(iter(vals.values()))[0]); cnt = np.zeros(N, dtype=np.int64); cnt_o = np.zeros(N, dtype=np.int64)
    for i, d in enumerate(ds):
        ex, v = vals[d]
        first = ex.copy()
        for e in ds[:i]:
            first &= ~(vals[e][0] & (vals[e][1] == v))
        if exclude is not None: first &= (v != exclude)
        par = ((v - r) % 2 == 0)
        cnt += first & par; cnt_o += first & ~par
    return cnt, cnt_o

def new_at(vals, d):
    ex, v = vals[d]; new = ex.copy()
    for p in prime_factors(d):
        e = d // p
        new &= ~(vals[e][0] & (vals[e][1] == v))
    return new

stats = dict(n=0, fail=0, c3pos=0, c3eq=0, nqpos=0, c4=0, c4eq=0, maxnq={}, moduli={}, compnew=0)
def check(D, L, with3):
    r = len(D); S = signs(r); N = S.shape[0]
    vals = all_values(S, D, L); ds = divisors(L)
    v1 = vals[1][1]
    same, _ = count_same(vals, ds, r)
    stats['n'] += 1; stats['moduli'][L] = stats['moduli'].get(L, 0) + 1
    Q = [q for q in prime_factors(L) if q >= 5]
    nq = {}
    for q in Q:
        pw = [d for d in ds if d > 1 and prime_factors(d) == [q]]
        a, b = count_same(vals, pw, r, exclude=v1)
        nq[q] = a
        Ea = Fr(int(a.sum()), N); Eb = Fr(int(b.sum()), N)
        if not (Ea < kappa(q) and Eb <= Fr(1, 2 ** (q - 2))):
            stats['fail'] += 1; print("FAIL C2", L, sorted(D), q, Ea, Eb, flush=True)
        if Ea > 0: stats['nqpos'] += 1
        stats['maxnq'][q] = max(stats['maxnq'].get(q, Fr(0)), Ea)
    newpar = {d: new_at(vals, d) & ((vals[d][1] - r) % 2 == 0) for d in ds if d > 1}
    for QQ in ([Q, Q[:1]] if len(Q) > 1 else [Q]):
        rhs = np.ones(N, dtype=np.int64)
        for q in QQ: rhs += nq[q]
        comp = np.zeros(N, dtype=np.int64)
        for d in ds:
            if d > 1 and not (len(prime_factors(d)) == 1 and prime_factors(d)[0] in QQ): comp += newpar[d]
        rhs += comp
        if not (same <= rhs).all():
            stats['fail'] += 1; print("FAIL C3", L, sorted(D), QQ, flush=True)
        if QQ is Q:
            if comp.any(): stats['compnew'] += 1
            if (same == rhs).all(): stats['c3eq'] += 1
    if with3 and L % 3 == 0:
        D1 = [k for k, b in enumerate(D) if b % 3 == 1]; D2 = [k for k, b in enumerate(D) if b % 3 == 2]; D0 = [k for k, b in enumerate(D) if b % 3 == 0]
        if len(D1) in (2, 4) and len(D2) in (2, 4):
            Dp = [D[k] // 3 for k in D0]
            if Dp:
                vp = all_values(S[:, D0], Dp, L // 3)
                samep, _ = count_same(vp, divisors(L // 3), len(Dp))
            else:
                samep = np.ones(N, dtype=np.int64)
            z = (S[:, D1].sum(axis=1) == 0) & (S[:, D2].sum(axis=1) == 0)
            rhs = 1 + (vals[3][0] & (vals[3][1] != v1)).astype(np.int64)
            for q in Q: rhs += nq[q]
            for d in ds:
                if d % 9 and d not in (1, 3) and not (len(prime_factors(d)) == 1 and prime_factors(d)[0] in Q): rhs += newpar[d]
            rhs += z * (samep - 1)
            stats['c4'] += 1
            if not (same <= rhs).all():
                stats['fail'] += 1; print("FAIL C4", L, sorted(D), flush=True)
            if same.sum() == rhs.sum(): stats['c4eq'] += 1

def gen_no3(rng, rmax):
    L = rng.choice([35, 35, 175, 55, 245, 385, 25, 125, 49, 65, 275])
    kind = rng.choice(['rand', 'few', 'pairs', 'singles', 'chains', 'overlay'])
    Q = prime_factors(L)
    if kind == 'rand': D = [rng.randrange(L) for _ in range(rng.randint(2, rmax))]
    elif kind == 'few':
        xs = [rng.randrange(L) for _ in range(rng.randint(2, 5))]; D = [rng.choice(xs) for _ in range(rng.randint(2, rmax))]
    elif kind == 'pairs': D = [x for x in (rng.randrange(L) for _ in range(rng.randint(1, rmax // 2))) for _ in range(2)]
    elif kind == 'singles':   # one element in each nonzero class of each prime, multiples of the other primes
        D = []
        for q in Q:
            m = L // q if rng.random() < .7 else 1
            for t in range(1, q):
                x = next(x for x in (rng.randrange(L) for _ in range(10 ** 6)) if x % q == t and (m == 1 or all(x % qq == 0 for qq in Q if qq != q)))
                D.append(x)
    elif kind == 'chains':    # pairs in the nonzero classes of one prime (multiples of the others or free), then a few more elements
        q = rng.choice(Q); free = rng.random() < .5; D = []
        for t in range(1, q):
            x = next(x for x in (rng.randrange(L) for _ in range(10 ** 6)) if x % q == t and (free or all(x % qq == 0 for qq in Q if qq != q)))
            D += [x, x]
        D += [rng.randrange(L) for _ in range(rng.randint(0, 3))]
    else:                     # pairs for the least prime, all in one nonzero class of the next prime, pairs in its other classes
        q = Q[0]; D = []
        if len(Q) < 2: return gen_no3(rng, rmax)
        q2 = Q[1]; A = rng.randrange(1, q2)
        for t in range(1, q):
            x = next(x for x in (rng.randrange(L) for _ in range(10 ** 6)) if x % q == t and x % q2 == A)
            D += [x, x]
        for Bc in range(1, q2):
            if Bc != A and len(D) + 2 <= rmax:
                x = next(x for x in (rng.randrange(L) for _ in range(10 ** 6)) if x % q == 0 and x % q2 == Bc)
                D += [x, x]
    return D[:rmax], L

def gen_with3(rng, rmax):
    L = rng.choice([15, 45, 45, 75, 105, 135, 225, 315, 165])
    D = []
    for t in (1, 2):
        n = rng.choice([2, 2, 4]); how = rng.choice(['one', 'spread', 'pairs'])
        if how == 'one':
            x = next(x for x in (rng.randrange(L) for _ in range(10 ** 6)) if x % 3 == t); D += [x] * n
        elif how == 'pairs':
            for _ in range(n // 2):
                x = next(x for x in (rng.randrange(L) for _ in range(10 ** 6)) if x % 3 == t); D += [x, x]
        else:
            D += [next(x for x in (rng.randrange(L) for _ in range(10 ** 6)) if x % 3 == t) for _ in range(n)]
    left = rmax - len(D)
    kind = rng.choice(['rand', 'pairs', 'pairs5', 'singles', 'none', 'few'])
    M = L // 3
    if kind == 'rand': Dp = [rng.randrange(M) for _ in range(rng.randint(1, left))]
    elif kind == 'few':
        xs = [rng.randrange(M) for _ in range(3)]; Dp = [rng.choice(xs) for _ in range(rng.randint(1, left))]
    elif kind == 'pairs': Dp = [x for x in (rng.randrange(M) for _ in range(rng.randint(1, left // 2))) for _ in range(2)]
    elif kind == 'pairs5':
        q = rng.choice([q for q in prime_factors(L) if q >= 5]); Dp = []
        for t in range(1, q):
            if len(Dp) + 2 <= left:
                x = next(x for x in (rng.randrange(M) for _ in range(10 ** 6)) if x % q == t); Dp += [x, x]
    elif kind == 'singles':
        q = rng.choice([q for q in prime_factors(L) if q >= 5]); Dp = []
        for t in range(1, q):
            if len(Dp) + 1 <= left: Dp.append(next(x for x in (rng.randrange(M) for _ in range(10 ** 6)) if x % q == t))
    else: Dp = []
    return D + [3 * x for x in Dp], L

mode = sys.argv[1]
if mode == 'self':
    rng = random.Random(5); bad = 0; n = 0
    for _ in range(40):          # against the class-sum program on prime powers and against floating point on composite moduli
        p, a = rng.choice([(5, 1), (5, 2), (7, 1), (3, 2), (5, 3)]); L = p ** a
        D = [rng.randrange(L) for _ in range(rng.randint(1, 9))]; S = signs(len(D))
        vals = all_values(S, D, L); same, oth = count_same(vals, divisors(L), len(D))
        if (Fr(int(same.sum()), len(same)), Fr(int(oth.sum()), len(same))) != K_of(D, p, a): bad += 1
        n += 1
    for _ in range(60):
        L = rng.choice([15, 35, 45, 105, 175, 55]); D = [rng.randrange(L) if rng.random() < .5 else rng.choice([5, 7, 10, 14, 15, 21, 25, 1]) % L for _ in range(rng.randint(1, 8))]
        S = signs(len(D)); vals = all_values(S, D, L); r = len(D)
        same, oth = count_same(vals, divisors(L), r)
        import cmath
        from itertools import product
        ts = to = 0
        for eps in product((1, -1), repeat=r):
            vs = set()
            for d in divisors(L):
                z = cmath.exp(2j * cmath.pi / d); qv = sum(e * z ** (b % d) for e, b in zip(eps, D))
                if abs(qv.imag) < 1e-9 and abs(qv.real - round(qv.real)) < 1e-9: vs.add(-round(qv.real))
            ts += sum(1 for v in vs if (v - r) % 2 == 0); to += sum(1 for v in vs if (v - r) % 2)
        if (int(same.sum()), int(oth.sum())) != (ts, to): bad += 1; print("DIFF", L, D)
        n += 1
    S = signs(10); D = [7, 14, 21, 28, 5, 10, 15, 20, 25, 30]; vals = all_values(S, D, 35); same, _ = count_same(vals, divisors(35), 10)
    print("self-check: %d decorations (40 on prime powers against core.py, 60 on composite moduli against floating point): %d differences; ten single elements on Z_35: K_same = %s" % (n, bad, Fr(int(same.sum()), 1024)))
elif mode in ('no3', 'with3'):
    seed, count, rmax = map(int, sys.argv[2:5]); rng = random.Random(seed)
    for k in range(count):
        D, L = gen_no3(rng, rmax) if mode == 'no3' else gen_with3(rng, rmax)
        if D: check(D, L, mode == 'with3')
        if time.time() - t0 > 760: print("stopped by the clock"); break
    print("%s seed %d, at most %d elements: decorations %d, failures %d; by modulus %s; (C2) with a positive count at the powers of a prime >= 5: %d pairs of a decoration and a prime, largest expectation by prime %s; "
          "(C3): with a new value of the parity of r at a divisor that is not a power of a prime >= 5: %d; equality for every signing: %d; (C4) decorations with small layers: %d, equal expectations: %d; %.0f s"
          % (mode, seed, rmax, stats['n'], stats['fail'], dict(sorted(stats['moduli'].items())), stats['nqpos'], {q: str(v) for q, v in sorted(stats['maxnq'].items())}, stats['compnew'], stats['c3eq'], stats['c4'], stats['c4eq'], time.time() - t0), flush=True)

def prod_test(seed, count):
    """Corollary 5: side-by-side products on coprime prime powers (primes >= 5): K_same(D) <= Ks1*Ks2 + Ko1*Ko2 <= (1+kappa_1)(1+kappa_2)."""
    rng = random.Random(seed); fails = 0; n = 0; best = Fr(0); arg = None; eq = 0; psi_max = Fr(0)
    def single(q, a, cap):
        L = q ** a; kind = rng.choice(['pairs', 'singles', 'rand', 'pairs+', 'few', 'singles0'])
        if kind == 'pairs': D = [t for t in range(1, q) for _ in range(2)]
        elif kind == 'singles': D = list(range(1, q))
        elif kind == 'singles0': D = list(range(1, q)) + [0] * rng.randint(1, 2)
        elif kind == 'pairs+': D = [t for t in range(1, q) for _ in range(2)] + [rng.randrange(L) for _ in range(rng.randint(1, 2))]
        elif kind == 'few':
            xs = [rng.randrange(L) for _ in range(3)]; D = [rng.choice(xs) for _ in range(rng.randint(1, cap))]
        else: D = [rng.randrange(L) for _ in range(rng.randint(1, cap))]
        return D[:cap]
    for _ in range(count):
        (q1, a1), (q2, a2) = rng.choice([((5, 1), (7, 1)), ((5, 2), (7, 1)), ((5, 1), (7, 2)), ((5, 1), (11, 1)), ((7, 1), (11, 1)), ((5, 1), (13, 1))])
        L1, L2 = q1 ** a1, q2 ** a2
        D1 = single(q1, a1, 8); D2 = single(q2, a2, 14 - len(D1))
        D = [L2 * b % (L1 * L2) for b in D1] + [L1 * b % (L1 * L2) for b in D2]
        r = len(D); S = signs(r)
        vals = all_values(S, D, L1 * L2); same, _ = count_same(vals, divisors(L1 * L2), r)
        K = Fr(int(same.sum()), len(same))
        Ks1, Ko1 = K_of(D1, q1, a1); Ks2, Ko2 = K_of(D2, q2, a2)
        n += 1
        bound = Ks1 * Ks2 + Ko1 * Ko2
        for (Ks, Ko, q) in ((Ks1, Ko1, q1), (Ks2, Ko2, q2)):
            psi = (Ks - 1) / kappa(q) + Ko * 2 ** (q - 2); psi_max = max(psi_max, psi)
            if psi > 1: fails += 1; print("FAIL PSI", q, Ks, Ko)
        if K == bound: eq += 1
        if not (K <= bound and bound <= (1 + kappa(q1)) * (1 + kappa(q2))):
            fails += 1; print("FAIL PROD", D1, D2, K, bound, flush=True)
        if K > best: best = K; arg = (L1, sorted(D1), L2, sorted(D2))
    print("products seed %d: %d products of two decorations on powers of two primes >= 5 (at most 14 elements), failures %d; K_same equal to K_s1 K_s2 + K_o1 K_o2 in %d; largest K_same %s = %.9f at %s; largest Psi of a factor %s"
          % (seed, n, fails, eq, best, float(best), arg, psi_max))
if mode == 'prod':
    prod_test(int(sys.argv[2]), int(sys.argv[3]))
