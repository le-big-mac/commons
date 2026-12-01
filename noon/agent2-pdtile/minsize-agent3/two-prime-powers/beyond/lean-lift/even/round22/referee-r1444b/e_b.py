# Referee b, for part E (mine): the weight of the signings of eighteen elements, outside sum 0, that have seven equal
# sums in every group of one level of 7 (the signings of T18's Lemma N18 (a) of the kind 7), at its largest over all
# positions of four marked elements, for every structure of the level that has such a signing.
import itertools
import numpy as np
from math import comb

WTAB = np.array([comb(4, (4 + t) // 2) if t % 2 == 0 else 0 for t in range(-4, 5)], dtype=np.int64)
SUB4 = np.array(list(itertools.combinations(range(18), 4)), dtype=np.int64)
m = 18
idx = np.arange(1 << m, dtype=np.int64)
SG = [(1 - 2 * ((idx >> k) & 1)).astype(np.int8) for k in range(m)]

def run(full_groups, rest):
    # full_groups: list of lists of sizes (seven each); rest: sizes of the subclasses of groups that are not full
    pos = 0
    ok = np.ones(1 << m, dtype=bool)
    tot = np.zeros(1 << m, dtype=np.int8)
    for g in full_groups:
        sums = []
        for r in g:
            s = np.zeros(1 << m, dtype=np.int8)
            for k in range(pos, pos + r):
                s += SG[k]
            pos += r
            sums.append(s)
            tot += s
        for s in sums[1:]:
            ok &= (s == sums[0])
    for r in rest:
        s = np.zeros(1 << m, dtype=np.int8)
        for k in range(pos, pos + r):
            s += SG[k]
        pos += r
        ok &= (s == 0)
    assert pos == m
    ok &= (tot != 0)
    sel = np.nonzero(ok)[0]
    S = 1 - 2 * ((sel[:, None] >> np.arange(18)[None, :]) & 1)
    tau = -S[:, SUB4].sum(axis=2)
    W = WTAB[tau + 4].sum(axis=0)
    best = int(W.max())
    return len(sel), best, [int(x) for x in SUB4[int(W.argmax())]]

if __name__ == "__main__":
    structs = [
        ([[2] * 7], [4]), ([[2] * 7], [2, 2]), ([[4] + [2] * 6], [2]), ([[4, 4] + [2] * 5], []), ([[6] + [2] * 6], []),
        ([[1] * 7, [1] * 7], [4]), ([[1] * 7, [1] * 7], [2, 2]), ([[3] + [1] * 6, [1] * 7], [2]), ([[5] + [1] * 6, [1] * 7], []),
        ([[3, 3] + [1] * 5, [1] * 7], []), ([[3] + [1] * 6, [3] + [1] * 6], []),
    ]
    allbest = 0
    for fg, rest in structs:
        cnt, best, where = run(fg, rest)
        allbest = max(allbest, best)
        print("full groups", fg, "other subclasses", rest, ": signings outside sum 0:", cnt, "; largest weight over the 3060 positions:", best, "at positions", where)
    print("largest weight of all structures:", allbest)
    assert allbest == 138
    # completeness of the list: a full group with even sizes has at least 14 elements and common sum +-2; full groups with odd
    # sizes come in pairs, each with a single element (seven odd sizes of at least 3 are 21), totals 7, 9, 11; checked here:
    found = set()
    def parts(total, k, mx):
        if k == 0:
            if total == 0:
                yield ()
            return
        for f in range(min(total - (k - 1), mx), 0, -1):
            for r in parts(total - f, k - 1, f):
                yield (f,) + r
    groups = []
    for t in range(7, 19):
        for p in parts(t, 7, t):
            if len(set(x % 2 for x in p)) == 1:
                groups.append(p)
    for k in range(1, 3):
        for combo in itertools.combinations_with_replacement(groups, k):
            t = sum(sum(g) for g in combo)
            if t > 18 or (18 - t) % 2:
                continue
            # common sums s_g with |s_g| <= least size, parity of the sizes, total not 0
            rngs = [range(-min(g), min(g) + 1, 1) for g in combo]
            okc = False
            for ss in itertools.product(*rngs):
                if all((s - g[0]) % 2 == 0 for s, g in zip(ss, combo)) and sum(ss) != 0:
                    okc = True
            if okc:
                found.add((tuple(sorted(combo, reverse=True)), 18 - t))
    want = set()
    for fg, rest in structs:
        want.add((tuple(sorted((tuple(g) for g in fg), reverse=True)), sum(rest)))
    print("structures with a signing outside sum 0 (full groups; number of other elements):", sorted(found))
    assert found == want, (found - want, want - found)
    print("the list is complete (three full groups need 21 elements)")
