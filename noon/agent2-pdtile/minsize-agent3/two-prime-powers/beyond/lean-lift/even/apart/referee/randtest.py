# Referee: point 2 of part 1 (bad signings = union of the events E(T, e), with the total 0 for even m) tested on random systems
# of singles, odd and even m, s = m included: the union, signing by signing, against my count from the definition (defcount.py).
# usage: randtest.py SECONDS SEED
import sys, time, random
from itertools import combinations, product
import numpy as np
from defcount import count_bad

PR = [3, 5, 7, 11, 13]


def union_count(sets, m):
    N = 1 << m
    x = np.arange(N, dtype=np.int64)  # bit j set = element j has the sign -
    pc = np.zeros(N, dtype=np.int16)
    for j in range(m):
        pc += ((x >> j) & 1).astype(np.int16)
    tot = m - 2 * pc
    P = sorted(sets)
    flat = {}
    for p in P:
        mask = sum(1 << j for j in sets[p])
        v = x & mask
        flat[p] = {1: v == 0, -1: v == mask}
    bad = tot == 0
    for k in range(1, len(P) + 1):
        for T in combinations(P, k):
            if any(sets[p] & sets[q] for p, q in combinations(T, 2)):
                continue
            for e in product((1, -1), repeat=k):
                t = sum(a * p for a, p in zip(e, T))
                ev = tot == t
                for a, p in zip(e, T):
                    ev &= flat[p][a]
                bad |= ev
    return int(bad.sum())


def multiset(sets, m):
    P = sorted(sets)
    L = 1
    for p in P:
        L *= p
    B = []
    for x in range(m):
        b = 0
        for p in P:
            r = sorted(sets[p]).index(x) + 1 if x in sets[p] else 0
            q = L // p
            b = (b + r * q * pow(q, -1, p)) % L
        B.append(b)
    return B, L


if __name__ == "__main__":
    secs, seed = float(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    n = diff = full = evenm = with3 = 0
    while time.time() - t0 < secs:
        m = rng.choice((6, 7, 8, 9, 10, 11, 12, 13, 14))
        P = [p for p in PR if p - 1 <= m and rng.random() < 0.75]
        if len(P) < 2:
            continue
        sets = {}
        mode = rng.random()
        pos = 0
        for p in P:
            if mode < 0.5 and pos + p - 1 <= m:      # kept apart while there is room
                sets[p] = frozenset(range(pos, pos + p - 1)); pos += p - 1
            else:
                sets[p] = frozenset(rng.sample(range(m), p - 1))
        B, L = multiset(sets, m)
        a = union_count(sets, m)
        b = count_bad(B, L)
        n += 1
        evenm += m % 2 == 0
        comp = [T for k in (2, 3) for T in combinations(P, k) if not any(sets[p] & sets[q] for p, q in combinations(T, 2))]
        full += any(sum(p - 1 for p in T) == m for T in comp)
        with3 += any(len(T) == 3 for T in comp)
        if a != b:
            diff += 1
            print("DIFFERENT:", m, {p: sorted(v) for p, v in sets.items()}, B, L, "union", a, "definition", b, flush=True)
    print(f"random systems compared {n}; different {diff}; with even m {evenm}; with a compatible set that uses all m elements (s = m) {full}; with three pairwise compatible primes {with3}; seconds {round(time.time() - t0)}", flush=True)
