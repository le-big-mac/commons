"""Hill-climbing for a large K_same over decorations with multiplicities on Z_L (exact values by kmult.analyse).

usage: hill.py L rmax seconds seed [start]     start: b1^k1,b2^k2,... (optional; else random starts)
Moves: add one or two copies at a residue, remove one or two, move one copy or a whole residue to another residue.
A move is taken if K_same does not fall (ties with probability 0.3).  Restarts when 150 moves in a row fail.
The number of states prod(k_j + 1) is kept below SMAX.  Prints every new record of the run and, at the end, the best.
"""
import sys, time, random
from fractions import Fraction
from kmult import analyse, parse, merge

import os
SMAX = int(os.environ.get("HILL_SMAX", "400000"))


def nstates(D):
    n = 1
    for k in D.values():
        n *= k + 1
    return n


def rnd_start(L, rmax, rng):
    D = {}
    r0 = rng.randint(4, max(4, rmax - 2))
    while sum(D.values()) < r0:
        b = rng.randrange(1, L)
        k = rng.choice((1, 2, 2, 2, 4))
        D[b] = D.get(b, 0) + k
        if nstates(D) > SMAX or sum(D.values()) > rmax:
            D[b] -= k
            if D[b] == 0:
                del D[b]
            break
    return D


def move(D, L, rmax, rng):
    E = dict(D)
    kind = rng.random()
    keys = list(E)
    if kind < 0.3 or not keys:
        b = rng.randrange(1, L) if rng.random() < 0.5 or not keys else rng.choice(keys)
        E[b] = E.get(b, 0) + rng.choice((1, 2))
    elif kind < 0.5:
        b = rng.choice(keys)
        E[b] -= min(E[b], rng.choice((1, 2)))
    elif kind < 0.8:
        b = rng.choice(keys)
        c = rng.randrange(1, L)
        k = 1 if rng.random() < 0.5 else E[b]
        E[b] -= k
        E[c] = E.get(c, 0) + k
    else:
        b = rng.choice(keys)
        c = rng.choice(keys)
        if b != c:
            E[b] -= 1
            E[c] += 1
    E = {b: k for b, k in E.items() if k > 0}
    if not E or sum(E.values()) > rmax or nstates(E) > SMAX:
        return None
    return E


def fmt(D):
    return ",".join(f"{b}^{k}" for b, k in sorted(D.items()))


if __name__ == '__main__':
    L = int(sys.argv[1]); rmax = int(sys.argv[2]); secs = float(sys.argv[3]); seed = int(sys.argv[4])
    start = dict(merge(parse(sys.argv[5]))) if len(sys.argv) > 5 else None
    rng = random.Random(seed)
    t0 = time.time()
    best = (Fraction(0), None)
    evals = 0; restarts = 0
    while time.time() - t0 < secs:
        D = dict(start) if start and restarts == 0 else rnd_start(L, rmax, rng)
        restarts += 1
        cur = analyse(L, list(D.items()))[0]; evals += 1
        fails = 0
        while fails < 150 and time.time() - t0 < secs:
            E = move(D, L, rmax, rng)
            if E is None:
                fails += 1
                continue
            k = analyse(L, list(E.items()))[0]; evals += 1
            if k > cur or (k == cur and rng.random() < 0.3):
                if k > cur:
                    fails = 0
                else:
                    fails += 1
                D, cur = E, k
            else:
                fails += 1
        if cur > best[0]:
            best = (cur, dict(D))
            ks, ko, per = analyse(L, list(D.items()))
            print(f"record Z_{L} r={sum(D.values())} K_same={ks}={float(ks):.6f} D={fmt(D)} | " +
                  "; ".join(f"{d}:{s}" for d, (s, o) in per.items() if s), flush=True)
    print(f"END Z_{L} rmax={rmax} seed={seed} secs={secs} restarts={restarts} evaluations={evals} best={best[0]}={float(best[0]):.6f} D={fmt(best[1])}")
