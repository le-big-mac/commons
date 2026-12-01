# Referee: a TRUE count over all signings, straight from the criterion, for every explicit tree of small size.
# A tree with h levels: an int x (h = 0: a class of x elements modulo the highest power) or a tuple of one to three
# subtrees with h - 1 levels.  Each element gets its address (digits 0, 1, 2 from the top); a signing is bad at level j
# exactly if, for every address prefix of length j - 1 that occurs, the three sums over the next digit are equal.
# Counted: signings with total sum != 0 that are bad at some level.  Also checked on every tree and level:
#   Corollary 3 (balanced signings <= C0(x) for even x; <= C0(x)/2 if a class of odd size stands just above that level),
#   the inequality 2|R| - |R_0| <= C0(x) used for x = 6, 8, 10 (one class as "the rest"),
#   and the table method of alltrees.py against the true count.
# usage: brute_trees.py MODE ...   MODE all M H  (every tree of M elements with H levels) | MODE random SEED N MMAX HMAX
import sys, math, random, itertools
import numpy as np
from alltrees import splits, table_of_tree, value_of_table

def c0(s): return math.comb(s, s // 2) if s % 2 == 0 else 0

def trees(x, h, memo={}):
    """every tree of x elements with h levels, children in a fixed order (sizes non-increasing; equal sizes: index order)"""
    key = (x, h)
    if key in memo: return memo[key]
    if h == 0:
        res = [x]
    else:
        res = []
        for (a, b, c) in splits(x):
            A = trees(a, h - 1); B = trees(b, h - 1) if b else [None]; Cc = trees(c, h - 1) if c else [None]
            for i, t1 in enumerate(A):
                for j, t2 in enumerate(B):
                    if a == b and j < i: continue
                    for k, t3 in enumerate(Cc):
                        if b == c and c and k < j: continue
                        res.append(tuple(t for t in (t1, t2, t3) if t is not None))
    memo[key] = res
    return res

def addresses(tree, h, prefix=()):
    if h == 0:
        return [prefix] * tree
    out = []
    for d, sub in enumerate(tree):
        out += addresses(sub, h - 1, prefix + (d,))
    return out

_signs = {}
def signs(m):
    if m not in _signs:
        idx = np.arange(1 << m, dtype=np.int64)[:, None]
        _signs[m] = (2 * ((idx >> np.arange(m)) & 1) - 1).astype(np.int16)
    return _signs[m]

def true_counts(tree, h):
    """(count outside sum 0 bad at some level, list over levels j = 1..h of (balanced, balanced with sum 0, an odd class stands at depth j-1))"""
    addr = addresses(tree, h)
    m = len(addr)
    S = signs(m)
    total = S.sum(axis=1)
    anybad = np.zeros(1 << m, dtype=bool)
    per = []
    for j in range(1, h + 1):
        groups = {}
        for e, ad in enumerate(addr):
            groups.setdefault(ad[:j - 1], {}).setdefault(ad[j - 1], []).append(e)
        ok = np.ones(1 << m, dtype=bool)
        oddclass = False
        for pre, g in groups.items():
            if sum(len(v) for v in g.values()) % 2: oddclass = True
            sub = [S[:, g[d]].sum(axis=1) if d in g else np.zeros(1 << m, dtype=np.int16) for d in range(3)]
            ok &= (sub[0] == sub[1]) & (sub[1] == sub[2])
        anybad |= ok
        per.append((int(ok.sum()), int((ok & (total == 0)).sum()), oddclass))
    return int((anybad & (total != 0)).sum()), per

def check_tree(tree, h, stats):
    m = len(addresses(tree, h))
    cnt, per = true_counts(tree, h)
    tv = value_of_table(table_of_tree(tree, h))
    stats["trees"] += 1
    if tv != cnt:
        stats["table_mismatch"] += 1; print("TABLE MISMATCH", tree, h, cnt, tv, flush=True)
    if m % 2 == 0:
        for (nb, nb0, oddc) in per:
            stats["levels"] += 1
            if nb > c0(m): stats["cor3a"] += 1; print("COR3 FAILS", tree, h, nb, c0(m), flush=True)
            if oddc:
                stats["oddlevels"] += 1
                if 2 * nb > c0(m): stats["cor3b"] += 1; print("COR3 (odd) FAILS", tree, h, nb, c0(m), flush=True)
            if 2 * nb - nb0 > c0(m): stats["rest"] += 1; print("2R-R0 FAILS", tree, h, nb, nb0, c0(m), flush=True)
    return m, cnt

if __name__ == "__main__":
    D = {}
    for line in open("own_numbers-40.out"):
        if line.startswith("DNUM"):
            D[int(line.split("m=")[1].split(":")[0])] = int(line.split("even parts, two or three ")[1].split(";")[0])
    stats = dict(trees=0, table_mismatch=0, levels=0, oddlevels=0, cor3a=0, cor3b=0, rest=0)
    if sys.argv[1] == "all":
        M = int(sys.argv[2]); H = int(sys.argv[3])
        best = 0; arg = None; more = 0
        for tree in trees(M, H):
            m, cnt = check_tree(tree, H, stats)
            if cnt > best: best, arg = cnt, tree
            if M % 2 == 0 and cnt > D[M]: more += 1; print("MORE THAN D", tree, cnt, D[M], flush=True)
        dtxt = f"D({M})={D[M]}: {'equal' if best == D[M] else ('MORE' if best > D[M] else 'less')}; trees with more than D: {more}" if M % 2 == 0 else "(odd size: no D)"
        print(f"TRUECOUNT m={M} levels={H}: every tree, {stats['trees']} of them, counted over all {1 << M} signings; largest count outside sum 0 bad at a power of 3: {best} at {arg}; {dtxt}; "
              f"table method differs from the true count in {stats['table_mismatch']}; levels looked at {stats['levels']} (with an odd class {stats['oddlevels']}): Corollary 3 fails in {stats['cor3a']}, its odd half in {stats['cor3b']}, 2|R|-|R_0| <= C0 fails in {stats['rest']}")
    else:
        rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3]); MMAX = int(sys.argv[4]); HMAX = int(sys.argv[5])
        def rtree(x, h):
            if h == 0: return x
            while True:
                if x == 1 or rng.random() < 0.2:
                    sp = (x,)
                else:
                    a = rng.randrange(0, x + 1); b = rng.randrange(0, x - a + 1)
                    sp = tuple(t for t in (a, b, x - a - b) if t)
                if sp: break
            return tuple(rtree(t, h - 1) for t in sp)
        more = 0; two = 0
        for _ in range(N):
            m = rng.randrange(2, MMAX + 1); h = rng.randint(1, HMAX)
            tree = rtree(m, h)
            mm, cnt = check_tree(tree, h, stats)
            if m % 2 == 0 and cnt > D[m]: more += 1; print("MORE THAN D", tree, cnt, D[m], flush=True)
        print(f"TRUECOUNT random seed {sys.argv[2]}: trees {stats['trees']} (2 to {MMAX} elements, 1 to {HMAX} levels), each counted over all its signings; even sizes with more than D: {more}; "
              f"table method differs from the true count in {stats['table_mismatch']}; levels looked at {stats['levels']} (with an odd class {stats['oddlevels']}): Corollary 3 fails in {stats['cor3a']}, its odd half in {stats['cor3b']}, 2|R|-|R_0| <= C0 fails in {stats['rest']}")
