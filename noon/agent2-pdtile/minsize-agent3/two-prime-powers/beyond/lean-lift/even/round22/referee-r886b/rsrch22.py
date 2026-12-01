# Referee's search inside the row (8,8,6) among multisets of eleven pairs (each element twice) on Z_n,
# n = 81*25*7*11 = 155925 (or another modulus given): exact count of the bad signings by the coefficient vectors
# c in {-1,0,1}^11 (pair i has sum 2 c_i; weight 2^(number of zeros)), every divisor, exact comparison.
# usage: rsrch22.py SECONDS SEED
import sys, time, random
import numpy as np
from itertools import product
import rlib
from runion import crt_value

MODS = (81, 25, 7, 11)
N = 81 * 25 * 7 * 11
DIVS = rlib.divisors(N)
FACS = {d: (sorted(rlib.factor(d).items()) if d > 1 else []) for d in DIVS}
CLO = np.array(list(product((1, 0, -1), repeat=6)), dtype=np.int32)      # pairs 0..5
CHI = np.array(list(product((1, 0, -1), repeat=5)), dtype=np.int32)      # pairs 6..10
WLO = (1 << (CLO == 0).sum(axis=1)).astype(np.int64)
WHI = (1 << (CHI == 0).sum(axis=1)).astype(np.int64)
W = (WHI[:, None] * WLO[None, :]).ravel()
rng_w = np.random.default_rng(7)
HW = rng_w.integers(-(1 << 62), 1 << 62, size=100000, dtype=np.int64)

def count_pairs(vals, n=N, divs=DIVS):
    """number of bad signings of the multiset in which every value of vals is taken twice"""
    seen = np.zeros(len(CHI) * len(CLO), dtype=bool)
    for d in divs:
        vecs = [rlib.sparse((b - vals[0]) % d, FACS[d]) for b in vals]
        keys = {}
        for v in vecs:
            for k in v:
                if k not in keys:
                    keys[k] = len(keys)
        K = len(keys)
        V = np.zeros((11, K), dtype=np.int32)
        for i, v in enumerate(vecs):
            for k, c in v.items():
                V[i, keys[k]] = c
        Plo = CLO @ V[:6]
        Phi = -(CHI @ V[6:])
        w = HW[:K]
        hlo = Plo.astype(np.int64) @ w
        hhi = Phi.astype(np.int64) @ w
        order = np.argsort(hlo, kind="stable")
        hs = hlo[order]
        left = np.searchsorted(hs, hhi, side="left")
        right = np.searchsorted(hs, hhi, side="right")
        cnt = right - left
        tot = int(cnt.sum())
        if tot == 0:
            continue
        ii = np.repeat(np.arange(len(hhi), dtype=np.int64), cnt)
        start = np.repeat(left, cnt)
        offs = np.arange(tot, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        jj = order[start + offs]
        ok = (Phi[ii] == Plo[jj]).all(axis=1)
        seen[ii[ok] * len(CLO) + jj[ok]] = True
    return int(W[seen].sum())

CLS = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2]      # the class modulo 3 of pair t: (8,8,6)

def value(state):
    return [crt_value(list(r), MODS) for r in state]

def from_values(vals):
    return [[v % q for q in MODS] for v in vals]

def order_by_class(vals):
    vs = sorted(vals, key=lambda v: (v % 3, v))
    cl = [v % 3 for v in vs]
    cnts = [cl.count(c) for c in range(3)]
    # put the classes in the order eight, eight, six
    byc = {c: [v for v in vs if v % 3 == c] for c in range(3)}
    cs = sorted(range(3), key=lambda c: -len(byc[c]))
    assert [len(byc[c]) for c in cs] == [4, 4, 3]
    return byc[cs[0]] + byc[cs[1]] + byc[cs[2]], cs

