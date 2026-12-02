# Referee: structured samples of fourteen / sixteen elements (few classes at 5, one full group with single elements
# at 7, at 11, at 13), the best of them annealed; multisets of the named kinds are excluded.  Exact counts (refcore).
import sys, time, random
import numpy as np
import unionhunt as uh

def comp(rnd, m, c, big=2):
    parts = [1] * c
    idx = [rnd.randrange(c) for _ in range(rnd.choice((1, big, big, 3)))]
    for _ in range(m - c):
        parts[rnd.choice(idx)] += 1
    return parts

def layout(rnd, m, q):
    p = 5 if q % 5 == 0 else 7 if q % 7 == 0 else q
    if p == 5:
        if q == 5:
            c = rnd.choice((1, 2, 2, 3, 5, 5)); parts = comp(rnd, m, c)
            lab = rnd.sample(range(5), c)
            d = [l for l, s in zip(lab, parts) for _ in range(s)]
        else:
            c = rnd.choice((1, 2, 2)); parts = comp(rnd, m, c) if c > 1 else [m]
            lab = rnd.sample(range(5), c); d = []
            for l, s in zip(lab, parts):
                if s >= 5 and rnd.random() < 0.8:
                    sub = comp(rnd, s, 5, big=1)
                else:
                    sub = comp(rnd, s, min(s, rnd.choice((1, 2))))
                sl = rnd.sample(range(5), len(sub))
                d += [l + 5 * t for t, u in zip(sl, sub) for _ in range(u)]
    else:
        r = rnd.random()
        if r < 0.15:
            d = [0] * m
        elif r < 0.3 and p == 7:
            parts = [2] * 7 if m == 14 else [4, 2, 2, 2, 2, 2, 2]
            d = [l for l, s in zip(range(7), parts) for _ in range(s)]
        else:
            parts = comp(rnd, m, p) if m >= p else [1] * m
            lab = rnd.sample(range(p), len(parts))
            d = [l for l, s in zip(lab, parts) for _ in range(s)]
        if q == 49:
            d = [x + 7 * rnd.choice((0, 0, 1)) for x in d]
    if rnd.random() < 0.7:
        rnd.shuffle(d)
    return d

if __name__ == '__main__':
    m = int(sys.argv[1]); mods = tuple(int(x) for x in sys.argv[2].split(',')); K = int(sys.argv[3]); steps = int(sys.argv[4]); seed = int(sys.argv[5]); tl = float(sys.argv[6])
    rnd = random.Random(seed); t0 = time.time(); n = 1
    for q in mods: n *= q
    pool = []; counted = 0; hist = {}
    for _ in range(K):
        cols = [layout(rnd, m, q) for q in mods]
        st = [[c[t] for c in cols] for t in range(m)]
        el = [uh.crt(x, mods) for x in st]
        if uh.named(el, n): continue
        v = uh.nprime_count(el, n); counted += 1
        hist[v] = hist.get(v, 0) + 1
        pool.append((v, st))
    pool.sort(key=lambda x: -x[0])
    print('m=%d Z_%d seed %d: %d structured multisets not of the named kinds counted; their |N\'|: %s' % (m, n, seed, counted, dict(sorted(hist.items(), reverse=True)[:8])))
    best = pool[0][0] if pool else -1; tot = counted
    for v, st in pool[:6]:
        if time.time() - t0 > tl: print('time limit'); break
        b, el, c, _ = uh.anneal(m, mods, steps, rnd.randrange(10 ** 6), start=st, T0=0.5)
        tot += c; best = max(best, b)
        print('  annealed from %d: %d counted, largest %d at %s' % (v, c, b, el)); sys.stdout.flush()
    print('m=%d Z_%d: %d multisets counted in all, the largest |N\'| of a multiset not of the named kinds: %d; %.0f s' % (m, n, tot, best, time.time() - t0))
