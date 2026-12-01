# Referee's own search for a triple (two classes of eight, a class of six) with more than 16192 triples of
# bad signings bad at one common divisor and not all of sum 0.  Counts from the definition (reftrip.profile).
import sys, time, random, math
from reftrip import profile, triple_count, gen_class, new_stats, check_class

MODS = [(4, ()), (5, ()), (4, (5,)), (4, (7,)), (3, (5,)), (3, (7,)), (3, (5, 7)), (3, (25,)), (4, (25,)), (4, (5, 7)),
        (2, (5, 7)), (2, (25,)), (2, (25, 7))]

cache = {}


def prof(el, n):
    key = (tuple(sorted(x % n for x in el)), n)
    p = cache.get(key)
    if p is None:
        if len(cache) > 3000:
            cache.clear()
        p = profile(list(key[0]), n)
        cache[key] = p
    return p


def score(tr, n):
    return triple_count(prof(tr[0], n), prof(tr[1], n), prof(tr[2], n))


def deltas(n, k, qs):
    out = []
    for i in range(1, k + 1):
        out += [n // 3 ** i, -(n // 3 ** i)]
    for q in qs:
        p = 5 if q % 5 == 0 else 7
        # steps of n/p, n/p^2 ...
        pw = p
        while q % pw == 0:
            out += [n // pw, 2 * (n // pw), -(n // pw)]
            pw *= p
    return [d for d in out if d]


def main():
    seed = int(sys.argv[1])
    secs = float(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    best_all = 0
    arg_all = None
    evals = 0
    starts = 0
    hist = {}
    above = []
    while time.time() - t0 < secs:
        k, qs = rng.choice(MODS)
        n = 3 ** k
        for q in qs:
            n *= q
        mult = n // 3 ** k
        kind = rng.random()
        if len(sys.argv) > 3 and sys.argv[3] == 'random':
            kind = 1.0          # random starts only: no start at the extremal triple
        if kind < 0.35:
            # the extremal triple, levels in a random order, some elements moved
            lev = [1, 2, 3]
            if k >= 4 and rng.random() < 0.5:
                lev = rng.sample(range(1, k + 1), 3)
            rng.shuffle(lev)
            tr = [[(mult * x * 3 ** (lev[0] - 1)) % n for x in [0, 0, 0, 0, 1, 1, 2, 2]],
                  [(mult * x * 3 ** (lev[1] - 1)) % n for x in [0, 0, 0, 0, 1, 1, 2, 2]],
                  [(mult * x * 3 ** (lev[2] - 1)) % n for x in [0, 0, 1, 1, 2, 2]]]
            for _ in range(rng.randrange(0, 4)):
                c = rng.randrange(3)
                i = rng.randrange(len(tr[c]))
                tr[c][i] = rng.randrange(n)
        else:
            tr = [gen_class(8, k, qs, rng), gen_class(8, k, qs, rng), gen_class(6, k, qs, rng)]
        dl = deltas(n, k, qs)
        cur = score(tr, n)
        evals += 1
        starts += 1
        best = cur
        T = 400.0
        steps = 0
        while steps < 400 and time.time() - t0 < secs:
            steps += 1
            c = rng.randrange(3)
            new = [list(x) for x in tr]
            cl = new[c]
            i = rng.randrange(len(cl))
            r = rng.random()
            if r < 0.6:
                d = rng.choice(dl)
            elif r < 0.8:
                d = rng.randrange(n)
            else:
                # copy another element of the class (make a pair)
                d = cl[rng.randrange(len(cl))] - cl[i]
            old = cl[i]
            same = [t for t in range(len(cl)) if cl[t] == old]
            if rng.random() < 0.4 and len(same) > 1:
                # move all equal elements together
                for t in same:
                    cl[t] = (cl[t] + d) % n
            else:
                cl[i] = (old + d) % n
            sc = score(new, n)
            evals += 1
            if sc > 16192:
                above.append((sc, n, new))
                print("ABOVE 16192:", sc, n, new, flush=True)
            if sc >= cur or rng.random() < math.exp((sc - cur) / T):
                tr, cur = new, sc
                if cur > best:
                    best = cur
            T = max(20.0, T * 0.99)
        hist[n] = max(hist.get(n, 0), best)
        if starts % 25 == 0:
            print("   after %.0f s: starts %d, counts of triples %d, largest count so far %d, above 16192: %d"
                  % (time.time() - t0, starts, evals, max(best_all, best), len(above)), flush=True)
        if best > best_all:
            best_all, arg_all = best, (n, [sorted(x) for x in tr], cur)
    print("seed", seed, "seconds %.0f" % (time.time() - t0), "starts", starts, "counts of triples (evaluations)", evals)
    print("largest count met by modulus:", dict(sorted(hist.items())))
    print("largest count met:", best_all, "; last state of that start:", arg_all)
    print("triples above 16192:", len(above))


if __name__ == '__main__':
    main()