def neighbours_all(state):
    """every change of one coordinate of one pair that keeps the residue modulo 3"""
    for t in range(11):
        for j, q in enumerate(MODS):
            for r in range(q):
                if r == state[t][j]:
                    continue
                if j == 0 and r % 3 != state[t][0] % 3:
                    continue
                new = [row[:] for row in state]
                new[t][j] = r
                yield new

def random_move(state, rng):
    new = [row[:] for row in state]
    t = rng.randrange(11)
    j = rng.randrange(len(MODS))
    r = rng.random()
    if r < 0.45:
        u = rng.randrange(11)
        if j == 0:
            new[t][0] = new[t][0] % 3 + 3 * (new[u][0] // 3)
        else:
            new[t][j] = new[u][j]
    elif r < 0.8:
        if j == 0:
            new[t][0] = new[t][0] % 3 + 3 * rng.randrange(27)
        else:
            new[t][j] = rng.randrange(MODS[j])
    else:
        u = rng.randrange(11)
        if j == 0:
            a, b = new[t][0], new[u][0]
            new[t][0] = a % 3 + 3 * (b // 3)
            new[u][0] = b % 3 + 3 * (a // 3)
        else:
            new[t][j], new[u][j] = new[u][j], new[t][j]
    return new

if __name__ == "__main__":
    seconds, seed = float(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    seedvals = [13285, 15500, 20904, 54027, 55900, 58401, 99065, 119045, 124030, 127578, 140455]
    vals, cs = order_by_class(seedvals)
    st = from_values(vals)
    for t in range(11):
        # relabel the classes modulo 3 so that pair t has class CLS[t]: only the order matters for the count
        pass
    base = count_pairs(value(st))
    print("the multiset of Remark X by the pair count:", base, flush=True)
    assert base == 833956
    # (1) every single change
    best = base
    nb = 0
    hist = {}
    improving = []
    for new in neighbours_all(st):
        c = count_pairs(value(new))
        nb += 1
        hist[c] = hist.get(c, 0) + 1
        if c > base:
            improving.append((c, sorted(value(new))))
        if time.time() - t0 > seconds * 0.45:
            break
    print("single changes of one coordinate of one pair (class modulo 3 kept): tried", nb, "of", sum(1 for _ in neighbours_all(st)))
    print("  largest counts among them:", sorted(hist.items(), reverse=True)[:6])
    print("  above 833956:", improving[:5], flush=True)
    # (2) annealing: from the seed (low temperature) and from random starts
    best_all = (base, sorted(value(st)))
    evals = 0
    run = 0
    ends = []
    while time.time() - t0 < seconds:
        run += 1
        if run % 2 == 1:
            cur_st = [row[:] for row in st]
            T = 300.0
        else:
            cur_st = []
            for t in range(11):
                cur_st.append([CLS[t] + 3 * rng.randrange(27), rng.randrange(25), rng.randrange(7), rng.randrange(11)])
            # start structured: pairs (14,2,2,2,2) or (6,4,4,4,4) modulo 5 at random
            T = 3000.0
        cur = count_pairs(value(cur_st))
        loc = cur
        steps = 0
        while steps < 700 and time.time() - t0 < seconds:
            new = random_move(cur_st, rng)
            c = count_pairs(value(new))
            evals += 1
            steps += 1
            if c >= cur or rng.random() < pow(2.718281828, (c - cur) / T):
                cur_st, cur = new, c
            T = max(20.0, T * 0.992)
            if cur > loc:
                loc = cur
            if cur > best_all[0]:
                best_all = (cur, sorted(value(cur_st)))
                print("  NEW BEST of the row:", best_all, flush=True)
        ends.append((("seed" if run % 2 == 1 else "random"), loc))
    print("annealing runs:", len(ends), "evaluations", evals, "seconds %.0f" % (time.time() - t0))
    print("best count of each run:", ends)
    print("largest count met:", best_all)
    if best_all[0] > 836136:
        print("ABOVE THE THEOREM'S BOUND 836136")
    if best_all[0] > 836930:
        print("ABOVE THE RECORD 836930")
