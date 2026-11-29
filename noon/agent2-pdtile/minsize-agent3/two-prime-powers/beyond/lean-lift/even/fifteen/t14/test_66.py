"""T14, after the referees' reports: Remark 66 (the third referee's part E).
mode pairs: two multisets K, K' of six elements on one modulus n (9 | n), K in one class modulo 3 and K' in another.  Counted
   exactly, over all 64 x 64 pairs of signings: the pairs (eta, eta'), not both of sum 0, that are bad at one common divisor d
   with 9 | d (this is III of the 3-split (6,6,2) at level 1 without the pair P, and III of the 3-split (6,6) of twelve
   elements).  Asserted: at most 56; and for each of K, K' the statements (a'), (b') of Remark 66 and Lemma S6 (a), (b).
   Starts are built (three pairs, two triples, four and two single elements with a full group of 5, six equal, random) and
   climbed on the count.
mode row: annealing inside the 3-split (6,6,2) of fourteen elements (hash), the best of every run and a sample analysed exactly:
   III \\ F_0 <= 112, the whole beyond F_0 <= 596, II \\ F_0 <= 450, N' <= 34.
usage: test_66.py pairs|row SEED SECONDS MOD [MOD ...]"""
import sys, time, random
import numpy as np
from collections import Counter
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
from t14lib import v, analyse
mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); MODS = [int(x) for x in sys.argv[4:]]
rng = random.Random(seed); t0 = time.time()
if mode == 'pairs':
    E = 1 - 2 * ((np.arange(64)[:, None] >> np.arange(6)[None, :]) & 1); SUM = E.sum(axis=1); Ef = E.astype(np.float64)
    RED = {}
    def bad(K, n):
        out = {}
        for d in eng.divisors(n):
            if d not in RED: RED[d] = eng.redmat(d).astype(np.float64)
            M = np.zeros((6, d)); 
            for i, b in enumerate(K): M[i, b % d] += 1
            out[d] = ~np.any((Ef @ (M @ RED[d])) != 0, axis=1)
        return out
    def split(K, n):
        k = 1
        while n % 3 ** k == 0:
            c = Counter(b % 3 ** k for b in K)
            if len(c) > 1: return k, tuple(sorted(c.values(), reverse=True))
            k += 1
        return None, (6,)
    def s6(K, n, bm):
        """the statements about one multiset; returns a list of failures and the kind"""
        j1, sp = split(K, n); out = []; O = np.zeros(64, dtype=bool); at = np.zeros(64, dtype=bool); vs = set()
        for d, mk in bm.items():
            o = mk & (SUM != 0)
            if o.any(): O |= o; vs.add(v(3, d))
            if j1 is not None and v(3, d) >= j1: at |= mk & (SUM == 0)
        if O.sum() > 2: out.append('more than 2 signings outside F_0')
        if O.any():
            if j1 is None or min(vs) < j1: out.append('S6 (a)')
            if at.sum() > 8: out.append('S6 (b)')
            if sp in ((4, 1, 1), (2, 2, 2)) and vs != {j1}: out.append("(a'): split %s, bad at levels %s, j_1 = %s" % (sp, sorted(vs), j1))
            if sp == (3, 3) and (min(vs) <= j1 or at.sum() > 2): out.append("(b'): split (3,3), levels %s, j_1 = %s, sum-0 signings %d" % (sorted(vs), j1, at.sum()))
            if sp not in ((4, 1, 1), (2, 2, 2), (3, 3)): out.append('split %s with a signing outside F_0' % (sp,))
        return out, (sp if O.any() else None, j1)
    def pairs(bm, bm2):
        Mx = np.zeros((64, 64), dtype=bool)
        for d in bm:
            if v(3, d) >= 2: Mx |= np.outer(bm[d], bm2[d])
        Mx[np.ix_(SUM == 0, SUM == 0)] = False
        return int(Mx.sum())
    def build(n, c):
        a = v(3, n); q = n // 3 ** a; kind = rng.choice(['222', '222', '33', '411', 'six', 'rand', '222deep'])
        base = c + 3 * rng.randrange(3 ** (a - 1)) if a > 1 else c
        def lift(r3, rq): return next(x for x in range(r3 % 3 ** a, n, 3 ** a) if x % q == rq % q)
        rq0 = rng.randrange(q)
        lev = 2 if kind != '222deep' else min(3, a)                     # the split level of the multiset
        if lev > a: lev = a
        stem = c + (3 * rng.randrange(3) if lev == 3 else 0)            # residue modulo 3^(lev-1)
        step = 3 ** (lev - 1)
        def sub(t, extra=0): return (stem + step * t + 3 ** lev * extra) % 3 ** a
        if kind in ('222', '222deep'):
            K = []
            for t in range(3):
                x = lift(sub(t, rng.randrange(3)), rq0 if rng.random() < 0.8 else rng.randrange(q)); K += [x, x if rng.random() < 0.85 else lift(sub(t, rng.randrange(3)), rq0)]
        elif kind == '33':
            K = []
            for t in rng.sample(range(3), 2):
                if 3 ** (lev + 1) <= 3 ** a and rng.random() < 0.8: K += [lift(sub(t, e), rq0) for e in range(3)]
                else: x = lift(sub(t, rng.randrange(3)), rq0); K += [x, x, x]
        elif kind == '411':
            r5 = list(range(5)); rng.shuffle(r5)
            def l5(r3, k): return next((x for x in range(r3 % 3 ** a, n, 3 ** a) if x % 5 == k and (q % 5 or True)), r3 % n) if q % 5 == 0 else lift(r3, rq0)
            K = [l5(sub(0), r5[t]) for t in range(1, 5)] + [l5(sub(1), r5[0]), l5(sub(2), r5[0])]
        elif kind == 'six':
            x = lift(sub(0), rq0); K = [x] * 6
        else: K = [(c + 3 * rng.randrange(n // 3)) % n for _ in range(6)]
        return K
    done = 0; fails = 0; climbs = 0; hist = Counter(); best = (-1, None); kinds = Counter(); orders = Counter()
    while time.time() - t0 < secs:
        n = rng.choice(MODS); c, c2 = rng.sample(range(3), 2); K, K2 = build(n, c), build(n, c2); climbs += 1
        bm, bm2 = bad(K, n), bad(K2, n); cur = pairs(bm, bm2)
        for step in range(60):
            which = rng.random() < 0.5; T = (K if which else K2)[:]; i = rng.randrange(6)
            T[i] = (T[rng.randrange(6)] + rng.choice([0, 9, 27, n // 3, n // 9]) * rng.randrange(3)) % n if rng.random() < 0.6 else ((c if which else c2) + 3 * rng.randrange(n // 3)) % n
            if T[i] % 3 != (c if which else c2): continue
            bt = bad(T, n); val = pairs(bt, bm2) if which else pairs(bm, bt); done += 1
            f1, k1 = s6(T, n, bt)
            if val > 56 or f1: fails += 1; print('FAILURE', n, sorted(K if not which else T), sorted(K2 if which else T), val, f1, flush=True)
            if k1[0]: kinds[k1[0]] += 1
            if val >= cur:
                cur = val
                if which: K, bm = T, bt
                else: K2, bm2 = T, bt
        hist[cur] += 1
        if cur > best[0]: best = (cur, n, sorted(K), sorted(K2))
        if cur == 56:
            (ka, ja), (kb, jb) = s6(K, n, bm)[1], s6(K2, n, bm2)[1]; orders[(str(ka), ja, str(kb), jb)] += 1
    print('mode pairs seed %d moduli %s: pairs of multisets counted %d in %d climbs, failures %d, seconds %.0f' % (seed, MODS, done, climbs, fails, time.time() - t0))
    print('   largest number of pairs met: %d (allowed 56) on Z_%d at %s and %s; climbs by their last count, the largest: %s' % (best[0], best[1], best[2], best[3], sorted(hist.items(), reverse=True)[:6]))
    print('   multisets with a bad signing outside F_0 met, by 3-split: %s' % sorted(kinds.items()))
    print('   climbs that ended at 56, by (3-split and split level of K with a signing outside F_0; the same for K\'): %s' % sorted(orders.items()))
else:
    m = 14; nrng = np.random.default_rng(seed)
    idx = np.arange(1 << (m - 1), dtype=np.int64)
    A = np.ones((len(idx), m), dtype=np.int64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
    W = {}
    def weights(n):
        if n not in W:
            divs = eng.divisors(n); w = np.zeros((n, len(divs)), dtype=np.int64)
            for k, d in enumerate(divs):
                R = eng.redmat(d); vv = nrng.integers(1, 1 << 36, size=R.shape[1], dtype=np.int64); w[:, k] = (R @ vv)[np.arange(n) % d]
            W[n] = (divs, w)
        return W[n]
    def cnt(h): return 2 * int((h == 0).any(axis=1).sum())
    checked = 0; fails = 0; runs = 0; hist = Counter(); best = (-1, None)
    def check(B, n):
        global checked, fails
        a = analyse(B, n); checked += 1; bad = []
        if a['split'] != (6, 6, 2): bad.append('split %s' % (a['split'],))
        if a['III'] > 112: bad.append('III %d > 112' % a['III'])
        if a['II'] > 450: bad.append('II %d > 450' % a['II'])
        if a['Np'] > 34: bad.append("N' %d > 34" % a['Np'])
        if a['beyond'] > 596: bad.append('beyond %d > 596' % a['beyond'])
        if bad: fails += 1; print('FAILURE', n, sorted(B), bad, flush=True)
        return a
    while time.time() - t0 < secs:
        n = rng.choice(MODS); divs, w = weights(n); pdivs = [d for d in divs if d > 1]; primes = [p for p in (3, 5, 7) if n % p == 0]
        B = [(3 * rng.randrange(n // 3) + c) % n for c in [0] * 6 + [1] * 6 + [2, 2]]
        if rng.random() < 0.6:                                                   # three pairs in each class of six
            for base in (0, 6): 
                for t in range(3): B[base + 2 * t + 1] = B[base + 2 * t]
            B[13] = B[12]
        h = A @ w[np.array(B)]; cur = cnt(h); rb = (cur, B[:]); STEPS = 9000; runs += 1
        for step in range(STEPS):
            if step % 1000 == 0 and time.time() - t0 > secs: break
            T = 12.0 * (0.6 / 12.0) ** (step / STEPS)
            i = rng.randrange(m); r = rng.random(); mates = [j for j in range(m) if j != i and B[j] == B[i]]
            if r < 0.3: new = (3 * rng.randrange(n // 3) + B[i] % 3) % n
            elif r < 0.6:
                d = rng.choice(pdivs); j = rng.randrange(m); new = (B[j] + d * rng.randrange(n // d)) % n
            elif r < 0.85:
                p = rng.choice(primes); new = (B[i] + (n // p) * rng.randrange(1, p)) % n
            else: new = B[rng.randrange(m)]
            if new == B[i] or new % 3 != B[i] % 3: continue
            move = [i] + (mates[:1] if mates and rng.random() < 0.6 else [])
            h2 = h + (A[:, move].sum(axis=1))[:, None] * (w[new] - w[B[i]])[None, :]; c = cnt(h2)
            if c >= cur or rng.random() < np.exp((c - cur) / T):
                for j in move: B[j] = new
                h, cur = h2, c
                if cur > rb[0]: rb = (cur, B[:])
            if step % 3000 == 2999: check(B, n)
        a = check(rb[1], n); hist[(n, a['beyond'])] += 1
        if a['beyond'] > best[0]: best = (a['beyond'], n, sorted(rb[1]), a['II'], a['III'], a['Np'])
    print('mode row seed %d moduli %s: runs %d, multisets analysed exactly %d, failures %d, seconds %.0f' % (seed, MODS, runs, checked, fails, time.time() - t0))
    print("   best beyond F_0 met: %d on Z_%d %s (II %d, III %d, N' %d); allowed 596 (II 450, III 112, N' 34)" % best)
    print('   best of each run (modulus, beyond F_0: runs), the largest: %s' % sorted(hist.items(), key=lambda kv: -kv[0][1])[:8])
