# test_share.py -- Lemma U1 against exact counts from the definition, signing by signing.
# usage: test_share.py seed seconds rmax  L_squarefree:multiplier ...   (e.g. 2145:1 2145:3 2145:5 1155:1)
# A random decoration with exactly one element in each nonzero class modulo each prime of the squarefree part
# (elements may be nonzero modulo several primes: "shared"), lifted at random to the multiple, with random zeros.
import sys, time, random, itertools
from fractions import Fraction
import numpy as np
from ulib import Scan, prime_factors, distinct_count
from ushare import K_other as K_formula, family_types

def crt(res, primes, L):
    x = 0
    for p in primes:
        m = L // p
        x += res.get(p, 0) * m * pow(m, -1, p)
    return x % L

def gen(rng, L0, mult, rmax):
    primes = prime_factors(L0)
    els = [{p: t} for p in primes for t in range(1, p)]
    need = max(0, len(els) - rmax)
    merges = need + rng.choice([0, 0, 1, 2, 3, 5, 8])
    for _ in range(merges):
        for _try in range(50):
            a, b = rng.sample(range(len(els)), 2)
            if not (set(els[a]) & set(els[b])):
                els[a] = {**els[a], **els[b]}; els.pop(b); break
    if len(els) > rmax: return None
    nz = rng.choice([0, 0, 1, 2]) if len(els) + 2 <= rmax else 0
    L = L0 * mult
    D = [(crt(e, primes, L0) + L0 * rng.randrange(mult)) % L for e in els] + [(L0 * rng.randrange(mult)) % L for _ in range(nz)]
    types = {}
    for e in els:
        T = tuple(sorted(e)); types[T] = types.get(T, 0) + 1
    order = list(range(len(D))); rng.shuffle(order)
    D = [D[i] for i in order]
    return primes, L, D, types

def check(primes, L, D, types):
    """returns K_other by all signings; raises on any signing where U1's prediction differs"""
    L0 = 1
    for p in primes: L0 *= p
    sc = Scan(L, D)
    r = sc.r; divs = sc.divs
    singles = {p: [i for i, b in enumerate(D) if b % p] for p in primes}
    for p in primes: assert sorted(D[i] % p for i in singles[p]) == list(range(1, p))
    pred_ok = []
    for d in divs:
        ps = prime_factors(d); sqf = all(d % (p * p) for p in ps)
        shared = any(sum(1 for p in ps if b % p) >= 2 for b in D)
        pred_ok.append((sqf and not shared, ps))
    tot = 0; nval = 0
    oth = sc.par_other
    for k, has, val, v1 in sc.chunks():
        n = has.shape[0]
        s = sc.signs_for(k, np.arange(n)).astype(np.int64)
        flat = {}; e = {}
        for p in primes:
            sp = s[:, singles[p]]
            flat[p] = (sp == sp[:, :1]).all(axis=1); e[p] = sp[:, 0]
        for j, d in enumerate(divs):
            ok, ps = pred_ok[j]
            if not ok:
                assert not has[:, j].any(), ("value where none is predicted", L, D, d)
                continue
            ph = np.ones(n, dtype=bool); pv = v1.copy()
            for p in ps: ph &= flat[p]; pv = pv + e[p] * p
            assert (has[:, j] == ph).all(), ("existence differs", L, D, d)
            assert (val[ph, j] == pv[ph]).all(), ("value differs", L, D, d)
            nval += int(ph.sum())
        ho = has & oth[None, :]
        co = ho.sum(axis=1)
        tot += int((co == 1).sum())
        rows = np.nonzero(co >= 2)[0]
        if len(rows): tot += int(distinct_count(val[rows], ho[rows]).sum())
    return Fraction(tot, 2 ** (r - 1)), nval, sc.false_pos

if __name__ == "__main__":
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); rmax = int(sys.argv[3])
    mods = [tuple(int(x) for x in a.split(":")) for a in sys.argv[4:]]
    rng = random.Random(seed); t0 = time.time()
    n = 0; stats = {}; nvals = 0; best = {}
    while time.time() - t0 < secs:
        L0, mult = rng.choice(mods)
        g = gen(rng, L0, mult, rmax)
        if g is None: continue
        primes, L, D, types = g
        kb, nval, fp = check(primes, L, D, types)
        kf = K_formula(primes, types)
        assert kb == kf, ("K_other differs", L, D, kb, kf)
        fam = K_formula(primes, family_types(primes))
        nshared = sum(m for T, m in types.items() if len(T) > 1)
        assert kb <= fam and (kb < fam or nshared == 0), ("at or above the family with shared elements", L, D, kb, fam)
        n += 1; nvals += nval
        key = (L, ) ; st = stats.setdefault(L, [0, 0, 99, 0, 0]); st[0] += 1; st[1] += (nshared > 0); st[2] = min(st[2], len(D)); st[3] = max(st[3], len(D)); st[4] += (nshared == 0)
        if nshared and (L0 not in best or kb > best[L0][0]): best[L0] = (kb, L, D, types)
    print("seed", seed, "rmax", rmax, "moduli", mods, ": decorations", n, "; pairs (signing with first sign +, divisor) with a value, all as predicted:", nvals, "; NO FAILURE")
    for L in sorted(stats): print("  Z_%d: %d decorations, %d with shared elements, %d without, sizes %d to %d" % (L, stats[L][0], stats[L][1], stats[L][4], stats[L][2], stats[L][3]))
    for L0 in sorted(best):
        kb, L, D, types = best[L0]
        primes = prime_factors(L0); fam = K_formula(primes, family_types(primes))
        print("  largest K_other with shared elements, squarefree part %d: %s = %.10f (family %s; family minus it = %s) on Z_%d, types %s, D = %s" % (L0, kb, float(kb), fam, fam - kb, L, types, D))
