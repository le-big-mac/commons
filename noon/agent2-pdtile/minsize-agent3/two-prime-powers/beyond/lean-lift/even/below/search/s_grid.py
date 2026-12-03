# Kind K3: two primes p*q, annealing over the p x q table of multiplicities, exact count (count_two) as the objective.
# usage: python -B s_grid.py p q FAMILY SEED ITERS SECONDS START m [m ...]
#   FAMILY: A (any table) or B (every cell at most 2, every row and column occupied: L* = pq, classes modulo L* <= 2)
#   START:  random (m elements thrown uniformly into the cells; for B: into cells with fewer than 2);
#           randomg: the same, and among equal counts the walk prefers a larger potential (occupied rows and columns
#           minus rows and columns of odd size); built: start from the best list at p and the best list at q, filled
#           in from the corner (family A only), with the potential
# Moves: one element, or two elements of one cell, from a cell to another cell (any; half of the time within the row or column).
import sys, json, math, random, time
import nlib


def main():
    p, q = int(sys.argv[1]), int(sys.argv[2])
    fam = sys.argv[3]
    seed = int(sys.argv[4])
    iters = int(sys.argv[5])
    secs = float(sys.argv[6])
    start = sys.argv[7]
    ms = [int(a) for a in sys.argv[8:]]
    out = open('results.jsonl', 'a')
    for m in ms:
        rng = random.Random(seed * 1000 + m)
        t0 = time.time()
        cache = {}

        def val(mu):
            key = tuple(tuple(r) for r in mu)
            if key not in cache:
                cache[key] = nlib.count_two(p, q, mu)
            return cache[key]

        def ok(mu):
            if fam == 'A':
                return True
            if max(max(r) for r in mu) > 2:
                return False
            if any(sum(r) == 0 for r in mu):
                return False
            if any(sum(mu[i][j] for i in range(p)) == 0 for j in range(q)):
                return False
            return True

        def rand_start():
            while True:
                mu = [[0] * q for _ in range(p)]
                k = 0
                while k < m:
                    i, j = rng.randrange(p), rng.randrange(q)
                    if fam == 'B' and mu[i][j] >= 2:
                        continue
                    mu[i][j] += 1
                    k += 1
                if ok(mu):
                    return mu

        def pot(mu):
            if start == 'random':
                return 0
            v = 0
            for r in mu:
                t = sum(r)
                v += (1 if t else 0) - (t % 2)
            for j in range(q):
                t = sum(mu[i][j] for i in range(p))
                v += (1 if t else 0) - (t % 2)
            return v

        def built_start():
            from s_lists import parts_exact

            def best_list(pp):
                ls = [[2 * h for h in half] for half in parts_exact(m // 2, pp)]
                return max(ls, key=lambda l: nlib.count_prime(pp, l)) if ls else [m] + [0] * (pp - 1)
            r, c = best_list(p), best_list(q)
            mu = [[0] * q for _ in range(p)]
            if start == 'cross' and r[0] >= sum(c[1:]) and c[0] >= sum(r[1:]):
                # the small classes of p in the large class of q and the other way round; the rest in the corner
                for i in range(1, p):
                    mu[i][0] = r[i]
                for j in range(1, q):
                    mu[0][j] = c[j]
                mu[0][0] = r[0] - sum(c[1:])
                assert sum(map(sum, mu)) == m
                return mu
            i = j = 0
            while i < p and j < q:
                t = min(r[i], c[j])
                mu[i][j] += t
                r[i] -= t
                c[j] -= t
                if r[i] == 0:
                    i += 1
                elif c[j] == 0:
                    j += 1
            return mu

        mu = built_start() if start in ('built', 'cross') else rand_start()
        cur = val(mu)
        curpot = pot(mu)
        start_val = cur
        best = (cur, [r[:] for r in mu])
        it = 0
        restarts = 0
        last_improve = 0
        while it < iters and time.time() - t0 < secs:
            it += 1
            frac = it / iters
            temp = 0.03 * (1 - frac) + 0.0005
            i, j = rng.randrange(p), rng.randrange(q)
            if mu[i][j] == 0:
                continue
            mode = rng.random()
            if mode < 0.3:
                i2, j2 = i, rng.randrange(q)
            elif mode < 0.6:
                i2, j2 = rng.randrange(p), j
            else:
                i2, j2 = rng.randrange(p), rng.randrange(q)
            if (i2, j2) == (i, j):
                continue
            k = 2 if (mu[i][j] >= 2 and rng.random() < 0.6) else 1
            mu[i][j] -= k
            mu[i2][j2] += k
            if not ok(mu):
                mu[i][j] += k
                mu[i2][j2] -= k
                continue
            new = val(mu)
            newpot = pot(mu)
            scale = max(best[0], 1)
            if new > cur or (new == cur and (newpot >= curpot or rng.random() < 0.15)) or (
                    new < cur and rng.random() < math.exp((new - cur) / (temp * scale))):
                cur = new
                curpot = newpot
                if cur > best[0]:
                    best = (cur, [r[:] for r in mu])
                    last_improve = it
            else:
                mu[i][j] += k
                mu[i2][j2] -= k
            if it - last_improve > 2500 and rng.random() < 0.0005:
                mu = [r[:] for r in best[1]]
                cur = best[0]
                curpot = pot(mu)
                restarts += 1
        bmu = best[1]
        res = [nlib.crt([i, j], [p, q]) for i in range(p) for j in range(q) if bmu[i][j]]
        mult = [bmu[i][j] for i in range(p) for j in range(q) if bmu[i][j]]
        _, parts = nlib.count_two(p, q, bmu, parts=True)
        rows = sorted((sum(r) for r in bmu), reverse=True)
        colsz = sorted((sum(bmu[i][j] for i in range(p)) for j in range(q)), reverse=True)
        print('m=%d n=%d family %s seed %d: start %d (%s), %d steps, %d different tables counted, best %d; rows %s cols %s parts %s table %s  [%.0f s]' % (
            m, p * q, fam, seed, start_val, start, it, len(cache), best[0], rows, colsz, parts, bmu, time.time() - t0), flush=True)
        out.write(json.dumps(dict(kind='K3%s anneal two primes %s' % ({'random': '', 'randomg': 'g (with potential)', 'built': 'b (from built start)', 'cross': 'c (from the cross start)'}[start], fam), family=fam, m=m, n=p * q, res=res, mult=mult, count=best[0],
                                  counted=len(cache), seed=seed, start=start_val, rows=rows, cols=colsz, parts=parts)) + '\n')
        out.flush()
    out.close()


main()
