# Referee (main copy): the weights W_5 of Lemma W16 (2) and the two-sided set of Lemma S44, from the definitions.
import itertools
import numpy as np

WT = {0: 6, 2: 4, -2: 4, 4: 1, -4: 1}

def n5(sizes):
    """all signings of sum(sizes) elements (classes consecutive) with five equal class sums 2u, u = +1 or -1"""
    cls = []; s = 0
    for r in sizes:
        cls.append(list(range(s, s + r))); s += r
    out = []
    for u in (1, -1):
        per = []
        for cl in cls:
            per.append([sg for sg in itertools.product((1, -1), repeat=len(cl)) if sum(sg) == 2 * u])
        for combo in itertools.product(*per):
            out.append(sum(combo, ()))
    return np.array(out), cls

for sizes in ((4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)):
    S, cls = n5(sizes)
    # brute force check that these are ALL signings of 16 with five equal nonzero sums
    cnt = 0
    for g in range(1 << 16):
        sg = [1 - 2 * ((g >> t) & 1) for t in range(16)]
        sums = [sum(sg[t] for t in cl) for cl in cls]
        if len(set(sums)) == 1 and sums[0] != 0:
            cnt += 1
            assert abs(sums[0]) == 2
    assert cnt == len(S), (cnt, len(S))
    byp = {}
    for Y in itertools.combinations(range(16), 4):
        tau = -S[:, list(Y)].sum(1)
        W = sum(WT[int(t)] for t in tau)
        p = tuple(sum(1 for y in Y if y in cl) for cl in cls)
        byp.setdefault(p, set()).add(W)
    assert all(len(v) == 1 for v in byp.values())
    vals = sorted(((list(v)[0], p) for p, v in byp.items()), reverse=True)
    print("sizes", sizes, "|N_5| =", len(S), "; positions Y:", sum(1 for _ in itertools.combinations(range(16), 4)),
          "; vectors p:", len(byp), "; largest W_5 =", vals[0][0], "at p =", [p for w, p in vals if w == vals[0][0]])
    print("   W_5 by p (first twelve, largest first):", vals[:12])
    print("   smallest W_5:", vals[-1])

# Lemma S44: B = five classes of four; Y, Z two elements in each of two classes; j common classes.
idx = np.arange(1 << 20)
SG = (1 - 2 * ((idx[:, None] >> np.arange(20)) & 1)).astype(np.int8)
for j, (Y, Z) in {2: ([0, 1, 4, 5], [2, 3, 6, 7]), 1: ([0, 1, 4, 5], [2, 3, 8, 9]), 0: ([0, 1, 4, 5], [8, 9, 12, 13])}.items():
    C = [t for t in range(20) if t not in Y and t not in Z]
    def csum(M, t):
        cols = [e for e in M if e // 4 == t]
        if not cols:
            return np.zeros(1 << 20, dtype=np.int16)
        return SG[:, cols].sum(1).astype(np.int16)
    dY = [csum(C, t) - csum(Y, t) for t in range(5)]      # class sums of eta on A = C u Y  (eta = eps on C, -eps on Y)
    dZ = [csum(C, t) - csum(Z, t) for t in range(5)]      # class sums of eta' on A' = C u Z
    inA = np.ones(1 << 20, dtype=bool); inAp = np.ones(1 << 20, dtype=bool)
    for t in range(1, 5):
        inA &= dY[t] == dY[0]; inAp &= dZ[t] == dZ[0]
    inA &= dY[0] != 0; inAp &= dZ[0] != 0
    assert (np.abs(dY[0][inA]) == 2).all() and (np.abs(dZ[0][inAp]) == 2).all()
    sY = SG[:, Y].sum(1); sZ = SG[:, Z].sum(1); sC = SG[:, C].sum(1)
    both = inA & inAp
    two = both & (sY == sZ)
    print("S44, j =", j, ": eta in N_5(A):", int(inA.sum()), "; eta' in N_5(A'):", int(inAp.sum()), "; both:", int(both.sum()),
          "; both and sigma(Y) = sigma(Z):", int(two.sum()), "; of these with sigma(C) = sigma(Y):", int((two & (sC == sY)).sum()),
          "; both with u' = -u:", int((both & (dY[0] != dZ[0])).sum()))
