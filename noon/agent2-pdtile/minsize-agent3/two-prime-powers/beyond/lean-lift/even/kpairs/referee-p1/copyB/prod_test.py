# Copy B of the referee.  Corollary 5 of kpairs/p1/result.md against exact counts, from the definitions.
# For a product D = union_i (L/L_i) D_i (L_i = q_i^(a_i)), all signings:
#  (P)  for every signing and every d = prod d_i: v_d(D) exists iff every v_(d_i)(D_i) exists, and then is their sum  [second text, Proposition P]
#  (C)  for every signing: #V_same(D) <= sum over even S of prod_(S) #V_other(D_i) prod_(not S) #V_same(D_i)
#  (K)  K_same(D) <= f <= prod (1 + kappa_(q_i));  f from the exact K_same, K_other of the factors
#  (T)  each factor: K_same - 1 < kappa, K_other <= 2^-(q-2), (K_same-1)/kappa + 2^(q-2) K_other <= 1   [Theorems 1, 2 of the text]
import sys, random, itertools
import numpy as np
from fractions import Fraction
from vals import all_values, counts, kappa, divisors
from chunks import value_chunks, distinct_count

def factor_data(D, L):
    divs, EX, VV = all_values(D, L)
    ns, no = counts(EX, VV, len(D))
    N = 1 << len(D)
    return dict(D=D, L=L, divs=divs, EX=EX, VV=VV.astype(np.int32), ns=ns, no=no,
                ks=Fraction(int(ns.sum()), N), ko=Fraction(int(no.sum()), N))

def f_of(pairs):
    # pairs: list of (K_same, K_other); sum over even S
    tot = Fraction(0)
    m = len(pairs)
    for S in itertools.product((0, 1), repeat=m):
        if sum(S) % 2 == 0:
            t = Fraction(1)
            for s, (a, b) in zip(S, pairs):
                t *= b if s else a
            tot += t
    return tot

