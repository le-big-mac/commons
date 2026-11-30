# referee: ten elements alone: Fact II10 (by 3-split), Statement O10+, |N'| <= 2 and (U10), on multisets built to have
# signings bad at the split level with a part prime to 3 (residues modulo 5, 7, 25, 35, ... from small sets), with a climb on |II(X)|.
import sys, time, random, math
import numpy as np
import rf, tp
def build(rng, K, m, sp):
    q3 = 3 ** K
    ax = tp.tree(rng, 10, 1, K, rng.random() < 0.5, first=(sp if sp != (10,) else None), firstlevel=(1 if sp != (10,) else None), pstop=0.5) if sp != (10,) else [[0] * K] * 10
    X3 = [tp.val3(0, [0] + a)//3 if False else sum(dg * 3 ** i for i, dg in enumerate(a)) for a in ax]
    fs = rf.factor(m); res = []
    for _ in range(10):
        r = 0; mod = 1
        for p, k in fs:
            pk = p ** k
            rp = rng.randrange(p) * (pk // p) if rng.random() < 0.7 else rng.randrange(pk)      # mostly the top level of p
            if rng.random() < 0.25: rp = 0
            # combine
            for t in range(pk):
                if (r + mod * t) % pk == rp: r = r + mod * t; break
            mod *= pk
        res.append(r)
    return [rf.crt(a, q3, r, m) for a, r in zip(X3, res)]
def mut(rng, X, K, m):
    X = list(X); q3 = 3 ** K; i = rng.randrange(10); a, r = X[i] % q3, X[i] % m
    o = rng.choice(X)
    if rng.random() < 0.7: r = o % m if rng.random() < 0.5 else rng.randrange(m)
    else: a = a - (a % 3) + (a % 3) ; r = (r + rng.choice([1, m // rf.factor(m)[0][0]])) % m
    X[i] = rf.crt(a, q3, r, m); return X
if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time(); stats = {}; cnt = 0; npos = {}
    MODS = [(1, 5), (1, 7), (1, 35), (2, 5), (1, 25), (1, 55), (1, 175), (1, 245), (1, 385), (2, 35), (1, 65), (1, 455), (1, 77), (1, 5005), (1, 125), (1, 49)]
    if len(sys.argv) > 3 and sys.argv[3] == "small": MODS = [(1, 5), (1, 5), (1, 7), (1, 35), (2, 5), (1, 25), (2, 7), (1, 35), (2, 35)]
    SPS = [s for s in tp.O10]
    while time.time() - t0 < secs:
        K, m = rng.choice(MODS); n = 3 ** K * m; ds = rf.divisors(n); sp = rng.choice(SPS + [(5,3,2), (4,3,3), (5,3,2), (4,3,3), (10,)])
        X = build(rng, K, m, sp)
        f = tp.facts(X, n, ds); tp.check_ten(f, n, ds, stats); cnt += 1; cur = f['II'] if f['j'] < tp.INF else 0
        for _ in range(12):
            X2 = mut(rng, X, K, m); f2 = tp.facts(X2, n, ds)
            if f2['sp'] != f['sp']: continue
            tp.check_ten(f2, n, ds, stats); cnt += 1; c2 = f2['II'] if f2['j'] < tp.INF else 0
            if c2 + 3 * f2['Np'] >= cur + 3 * f['Np']: X, f, cur = X2, f2, c2
        if cur > 0: npos[f['sp']] = npos.get(f['sp'], 0) + 1
        if f['Np']: npos['Np>0'] = npos.get('Np>0', 0) + 1
    print('multisets of ten elements checked, all assertions held (Fact II10 by 3-split, O10+, |N\'| <= 2, U10): %d in %d s; seed %d' % (cnt, time.time() - t0, seed))
    print('climbs that ended with II(X) not empty, by 3-split:', {str(k): v for k, v in sorted(npos.items(), key=str)})
    for k in sorted(stats, key=str): print('%-18s %s' % (k, stats[k]))
