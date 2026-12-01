"""Role K23.  A second computation of the table of Lemma Z23, by another method: for every structure (from a list of
structures made here by its own recursion, held against the list of zq23.py) and every placement of S_3, S_5, S_7,
the sets F_q(P; v, e) for P empty and the admissible pairs are LISTED as sets of signings of twenty-three elements,
and the size of their union is held against the value of zq23.table (which is a sum of products of binomial
numbers).  So this checks the numbers, the list of structures, and that the sets of one q are disjoint."""
from itertools import combinations, product
import zq23
M = 23
def parts2(n, least=2):
    """partitions of n into parts >= 2, smallest part first"""
    if n == 0: return [()]
    out = []
    for a in range(least, n + 1):
        if n - a == 0 or n - a >= a:
            out += [(a,) + rest for rest in parts2(n - a, a)]
    return out
def my_structures(q):
    out = set()
    for r in range(0, q):
        k = q - r
        for tsum in range(2 * r, M - k + 1):
            for Ts in parts2(tsum):
                if len(Ts) != r: continue
                R = M - k - tsum
                for Us in parts2(R): out.add((k, tuple(sorted(Ts, reverse=True)), tuple(sorted(Us, reverse=True))))
    return out
def mk(s):
    r = 0
    for x in s: r |= 1 << x
    return r
def union_size(q, k, Ts, Us, pl):
    # elements: the pieces as blocks, then the single elements
    blocks = []; pos = 0
    for size in list(Ts) + list(Us): blocks.append(list(range(pos, pos + size))); pos += size
    singles = list(range(pos, M)); assert len(singles) == k
    used = [0] * len(blocks); S = {}
    for p, j in zip((3, 5, 7), pl):
        if j is None: continue
        S[p] = frozenset(blocks[j][used[j]:used[j] + p - 1]); used[j] += p - 1
        assert len(S[p]) == p - 1
    home = {p: j for p, j in zip((3, 5, 7), pl) if j is not None}
    out = set(); f0 = 0
    for P in ((), (3, 5), (3, 7), (5, 7)):
        if any(p not in S for p in P): continue
        for v in (1, -1):
            for es in product((1, -1), repeat=len(P)):
                base = mk(singles) if v == -1 else 0
                for p, e in zip(P, es):
                    if e == -1: base |= mk(S[p])
                choices = []
                for j, bl in enumerate(blocks):
                    fixed = frozenset().union(*[S[p] for p in P if home[p] == j]) if P else frozenset()
                    free = [x for x in bl if x not in fixed]
                    target = (v if j < len(Ts) else 0) + sum(e for p, e in zip(P, es) if home[p] == j)
                    if abs(target) > len(free) or (len(free) - target) % 2: choices = None; break
                    choices.append([mk(c) for c in combinations(free, (len(free) - target) // 2)])
                if choices is None: continue
                for ch in product(*choices):
                    x = base
                    for c in ch: x |= c
                    out.add(x)
        if P == (): f0 = len(out)
    return len(out), f0
for q in (11, 13, 17, 19):
    st = zq23.structures(q); mine = my_structures(q)
    assert set(st) == mine and len(st) == len(mine), q
    tb = zq23.table(q); n = 0; best = {}
    for val, f0, terms, (k, Ts, Us), pl in tb:
        u, u0 = union_size(q, k, Ts, Us, pl)
        assert u == val and u0 == f0, (q, k, Ts, Us, pl, u, val)
        n += 1; best[u] = best.get(u, 0) + 1
    vals = sorted(best, reverse=True)
    print('q = %d: structures %d (the same list by a second recursion: asserted); structures with placements: %d; for every one the union of the listed sets has the size of the table (asserted); the values from the top: %s; placements with the largest value: %d' % (q, len(st), n, vals[:6], best[vals[0]]))
