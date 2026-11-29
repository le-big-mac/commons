# Referee, part D (2): look for a multiset of 13 elements on an odd modulus with more than 1260 bad signings.
# Exact count from the definition by Ramanujan sums (see defcount.py), made fast with tables.
# usage: search13.py MODE SECONDS SEED      MODE: base | powers
import sys, time, random
from itertools import combinations
import numpy as np
from defcount import factor, divisors, mu

M = 13
TEMP = 0.0
B0 = [0, 11935, 8855, 13146, 12432, 11718, 11004, 6000, 10005, 14010, 3000, 7005, 11010]
PAIRS = list(combinations(range(M), 2))


def make_P():
    k = np.arange(1 << (M - 1), dtype=np.int64)
    S = np.ones((1 << (M - 1), M))
    for j in range(1, M):
        S[:, j] = 1.0 - 2.0 * ((k >> (j - 1)) & 1)
    P = np.empty((S.shape[0], len(PAIRS)))
    for c, (i, j) in enumerate(PAIRS):
        P[:, c] = S[:, i] * S[:, j]
    return P


P = make_P()
I_IDX = np.array([i for i, j in PAIRS])
J_IDX = np.array([j for i, j in PAIRS])


class Mod:
    def __init__(self, n):
        self.n = n
        self.ds = [d for d in divisors(n) if d > 1]
        self.tab = []
        for d in self.ds:
            R = np.zeros(d, dtype=np.int64)
            for g in divisors(d):
                R[::g] += mu(d // g) * g
            self.tab.append(R)
        self.diag = np.array([float(M * R[0]) for R in self.tab])
        self.pp = [p ** a for p, a in sorted(factor(n).items())]
        # CRT idempotents
        self.idem = []
        for q in self.pp:
            r = n // q
            self.idem.append(r * pow(r, -1, q) % n)

    def count(self, B):
        Bv = np.asarray(B, dtype=np.int64)
        diff = Bv[I_IDX] - Bv[J_IDX]
        Cm = np.empty((len(PAIRS), len(self.ds)))
        for k, d in enumerate(self.ds):
            Cm[:, k] = self.tab[k][diff % d]
        Q = P @ (2.0 * Cm) + self.diag[None, :]
        return 2 * int((Q == 0.0).any(axis=1).sum())

    def set_coord(self, b, ci, r):
        q = self.pp[ci]
        return (b + (r - b % q) * self.idem[ci]) % self.n


def neighbours_one(md, B):
    for i in range(M):
        for ci, q in enumerate(md.pp):
            for r in range(q):
                if r != B[i] % q:
                    C = list(B)
                    C[i] = md.set_coord(B[i], ci, r)
                    yield C


def neighbours_two(md, B):
    for i in range(M):
        for c1, c2 in combinations(range(len(md.pp)), 2):
            q1, q2 = md.pp[c1], md.pp[c2]
            for r1 in range(q1):
                if r1 == B[i] % q1:
                    continue
                b1 = md.set_coord(B[i], c1, r1)
                for r2 in range(q2):
                    if r2 == B[i] % q2:
                        continue
                    C = list(B)
                    C[i] = md.set_coord(b1, c2, r2)
                    yield C


def sweep(md, B, gen, label, t_end, stats):
    base = md.count(B)
    best, nb, ties, ups = base, 0, [], []
    for C in gen(md, B):
        if time.time() > t_end:
            label += " (CUT SHORT by the clock)"
            break
        c = md.count(C)
        nb += 1
        if c > best:
            best = c
        if c == base:
            ties.append(C)
        if c > base:
            ups.append((c, C))
    stats["counted"] += nb
    print(f"[n={md.n}] {label}: start {base}; neighbours counted {nb}; largest {best}; equal to start {len(ties)}; above start {len(ups)}", flush=True)
    for c, C in ups[:5]:
        print("   ABOVE:", c, C, flush=True)
    return ties, ups


def random_move(md, B, rng):
    C = list(B)
    kind = rng.random()
    if kind < 0.4:
        i = rng.randrange(M); ci = rng.randrange(len(md.pp))
        C[i] = md.set_coord(C[i], ci, rng.randrange(md.pp[ci]))
    elif kind < 0.7:
        i = rng.randrange(M)
        for ci in rng.sample(range(len(md.pp)), 2):
            C[i] = md.set_coord(C[i], ci, rng.randrange(md.pp[ci]))
    elif kind < 0.9:
        for i in rng.sample(range(M), 2):
            ci = rng.randrange(len(md.pp))
            C[i] = md.set_coord(C[i], ci, rng.randrange(md.pp[ci]))
    else:
        i = rng.randrange(M)
        C[i] = rng.randrange(md.n)
    return C


def walk(md, B, rng, t_end, stats, floor, label):
    cur, cc = list(B), md.count(B)
    best, bestB, steps, moved = cc, list(B), 0, 0
    seen_levels = {}
    while time.time() < t_end:
        C = random_move(md, cur, rng)
        c = md.count(C)
        steps += 1
        seen_levels[c] = seen_levels.get(c, 0) + 1
        if c > best:
            best, bestB = c, list(C)
            print(f"   [n={md.n}] {label}: new largest {c} {C}", flush=True)
        if c >= max(floor, cc) or (TEMP > 0 and rng.random() < 2.718281828 ** ((c - cc) / TEMP)):
            if C != cur:
                moved += 1
            cur, cc = C, c
        if TEMP > 0 and steps % 4000 == 0:
            cur, cc = list(B), md.count(B)   # back to the start
    stats["counted"] += steps
    top = sorted(seen_levels.items(), reverse=True)[:6]
    print(f"[n={md.n}] {label}: random moves counted {steps}; accepted (count not lower, at least {floor}) {moved}; largest {best} at {bestB}; top counts met (count: times) {top}", flush=True)
    return best, bestB


if __name__ == "__main__":
    global_dummy = None
    mode, secs, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    t0 = time.time()
    t_end = t0 + secs
    stats = {"counted": 0}
    if mode == "base":
        md = Mod(15015)
        print("check: part 0 multiset", md.count(B0), "; shared pattern", md.count([0, 1, 2, 3, 10014, 5010, 9015, 13020, 6300, 14595, 7875, 1155, 8085]), flush=True)
        ties1, _ = sweep(md, B0, neighbours_one, "one element, one residue changed", t_end, stats)
        ties2, _ = sweep(md, B0, neighbours_two, "one element, two residues changed", t_end, stats)
        # one-step sweeps from some of the ties
        pool = ties1 + ties2
        rng.shuffle(pool)
        for C in pool[:12]:
            if time.time() > t0 + 0.55 * secs:
                break
            sweep(md, C, neighbours_one, "from a tie: one element, one residue changed", t_end, stats)
        TEMP = 4.0
        walk(md, B0, rng, t0 + 0.7 * secs, stats, 1260, "annealed walk from part 0 (temperature 4, back to the start every 4000 moves)")
        TEMP = 12.0
        walk(md, B0, rng, t_end, stats, 1260, "annealed walk from part 0 (temperature 12, back to the start every 4000 moves)")
    elif mode == "powers":
        mods = [45045, 75075, 105105, 255255, 135135, 225225]
        share = secs / len(mods)
        for k, n in enumerate(mods):
            md = Mod(n)
            # lift part 0's multiset: same residues modulo the old prime powers, the smallest lift at the new one
            B = [b % 15015 for b in B0]
            Bl = []
            for b in B:
                x = 0
                for ci, q in enumerate(md.pp):
                    p = min(factor(q))
                    x = md.set_coord(x, ci, b % p if 15015 % p == 0 else 0)
                Bl.append(x)
            te = t0 + (k + 1) * share
            print(f"[n={n}] lifted start: {md.count(Bl)} {Bl}", flush=True)
            sweep(md, Bl, neighbours_one, "one element, one residue changed", t0 + (k + 0.45) * share, stats)
            sweep(md, Bl, neighbours_two, "one element, two residues changed", t0 + (k + 0.8) * share, stats)
            TEMP = 4.0
            walk(md, Bl, rng, te, stats, 1254, "annealed walk (temperature 4, back to the start every 4000 moves)")
            TEMP = 0.0
    print("multisets counted in this run:", stats["counted"], "; seconds", round(time.time() - t0), flush=True)
