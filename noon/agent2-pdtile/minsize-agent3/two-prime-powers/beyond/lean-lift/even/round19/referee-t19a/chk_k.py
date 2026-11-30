# Referee: Lemma K ((K1) to (K4)) and Lemma K' ((a), (b), (c)) of the nineteen text against exact counts,
# for sub-multisets A of a multiset B with the single structure at the primes of a set Pi, at EVERY divisor of the
# modulus (exponents below, at and above i_p; cofactors d' with other primes and with other primes of Pi).
# Exact sets from tens19.bad_at (all signings of A); the predictions are written from the statements.
import sys, time, random, itertools
from collections import Counter
import numpy as np
from tens19 import factorize, divisors, bad_at, signs_full, crt

def classes(B, mod):
    cl = {}
    for j, b in enumerate(B):
        cl.setdefault(b % mod, []).append(j)
    return cl

def single_structure(B, p, amax):
    for i in range(1, amax + 1):
        cl = classes(B, p ** i)
        if len(cl) == 1:
            continue
        sizes = sorted(len(v) for v in cl.values())
        if len(cl) == p and sizes[:-1] == [1] * (p - 1) and sizes[-1] >= 2:
            return i, sorted(v[0] for v in cl.values() if len(v) == 1), sorted(max(cl.values(), key=len))
        return None
    return None

def build(rnd):
    while True:
        m = rnd.randint(5, 15)
        cand = [p for p in (3, 5, 7, 11, 13) if p + 1 <= m]
        Pi = [p for p in cand if rnd.random() < 0.55]
        if not Pi:
            continue
        ex = {}
        for p in Pi:
            ex[p] = rnd.choice([1, 1, 2, 3]) if p == 3 else rnd.choice([1, 1, 2])
        others = [p for p in (3, 5, 7, 11) if p not in Pi]
        rnd.shuffle(others)
        oth = {}
        for p in others[:rnd.choice([0, 1, 1, 2])]:
            oth[p] = rnd.choice([1, 2]) if p == 3 else 1
        nd = 1
        for a in list(ex.values()) + list(oth.values()):
            nd *= a + 1
        if nd <= 64:
            break
    lev = {}
    res, mods = [], []
    S = {}
    disjoint_mode = rnd.random() < 0.6
    free = list(range(m))
    rnd.shuffle(free)
    for p in Pi:
        if disjoint_mode and len(free) >= p - 1 + 1:
            S[p] = [free.pop() for _ in range(p - 1)]
        else:
            S[p] = rnd.sample(range(m), p - 1)
    for p in Pi:
        a = ex[p]
        i = rnd.randint(1, a)
        lev[p] = i
        c0 = rnd.randrange(p ** (i - 1))
        digs = list(range(p))
        rnd.shuffle(digs)
        col = []
        for j in range(m):
            dg = digs[1 + S[p].index(j)] if j in S[p] else digs[0]
            hi = rnd.randrange(p ** (a - i)) if a > i else 0
            col.append(c0 + dg * p ** (i - 1) + hi * p ** i)
        res.append(col)
        mods.append(p ** a)
    for p, a in oth.items():
        # few classes, often full groups, so that sub-multisets have bad signings at the cofactor
        vals = rnd.sample(range(p ** a), min(p ** a, rnd.choice([1, 2, 3, p, p])))
        res.append([rnd.choice(vals) for _ in range(m)])
        mods.append(p ** a)
    n = 1
    for x in mods:
        n *= x
    B = [crt([col[j] for col in res], mods) for j in range(m)]
    return n, B, Pi

def codes(A, local):
    out = np.zeros(len(local), dtype=np.int64)
    for t, j in enumerate(A):
        out |= ((local >> t) & 1) << j
    return set(out.tolist())

def mask(pos):
    x = 0
    for j in pos:
        x |= 1 << j
    return x

