# Copy B of the referee.  Corollary 2 and Corollary 3 (i) of kpairs/p1/result.md, signing by signing, from the definitions.
#  (C2)  for q >= 5, q^a || L: E #{distinct v = v_(q^i), 1 <= i <= a, v != v_1, v = r mod 2} = K_same(D mod q^a) - 1 < kappa_q,
#        and the same with v != r mod 2 equals K_other(D mod q^a) <= 2^-(q-2)
#  (C3)  for every signing and every set QQ of primes dividing L:
#        #V_same(D) <= 1 + sum_(q in QQ) n_q + #{d | L, d > 1, d not a power of a prime of QQ, v_d new at d, v_d = r mod 2}
#        "new at d": v_d exists and, for every prime p | d, v_(d/p) does not exist or differs from v_d  (reading A; the first text's)
#        reading B (v_(d/p) must exist and differ) is counted too, to see whether the convention matters
import sys, random, itertools
import numpy as np
from fractions import Fraction
from vals import all_values, counts, kappa, divisors, K
from chunks import distinct_count

def primes_of(n):
    out = []; p = 2
    while n > 1:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    return out

def is_power_of(d, q):
    while d % q == 0: d //= q
    return d == 1

def check(D, L):
    r = len(D); N = 1 << r
    divs, EX, VV = all_values(D, L); VV = VV.astype(np.int32)
    col = {d: k for k, d in enumerate(divs)}
    par = ((VV - r) % 2) == 0
    ns, no = counts(EX, VV, r)
    v1 = VV[:, col[1]][:, None]
    ps = primes_of(L)
    res = dict(fail2=[], fail3=0, fail3B=0, strict=0, nq={}, newcomp=0, eqall=True)
    nq = {}
    for q in ps:
        m = np.zeros(EX.shape, dtype=bool)
        for d in divs:
            if d > 1 and is_power_of(d, q): m[:, col[d]] = True
        nq[q] = distinct_count(EX, VV, m & par & (VV != v1))
        nqo = distinct_count(EX, VV, m & ~par)
        a = 0; t = L
        while t % q == 0: t //= q; a += 1
        Dq = [b % q ** a for b in D]
        ks, ko = K(Dq, q ** a)
        e_same = Fraction(int(nq[q].sum()), N); e_other = Fraction(int(nqo.sum()), N)
        res['nq'][q] = (e_same, e_other)
        ok = (e_same == ks - 1) and (e_other == ko)
        if q >= 5: ok = ok and (e_same < kappa(q)) and (e_other <= Fraction(1, 2 ** (q - 2)))
        if not ok: res['fail2'].append((q, e_same, ks - 1, e_other, ko))
    # new at d, both readings
    newA = {}; newB = {}
    for d in divs:
        if d == 1: continue
        k = col[d]
        a_ = EX[:, k].copy(); b_ = EX[:, k].copy()
        for p in primes_of(d):
            kk = col[d // p]
            a_ &= ~(EX[:, kk] & (VV[:, kk] == VV[:, k]))
            b_ &= EX[:, kk] & (VV[:, kk] != VV[:, k])
        newA[d] = a_ & par[:, k]; newB[d] = b_ & par[:, k]
        if len(primes_of(d)) >= 2 and newA[d].any(): res['newcomp'] += 1
    for m in range(len(ps) + 1):
        for QQ in itertools.combinations(ps, m):
            rhsA = np.ones(N, dtype=np.int64); rhsB = np.ones(N, dtype=np.int64)
            for q in QQ: rhsA += nq[q]; rhsB += nq[q]
            for d in divs:
                if d == 1 or any(is_power_of(d, q) for q in QQ): continue
                rhsA += newA[d]; rhsB += newB[d]
            if np.any(ns > rhsA): res['fail3'] += 1
            if np.any(ns > rhsB): res['fail3B'] += 1
            if np.any(ns < rhsA): res['strict'] += 1
    return res

def gen(L, kind, rng, maxr):
    ps = primes_of(L)
    if kind == 'random':
        return [rng.randrange(L) for _ in range(rng.randint(2, maxr))]
    if kind == 'few':
        res = [rng.randrange(L) for _ in range(rng.randint(2, 3))]
        return [rng.choice(res) for _ in range(rng.randint(2, maxr))]
    if kind in ('singles1', 'pairs1'):
        # one (two) element(s) in every nonzero class modulo a prime q of L, random otherwise; then a few random elements
        q = rng.choice(ps); mult = 1 if kind == 'singles1' else 2
        if mult * (q - 1) > maxr: q = ps[0]
        D = []
        for t in range(1, q):
            for _ in range(mult):
                b = rng.randrange(L)
                D.append((b - b % q + t) % L if True else b)
        D = [(b // q) * q % L + (b % q) for b in D]
        D += [rng.randrange(L) for _ in range(rng.randint(0, max(0, min(3, maxr - len(D)))))]
        return D[:maxr] if len(D) > maxr else D
    if kind == 'overlay':
        # single elements for a prime q1 placed so that the classes of a second prime q2 are filled too, as far as they go
        if len(ps) < 2: return gen(L, 'singles1', rng, maxr)
        q1, q2 = rng.sample(ps, 2)
        n = max(q1, q2) - 1
        D = []
        for j in range(n):
            t1 = (j % (q1 - 1)) + 1; t2 = (j % (q2 - 1)) + 1
            # an element = t1 mod q1 and = t2 mod q2
            cands = [b for b in range(L) if b % q1 == t1 and b % q2 == t2]
            D.append(rng.choice(cands))
        D += [rng.randrange(L) for _ in range(rng.randint(0, max(0, min(2, maxr - len(D)))))]
        return D[:maxr] if len(D) > maxr else D
    if kind == 'product':
        # singles or pairs for q1 at multiples of L/q1^a1, the same for q2
        D = []
        for q in rng.sample(ps, min(2, len(ps))):
            a = 0; t = L
            while t % q == 0: t //= q; a += 1
            mult = rng.choice((1, 1, 2))
            for s in range(1, q):
                D += [(L // q ** a) * s % L] * mult
        if len(D) > maxr: D = D[:maxr]
        return D
    if kind == 'inside':
        # pairs or singles for q1 laid into one class of q2 (all elements = one residue mod q2)
        if len(ps) < 2: return gen(L, 'singles1', rng, maxr)
        q1, q2 = rng.sample(ps, 2)
        c = rng.randrange(q2); mult = rng.choice((1, 2))
        if mult * (q1 - 1) > maxr: mult = 1
        D = []
        for t in range(1, q1):
            cands = [b for b in range(L) if b % q1 == t and b % q2 == c]
            for _ in range(mult): D.append(rng.choice(cands))
        D += [rng.randrange(L) for _ in range(rng.randint(0, max(0, min(2, maxr - len(D)))))]
        return D[:maxr] if len(D) > maxr else D
    raise ValueError(kind)

if __name__ == "__main__":
    seed = int(sys.argv[1]); count = int(sys.argv[2]); maxr = int(sys.argv[3]); mods = [int(x) for x in sys.argv[4].split(',')]
    rng = random.Random(seed)
    kinds = ['random', 'few', 'singles1', 'singles1', 'pairs1', 'overlay', 'overlay', 'product', 'inside', 'inside']
    bykind = {}; bymod = {}; f2 = 0; f3 = 0; f3B = 0; strict = 0; pos = 0; newcomp = 0; big = {}
    for it in range(count):
        L = rng.choice(mods); kind = rng.choice(kinds)
        D = gen(L, kind, rng, maxr)
        if not D: continue
        res = check(D, L)
        bykind[kind] = bykind.get(kind, 0) + 1; bymod[L] = bymod.get(L, 0) + 1
        if res['fail2']:
            f2 += 1; print("FAILURE of (C2)", L, sorted(D), res['fail2'], flush=True)
        if res['fail3']:
            f3 += 1; print("FAILURE of (C3)", L, sorted(D), flush=True)
        f3B += (res['fail3B'] > 0); strict += (res['strict'] > 0); newcomp += (res['newcomp'] > 0)
        for q, (es, eo) in res['nq'].items():
            if es > 0 or eo > 0: pos += 1
            if q not in big or es > big[q][0]: big[q] = (es, big.get(q, (0, 0))[1])
            if eo > big[q][1]: big[q] = (big[q][0], eo)
    tot = sum(bykind.values())
    print("seed", seed, "decorations:", tot, "at most", maxr, "elements; failures of (C2):", f2, "; failures of (C3), reading A:", f3)
    print("by modulus:", dict(sorted(bymod.items())))
    print("by kind:", dict(sorted(bykind.items())))
    print("decorations where (C3) fails under reading B (v_(d/p) must exist):", f3B)
    print("decorations with a signing and a set QQ where (C3) is strict:", strict)
    print("decorations with a value of the parity of r new at a divisor with two primes or more:", newcomp)
    print("pairs (decoration, prime of L) with a positive count at the powers of the prime (either parity):", pos)
    print("largest (same parity, other parity) expected count at the powers of q:", {q: (str(a), str(b)) for q, (a, b) in sorted(big.items())})
