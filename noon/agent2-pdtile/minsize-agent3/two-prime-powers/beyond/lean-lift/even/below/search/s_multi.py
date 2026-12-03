# Kind K4: three or four primes.  Elements are tuples of classes at the primes P (modulus = product).
# usage: python -B s_multi.py MODE SEED "5,7,11[,13]" ARG m [m ...]
#   MODE lists: every combination of even lists (all classes occupied, even sizes) at the primes: the TOP best lists at
#               each prime by its single-prime count (ARG = TOP; at the primes after the second also "prime not used");
#               2 random arrangements each; then a swap walk (two elements exchange their class at one prime) from the
#               best three.  No list is given to it.
#   MODE walk:  from a random start (every element a random class at every prime), one element (half of the time: two
#               elements of one class) changes its class at one
#               prime; accepted if (count, potential) does not fall (annealing on the count), ARG = steps.
#               potential = sum over the primes of (occupied classes - classes of odd size): a signing of sum != 0 that
#               is bad at a prime needs all classes occupied and of one parity.
import sys, json, math, random, time
import nlib
from s_lists import parts_exact


PAIRS = True


def main():
    mode = sys.argv[1]
    seed = int(sys.argv[2])
    P = [int(x) for x in sys.argv[3].split(',')]
    arg = int(sys.argv[4])
    ms = [int(a) for a in sys.argv[5:]]
    n = 1
    for p in P:
        n *= p
    out = open('results.jsonl', 'a')
    for m in ms:
        rng = random.Random(seed * 7919 + m)
        t0 = time.time()
        cache = {}
        skipped = [0]

        def val(els):
            res, mult = nlib.to_resmult([nlib.crt(e, P) for e in els], n)
            key = (tuple(res), tuple(mult))
            if key not in cache:
                try:
                    cache[key] = nlib.count(n, res, mult)
                except nlib.TooMany:
                    cache[key] = -1
                    skipped[0] += 1
            return cache[key]

        def potential(els):
            pot = 0
            for a, p in enumerate(P):
                sz = [0] * p
                for e in els:
                    sz[e[a]] += 1
                pot += sum(1 for s in sz if s) - sum(1 for s in sz if s % 2)
            return pot

        best = (-1, None)
        if mode == 'lists':
            tops = []
            for a, p in enumerate(P):
                ls = []
                if m >= 2 * p:
                    for half in parts_exact(m // 2, p):
                        sizes = [2 * h for h in half]
                        ls.append((nlib.count_prime(p, sizes), sizes))
                    ls.sort(reverse=True)
                    ls = [s for _, s in ls[:arg]]
                if a >= 2 or not ls:
                    ls.append(None)
                tops.append(ls)
            combos = [[]]
            for ls in tops:
                combos = [c + [l] for c in combos for l in ls]
            cands = []
            for combo in combos:
                for rep in range(2):
                    cols = []
                    for a, sizes in enumerate(combo):
                        if sizes is None:
                            col = [0] * m
                        else:
                            col = [c for c, s in enumerate(sizes) for _ in range(s)]
                            rng.shuffle(col)
                        cols.append(col)
                    els = [tuple(c[t] for c in cols) for t in range(m)]
                    v = val(els)
                    cands.append((v, els, combo))
                    if v > best[0]:
                        best = (v, els)
            n_lists = len(cache)
            cands.sort(key=lambda x: -x[0])
            for v0, els0, combo in cands[:3]:
                els = list(els0)
                cur = v0
                for step in range(400):
                    a = rng.randrange(len(P))
                    i, j = rng.randrange(m), rng.randrange(m)
                    if els[i][a] == els[j][a]:
                        continue
                    ei, ej = list(els[i]), list(els[j])
                    ei[a], ej[a] = ej[a], ei[a]
                    new_els = list(els)
                    new_els[i], new_els[j] = tuple(ei), tuple(ej)
                    v = val(new_els)
                    if v >= cur:
                        els, cur = new_els, v
                        if cur > best[0]:
                            best = (cur, els)
            desc = 'lists: %d combinations of lists x 2 arrangements, then swap walks; top %d lists a prime' % (len(combos), arg)
        else:
            els = [tuple(rng.randrange(p) for p in P) for _ in range(m)]
            cur = (val(els), potential(els))
            start_val = cur[0]
            best = (cur[0], list(els))
            for step in range(arg):
                temp = 0.02 * (1 - step / arg) + 0.0003
                i = rng.randrange(m)
                a = rng.randrange(len(P))
                c = rng.randrange(P[a])
                if c == els[i][a]:
                    continue
                e = list(els[i])
                e[a] = c
                new_els = list(els)
                new_els[i] = tuple(e)
                if PAIRS and rng.random() < 0.5:
                    # pair move: a second element of the same class at this prime goes with it
                    mates = [t for t in range(m) if t != i and els[t][a] == els[i][a]]
                    if mates:
                        t = rng.choice(mates)
                        e2 = list(els[t])
                        e2[a] = c
                        new_els[t] = tuple(e2)
                new = (val(new_els), potential(new_els))
                acc = new >= cur
                if not acc and new[0] < cur[0]:
                    acc = rng.random() < math.exp((new[0] - cur[0]) / (temp * max(best[0], 1)))
                if not acc and new[0] == cur[0]:
                    acc = rng.random() < 0.15
                if acc:
                    els, cur = new_els, new
                    if cur[0] > best[0]:
                        best = (cur[0], list(els))
            desc = 'walk with pair moves from a random start (count there: %d), %d steps' % (start_val, arg)
        res, mult = nlib.to_resmult([nlib.crt(e, P) for e in best[1]], n)
        val2, parts = nlib.count(n, res, mult, parts=True)
        assert val2 == best[0]
        lists = []
        for a, p in enumerate(P):
            sz = [0] * p
            for e in best[1]:
                sz[e[a]] += 1
            lists.append(sorted(sz, reverse=True))
        print('m=%d n=%d %s; seed %d: %d different multisets counted (%d not countable), best %d; lists %s; parts %s  [%.0f s]' % (
            m, n, desc, seed, len(cache), skipped[0], best[0], lists, parts, time.time() - t0), flush=True)
        out.write(json.dumps(dict(kind='K4 %s %s' % (mode, sys.argv[3]), m=m, n=n, res=res, mult=mult, count=best[0], counted=len(cache),
                                  seed=seed, lists=lists, parts=parts)) + '\n')
        out.flush()
    out.close()


main()
