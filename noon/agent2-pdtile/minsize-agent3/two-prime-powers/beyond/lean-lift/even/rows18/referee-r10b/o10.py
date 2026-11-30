"""Referee r10b: Statement O10+ on ten elements.
(1) exhaustively on Z_27 and Z_81 (argument 'tree A'): every multiset of ten elements of Z_(3^A) up to the automorphisms of
    the 3-tree (which keep the set of signings bad at each 3^i, by (F1) with x = 1); the count of each representative
    is from the definition (cnt.py).  (2) 'rand SEED SECONDS': built multisets on moduli with 5, 7, 11, 13.
Asserted: |O*(X)| <= the number of the row of its 3-split (my reading of the rows of N1's proof of Theorem 5), <= 38."""
import sys, time, random
import numpy as np
from functools import lru_cache
from itertools import combinations_with_replacement
from cnt import divisors, bad_tab, v3, split3

ROW10 = {(10,): 0, (9, 1): 0, (8, 2): 16, (7, 3): 36, (6, 4): 12, (5, 5): 32, (8, 1, 1): 26, (7, 2, 1): 0,
         (6, 3, 1): 24, (5, 4, 1): 20, (6, 2, 2): 38, (5, 3, 2): 28, (4, 4, 2): 32, (4, 3, 3): 36}

@lru_cache(maxsize=None)
def trees(depth, w):
    """canonical multisets of w elements of Z_(3^depth), each a sorted tuple of residues, one for each orbit of the tree group"""
    if depth == 0: return ((0,) * w,)
    out = []
    for w1 in range(w, -1, -1):
        for w2 in range(min(w1, w - w1), -1, -1):
            w3 = w - w1 - w2
            if w3 > w2 or w3 < 0: continue
            parts = [trees(depth - 1, x) for x in (w1, w2, w3)]
            if w1 == w2 == w3: combos = combinations_with_replacement(parts[0], 3)
            elif w1 == w2: combos = ((a, b, c) for (a, b) in combinations_with_replacement(parts[0], 2) for c in parts[2])
            elif w2 == w3: combos = ((a, b, c) for a in parts[0] for (b, c) in combinations_with_replacement(parts[1], 2))
            else: combos = ((a, b, c) for a in parts[0] for b in parts[1] for c in parts[2])
            for (a, b, c) in combos:
                out.append(tuple(sorted([3 * x for x in a] + [3 * x + 1 for x in b] + [3 * x + 2 for x in c])))
    return tuple(out)

def ostar(X, n):
    j, cl = split3(X, n)
    if j is None: return (10,), 0, None
    divs = [d for d in divisors(n) if v3(d) >= j]
    t = bad_tab(X, n, [1] + divs)
    acc = np.zeros(1 << 9, dtype=bool)
    for d in divs: acc |= t[d]
    return tuple(len(c) for c in cl), 2 * int((acc & ~t[1]).sum()), j

def report(stat, fails):
    print("  by 3-split (multisets; largest |O*| met; the row): " + ", ".join("%s: %d; %d; %d" % (k, stat[k][0], stat[k][1], ROW10[k]) for k in sorted(stat, reverse=True)))
    print("  failures:", len(fails), fails[:5])

def main():
    stat = {}; fails = []; t0 = time.time()
    if sys.argv[1] == "tree":
        a = int(sys.argv[2]); n = 3 ** a; reps = trees(a, 10); levels = {}
        for X in reps:
            sp, o, j = ostar(list(X), n)
            s = stat.setdefault(sp, [0, 0]); s[0] += 1; s[1] = max(s[1], o)
            levels[j] = max(levels.get(j, 0), o)
            if o > ROW10[sp] or o > 38: fails.append((n, X, sp, o))
        print("exhaustive on Z_%d: %d multisets of ten elements up to the automorphisms of the 3-tree, %.0f seconds" % (n, len(reps), time.time() - t0))
        print("  largest |O*| by split level:", sorted(levels.items(), key=str))
        report(stat, fails)
    else:
        seed = int(sys.argv[2]); secs = float(sys.argv[3]); rng = random.Random(seed)
        mods = [45, 135, 405, 63, 189, 567, 315, 945, 99, 297, 117, 351, 495, 585, 693, 225, 441, 675, 1215, 1701]; cnt = 0
        while time.time() - t0 < secs:
            n = rng.choice(mods); a = v3(n); m = n // 3 ** a
            # residues modulo 3^a from a random tree shape, modulo m from few classes, pairs kept with some probability
            X3 = list(rng.choice(trees(a, 10))) if a <= 3 else [rng.choice([0, 1, 2, 3, 6, 9, 27, 28, 30, 54, 55]) + 27 * rng.randrange(2) for _ in range(10)]
            rng.shuffle(X3)
            k = rng.choice([1, 2, 2, 3, 3, 4, 5, 7]); pool = [rng.randrange(m) for _ in range(k)]
            if rng.random() < 0.5: Xm = [rng.choice(pool) for _ in range(10)]
            else:
                # tie the residues modulo m to the 3-tree: equal elements modulo 3^a get equal residues
                mp = {}; Xm = [mp.setdefault(x if rng.random() < 0.9 else (x, i), rng.choice(pool)) for i, x in enumerate(X3)]
            X = sorted((x3 * m * pow(m, -1, 3 ** a) + xm * 3 ** a * pow(3 ** a, -1, m)) % n for x3, xm in zip(X3, Xm))
            sp, o, j = ostar(X, n); cnt += 1
            s = stat.setdefault(sp, [0, 0]); s[0] += 1; s[1] = max(s[1], o)
            if o > ROW10[sp] or o > 38: fails.append((n, X, sp, o))
        print("built multisets of ten elements on %s: seed %d, %.0f seconds, %d multisets" % (mods, seed, secs, cnt))
        report(stat, fails)

main()