def check(n, B, Pi, rnd, stats):
    m = len(B)
    fac = factorize(n)
    st = {}
    for p in Pi:
        s = single_structure(B, p, fac[p])
        assert s is not None, "builder"
        st[p] = s
    cache = {}
    def bad(A, d):
        key = (tuple(A), d)
        if key not in cache:
            cache[key] = codes(A, bad_at([B[j] for j in A], d, half=False))
        return cache[key]
    D = {p: p ** st[p][0] for p in Pi}
    for _ in range(6):
        r = rnd.random()
        if r < 0.15:
            A = list(range(m))
        elif r < 0.25:
            A = sorted(st[rnd.choice(Pi)][1])
        else:
            A = set(j for j in range(m) if rnd.random() < rnd.choice([0.3, 0.6, 0.85]))
            for p in Pi:
                x = rnd.random()
                if x < 0.5:
                    A |= set(st[p][1])
                elif x < 0.65:
                    A -= set(st[p][1])
                elif x < 0.75:
                    A |= set(st[p][1])
                    A.discard(rnd.choice(st[p][1]))
            A = sorted(A)
        if not A:
            continue
        stats['sub-multisets A'] += 1
        Aset = set(A)
        # ---- Lemma K at every divisor ----
        for d in divisors(n):
            for p in Pi:
                if d % p:
                    continue
                k = 0
                dp = d
                while dp % p == 0:
                    dp //= p
                    k += 1
                i, Sp, Tp = st[p]
                bd = bad(A, d)
                AS = Aset & set(Sp)
                AT = sorted(Aset & set(Tp))
                if k < i:
                    assert bd <= bad(A, dp), ("(K1)", n, B, A, d, p)
                    stats['(K1): pairs (A, d, p) with k < i_p'] += 1
                    stats['(K1): of them with a bad signing'] += bool(bd)
                elif k > i:
                    if AS:
                        assert not bd, ("(K2)", n, B, A, d, p)
                    stats['(K2): pairs (A, d, p) with k > i_p'] += 1
                    stats['(K2): of them A meets S_p'] += bool(AS)
                    stats['(K2): of them A misses S_p and has a bad signing'] += bool(bd)
                else:
                    if not AS:
                        pred = bad(A, dp)
                        kind = 'A misses S_p'
                    elif len(AS) == len(Sp) and AT:
                        if len(set(B[j] % dp for j in Sp)) > 1:
                            pred = set()
                            kind = 'S_p in A, not in one class modulo d\''
                        else:
                            kind = 'S_p in A, in one class modulo d\''
                            preds = []
                            mT, mS = mask(AT), mask(Sp)
                            for b0 in Sp:
                                bp = bad(AT + [b0], dp)
                                pr = set()
                                for c in bp:
                                    e_minus = not ((c >> b0) & 1)      # sign + at b0 means e = -1
                                    pr.add((c & mT) | (mS if e_minus else 0))
                                preds.append(pr)
                            assert all(x == preds[0] for x in preds), ("(K3): depends on b_0", n, B, A, d, p)
                            pred = preds[0]
                    else:
                        pred = set()
                        kind = 'A cuts S_p, or A = S_p'
                    assert bd <= pred, ("(K3)", n, B, A, d, p, kind)
                    assert pred <= bd, ("(K4)", n, B, A, d, p, kind)
                    stats[f'(K3), (K4): pairs (A, d, p) with k = i_p; {kind}'] += 1
                    stats[f'(K3), (K4): of them with a bad signing; {kind}'] += bool(bd)
        # ---- Lemma K' ----
        Sgn = signs_full(len(A))
        tot = Sgn.sum(axis=1)
        idx = {j: t for t, j in enumerate(A)}
        for kk in range(len(Pi) + 1):
            for P in itertools.combinations(Pi, kk):
                dP = 1
                for p in P:
                    dP *= D[p]
                bP = bad(A, dP)
                cut = [p for p in P if (Aset & set(st[p][1])) and not set(st[p][1]) <= Aset]
                P1 = tuple(p for p in P if set(st[p][1]) <= Aset)
                if cut:
                    assert not bP, ("K' (a): A cuts S_p but a signing is bad at D(P)", n, B, A, P)
                    stats["K' (a): (A, P) with A cutting some S_p: no signing"] += 1
                else:
                    d1 = 1
                    for p in P1:
                        d1 *= D[p]
                    assert bP <= bad(A, d1), ("K' (a)", n, B, A, P)
                    assert bad(A, d1) <= bP, ("K' (c)", n, B, A, P)
                    stats["K' (a), (c): (A, P) without a cut: bad at D(P) = bad at D(P')"] += 1
                    stats["K' (a), (c): of them with a bad signing"] += bool(bP)
                # (c) for every P2 inside P with A missing S_p for p in P minus P2
                for k2 in range(kk + 1):
                    for P2 in itertools.combinations(P, k2):
                        if all(not (Aset & set(st[p][1])) for p in P if p not in P2):
                            d2 = 1
                            for p in P2:
                                d2 *= D[p]
                            assert bad(A, d2) <= bP, ("K' (c), general", n, B, A, P, P2)
                # (b)
                if len(P1) == len(P):
                    sets = [set(st[p][1]) for p in P]
                    disj = all(not (x & y) for x, y in itertools.combinations(sets, 2))
                    if not disj:
                        pred = set()
                        stats["K' (b): (A, P'), the S_p not pairwise disjoint"] += 1
                    else:
                        ok = np.ones(len(tot), dtype=bool)
                        target = np.zeros(len(tot), dtype=np.int64)
                        for p in P:
                            cols = [idx[j] for j in st[p][1]]
                            e = Sgn[:, cols[0]]
                            for c in cols[1:]:
                                ok &= Sgn[:, c] == e
                            target += e.astype(np.int64) * p
                        ok &= tot == target
                        pred = codes(A, np.nonzero(ok)[0])
                        stats["K' (b): (A, P'), pairwise disjoint (formula)"] += 1
                        stats["K' (b): of them with a bad signing"] += bool(pred)
                        if pred:
                            stats[f"K' (b): nonempty with {len(P)} primes"] += 1
                    assert bP == pred, ("K' (b)", n, B, A, P)
    stats['multisets B'] += 1
    stats[f'B with {len(Pi)} primes of single structure'] += 1

def main():
    seed, seconds = int(sys.argv[1]), float(sys.argv[2])
    rnd = random.Random(seed)
    stats = Counter()
    t0 = time.time()
    while time.time() - t0 < seconds:
        n, B, Pi = build(rnd)
        try:
            check(n, B, Pi, rnd, stats)
        except AssertionError as ex:
            print("FAILURE", ex.args, flush=True)
            raise
    print(f"seed {seed}, {int(time.time() - t0)} s; no failure")
    for k in sorted(stats):
        print("  ", k, ":", stats[k])

main()