def test_product(facs, qs):
    """facs: list of factor_data; qs: the primes.  Returns dict of results; raises on failure."""
    L = 1
    for F in facs: L *= F['L']
    D = []
    for F in facs:
        D += [(L // F['L']) * b % L for b in F['D']]
    r = len(D); rs = [len(F['D']) for F in facs]
    shifts = np.cumsum([0] + rs[:-1])
    divs = divisors(L)
    # column of each factor for each d
    cols = []
    for d in divs:
        cols.append([F['divs'].index(np.gcd(d, F['L'])) for F in facs])
    tot_s = 0; tot_o = 0; fails = []
    okP = True; okC = True; coinc = 0
    for idx, dv, EX, VV in value_chunks(D, L):
        sub = [(idx >> int(sh)) & ((1 << rr) - 1) for sh, rr in zip(shifts, rs)]
        # (P)
        for k, d in enumerate(divs):
            ex = np.ones(len(idx), dtype=bool); val = np.zeros(len(idx), dtype=np.int32)
            for F, si, c in zip(facs, sub, cols[k]):
                ex &= F['EX'][si, c]; val += F['VV'][si, c]
            if not np.array_equal(ex, EX[:, k]) or not np.array_equal(val[ex], VV[ex, k]):
                okP = False
        par = ((VV - r) % 2) == 0
        ns = distinct_count(EX, VV, par); no = distinct_count(EX, VV, ~par)
        # (C)
        bound = np.zeros(len(idx), dtype=np.int64)
        m = len(facs)
        for S in itertools.product((0, 1), repeat=m):
            if sum(S) % 2 == 0:
                t = np.ones(len(idx), dtype=np.int64)
                for s, F, si in zip(S, facs, sub):
                    t *= (F['no'][si] if s else F['ns'][si])
                bound += t
        if np.any(ns > bound): okC = False
        coinc += int((bound - ns).sum())
        tot_s += int(ns.sum()); tot_o += int(no.sum())
    N = 1 << r
    Ks = Fraction(tot_s, N); Ko = Fraction(tot_o, N)
    f = f_of([(F['ks'], F['ko']) for F in facs])
    prod = Fraction(1)
    for q in qs: prod *= 1 + kappa(q)
    okK = (Ks <= f) and (f <= prod)
    okT = True
    for F, q in zip(facs, qs):
        a = F['ks'] - 1; b = F['ko']
        if not (a < kappa(q) and b <= Fraction(1, 2 ** (q - 2)) and a / kappa(q) + b * 2 ** (q - 2) <= 1):
            okT = False
    return dict(L=L, r=r, Ks=Ks, Ko=Ko, f=f, prod=prod, okP=okP, okC=okC, okK=okK, okT=okT, eq=(Ks == f), coinc=coinc, D=D)

def fam(q, a, kind, rng):
    L = q ** a
    nz = list(range(1, q))
    if kind == 'singles': return nz[:]
    if kind == 'singles+0': return nz + [0] * rng.randint(1, 2)
    if kind == 'pairs': return nz + nz
    if kind == 'pairs+x': return nz + nz + [rng.randrange(L) for _ in range(rng.randint(1, 2))]
    if kind == 'singles+x': return nz + [rng.randrange(L) for _ in range(rng.randint(1, 3))]
    if kind == 'odd3': # three in some classes, one in the others (all classes odd)
        out = []
        for t in nz: out += [t] * rng.choice((1, 1, 3))
        return out
    if kind == 'lifted': # one element in every nonzero class, random lifts (a >= 2)
        return [t + q * rng.randrange(L // q) for t in nz]
    if kind == 'over': # singles over q*singles (a >= 2)
        return nz + [q * t for t in nz]
    if kind == 'pairs-over': # pairs over q*singles (a >= 2)
        return nz + nz + [q * t for t in nz]
    if kind == 'random':
        return [rng.randrange(L) for _ in range(rng.randint(1, 7))]
    if kind == 'few':
        res = [rng.randrange(L) for _ in range(2)]
        return [rng.choice(res) for _ in range(rng.randint(2, 7))]
    raise ValueError(kind)

if __name__ == "__main__":
    mode = sys.argv[1]; seed = int(sys.argv[2]); count = int(sys.argv[3]); maxr = int(sys.argv[4])
    rng = random.Random(seed)
    kinds1 = ['singles'] * 3 + ['singles+0'] * 2 + ['pairs'] * 3 + ['pairs+x', 'singles+x', 'odd3', 'random', 'few']
    kinds2 = kinds1 + ['lifted', 'over', 'pairs-over']
    if mode == 'two':
        mods = [((5, 1), (7, 1)), ((5, 2), (7, 1)), ((5, 1), (7, 2)), ((5, 1), (11, 1)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 2), (11, 1))]
    else:
        mods = [((5, 1), (7, 1), (11, 1)), ((5, 1), (7, 1), (13, 1)), ((5, 2), (7, 1), (11, 1)), ((5, 1), (7, 1), (11, 1))]
    cache = {}
    done = 0; bykind = {}; bymod = {}; neq = 0; nfail = 0; largest = Fraction(0); nontriv = 0; allnontriv = 0; coinc = 0
    tries = 0
    while done < count and tries < 200 * count:
        tries += 1
        mod = rng.choice(mods)
        ks = []; Ds = []
        for (q, a) in mod:
            kind = rng.choice(kinds2 if a >= 2 else kinds1)
            if q >= 11: kind = rng.choice(['singles'] * 5 + ['singles+0', 'random', 'few'])
            ks.append(kind); Ds.append(sorted(fam(q, a, kind, rng)))
        if sum(len(x) for x in Ds) > maxr: continue
        facs = []
        for (q, a), Dd in zip(mod, Ds):
            key = (q, a, tuple(Dd))
            if key not in cache: cache[key] = factor_data(Dd, q ** a)
            facs.append(cache[key])
        res = test_product(facs, [q for q, a in mod])
        done += 1
        kk = '/'.join(ks); bykind[kk] = bykind.get(kk, 0) + 1
        bymod[res['L']] = bymod.get(res['L'], 0) + 1
        neq += res['eq']; coinc += (res['coinc'] > 0)
        nt = [F['ks'] > 1 or F['ko'] > 0 for F in facs]
        nontriv += (sum(nt) >= 2); allnontriv += all(nt)
        largest = max(largest, res['Ks'])
        if not (res['okP'] and res['okC'] and res['okK'] and res['okT']):
            nfail += 1
            print("FAILURE", mod, Ds, {k: res[k] for k in ('okP', 'okC', 'okK', 'okT', 'Ks', 'f', 'prod')}, flush=True)
    print("mode", mode, "seed", seed, "products tested:", done, "failures:", nfail)
    print("by modulus:", dict(sorted(bymod.items())))
    print("with at least two factors having a value other than v_1 at some signing:", nontriv, "; with every factor so:", allnontriv)
    print("K_same(product) equal to f (the sum over even S):", neq, "; with a signing where the count (C) is strict:", coinc)
    print("largest K_same met:", largest, float(largest))
    print("by kinds of the factors:")
    for k, v in sorted(bykind.items(), key=lambda t: -t[1])[:60]: print("  ", k, v)
