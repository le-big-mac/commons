# Proposition R, the four cases, state by state (= signing by signing) and DIVISOR BY DIVISOR:
# for every state of D = Lambda(P) u D_1 and every d | L, the evaluator's (exists, value) against the text's cases.
# usage: testR.py seed n_per_kind
import sys, random, math, time
import numpy as np
from ev import *

def build(rng, k, mq, d1_groups, d1_mult):
    qs = sorted(mq)
    L = 3 ** k
    for q in qs: L *= q ** mq[q]
    aq = {}; common = {}
    for q in qs:
        a = rng.randrange(1, q); aq[q] = a
        common[q] = a + q * rng.randrange(q ** (mq[q] - 1))
    def res3(t):
        return t + 3 * rng.randrange(3 ** (k - 1))
    x1 = crt([(res3(1), 3 ** k)] + [(common[q], q ** mq[q]) for q in qs])
    x2 = crt([(res3(2), 3 ** k)] + [(common[q], q ** mq[q]) for q in qs])
    groups = [(x1, 2), (x2, 2)]
    Ridx = {q: [] for q in qs}
    for q in qs:
        for c in range(1, q):
            if c == aq[q]: continue
            rq = c + q * rng.randrange(q ** (mq[q] - 1))
            x = crt([(0, 3 ** k)] + [((rq if q2 == q else 0), q2 ** mq[q2]) for q2 in qs])
            Ridx[q].append(len(groups)); groups.append((x, 2))
    base = 3
    for q in qs: base *= q
    n1 = rng.randint(0, d1_groups)
    d1idx = []
    prs = [3] + qs
    kind = "D1 empty" if n1 == 0 else "D1 even mult"
    for _ in range(n1):
        t = rng.randrange(L // base)
        if rng.random() < 0.5:
            t = (t * rng.choice(prs)) % (L // base)
        if rng.random() < 0.25:
            t = (t * rng.choice(prs)) % (L // base)
        n = rng.randint(1, d1_mult)
        if n % 2: kind = "D1 with an odd mult"
        d1idx.append(len(groups)); groups.append(((base * t) % L, n))
    return L, groups, qs, Ridx, d1idx, kind

def check(L, groups, qs, Ridx, d1idx, S=None, W=None):
    ds = divisors(L)
    sampled = S is not None
    if not sampled: S, W = states_of(groups)
    ns = S.shape[0]
    ex, val = values(L, groups, S, ds)
    m1 = np.zeros(len(groups), dtype=bool); m1[d1idx] = True
    ex1, val1 = values(L, groups, S, ds, mask=m1)
    s1 = S[:, 0].astype(np.int64); s2 = S[:, 1].astype(np.int64)
    C = {q: S[:, Ridx[q]].astype(np.int64) for q in qs}
    inN = {q: ~np.any(C[q] != 0, axis=1) for q in qs}
    kappa = np.zeros(ns, dtype=np.int64)
    for q in qs:
        kappa -= np.where(inN[q], 0, C[q].sum(axis=1))
    v1 = val[:, 0]; assert ds[0] == 1
    case1 = (s1 == 0) & (s2 == 0)
    case2 = (s1 == -s2) & (s1 != 0)
    case3 = (s1 == s2) & (s1 != 0)
    case4 = (s1 == 0) ^ (s2 == 0)
    assert np.all(case1.astype(int) + case2 + case3 + case4 == 1)
    pex = np.zeros_like(ex); pval = np.zeros_like(val)
    Ssum = s1 + s2
    for j, d in enumerate(ds):
        T = [q for q in qs if d % q == 0]
        tin = np.ones(ns, dtype=bool)
        for q in T: tin &= inN[q]
        e12 = tin & ex1[:, j]
        v12 = val1[:, j] + kappa
        # (i)
        pe = case1 & e12
        # (ii)
        if d % 3 != 0:
            pe = pe | (case2 & e12)
        pv = np.where(case1 | case2, v12, 0)
        # (iii)
        if d == 1:
            pe = pe | case3 | case4; pv = np.where(case3 | case4, v1, pv)
        elif d == 3:
            pe = pe | case3; pv = np.where(case3, v1 + 3 * s1, pv)
        elif d % 3 == 0 and (d // 3) in qs:
            q = d // 3
            cond = np.all(C[q] == (-s1)[:, None], axis=1)
            pe = pe | (case3 & cond); pv = np.where(case3, v1 - (q - 3) * s1, pv)
        if d in qs:
            q = d
            cond = np.all(C[q] == Ssum[:, None], axis=1)
            pe = pe | (case4 & cond); pv = np.where(case4, v1 + q * Ssum, pv)
        pex[:, j] = pe; pval[:, j] = pv
    bad = (pex != ex) | (pex & ex & (pval != val))
    nbad = int(bad.sum())
    # the sets, and "all distinct" in (iii), (iv)
    cd = count_distinct(ex, val); raw = ex.sum(axis=1)
    notdistinct = int(np.sum((case3 | case4) & (cd != raw)))
    # the set statement of cases (i), (ii): V(D) = kappa + V(D_1 mod L_N)  resp.  kappa + V(D_1 mod L°_N)
    exN = np.zeros_like(ex); exN0 = np.zeros_like(ex)
    for j, d in enumerate(ds):
        tin = np.ones(ns, dtype=bool)
        for q in qs:
            if d % q == 0: tin &= inN[q]
        exN[:, j] = tin & ex1[:, j]
        exN0[:, j] = exN[:, j] if d % 3 else False
    valk = val1 + kappa[:, None]
    setbad = int(np.sum(case1 & ~same_sets(ex, val, exN, valk))) + int(np.sum(case2 & ~same_sets(ex, val, exN0, valk)))
    cnt = {"i": int(case1.sum()), "ii": int(case2.sum()), "iii": int(case3.sum()), "iv": int(case4.sum())}
    wcnt = {"i": int(W[case1].sum()), "ii": int(W[case2].sum()), "iii": int(W[case3].sum()), "iv": int(W[case4].sum())}
    # law of N: weight of {q in N}
    lawbad = 0
    tot = int(W.sum())
    for q in ([] if sampled else qs):
        if Fraction(int(W[inN[q]].sum()), tot) != Fraction(1, 2 ** (q - 2)): lawbad += 1
    return nbad, notdistinct, setbad, lawbad, cnt, wcnt, ns * len(ds), bad

if __name__ == "__main__":
    seed = int(sys.argv[1]); nper = int(sys.argv[2])
    rng = random.Random(seed)
    kinds = [
        ("P empty, k<=3", lambda: (rng.randint(1, 3), {}, 5, 3)),
        ("{5}, k<=3, m<=2", lambda: (rng.randint(1, 3), {5: rng.randint(1, 2)}, 4, 3)),
        ("{5}, k<=2, m=3", lambda: (rng.randint(1, 2), {5: 3}, 3, 3)),
        ("{7}, k<=2, m<=2", lambda: (rng.randint(1, 2), {7: rng.randint(1, 2)}, 4, 3)),
        ("{11}, k=1, m=1", lambda: (1, {11: 1}, 2, 2)),
        ("{5,7}, k<=2, m=1", lambda: (rng.randint(1, 2), {5: 1, 7: 1}, 3, 2)),
        ("{5,7}, k=1, m5=2, m7=1", lambda: (1, {5: 2, 7: 1}, 3, 2)),
        ("{5,7}, k=1, m5=1, m7=2", lambda: (1, {5: 1, 7: 2}, 2, 2)),
        ("{5,7}, k=2, m5=2, m7=2", lambda: (2, {5: 2, 7: 2}, 2, 2)),
    ]
    t0 = time.time()
    total = {"dec": 0, "pairs": 0, "bad": 0, "notdistinct": 0, "setbad": 0, "lawbad": 0}
    for name, gen in kinds:
        nd = 0; npairs = 0; bad = 0; nds = 0; sb = 0; lb = 0
        cc = {"i": 0, "ii": 0, "iii": 0, "iv": 0}; d1k = {}
        n_here = nper if "k=2, m5=2, m7=2" not in name else max(1, nper // 10)
        for _ in range(n_here):
            k, mq, g, m = gen()
            L, groups, qs, Ridx, d1idx, kind = build(rng, k, mq, g, m)
            nbad, notd, setbad, lawbad, cnt, wcnt, npr, badm = check(L, groups, qs, Ridx, d1idx)
            nd += 1; npairs += npr; bad += nbad; nds += notd; sb += setbad; lb += lawbad
            d1k[kind] = d1k.get(kind, 0) + 1
            for c in cc: cc[c] += cnt[c]
            if nbad or notd or setbad or lawbad:
                print("FAILURE", name, "L =", L, "groups =", groups, "nbad", nbad, notd, setbad, lawbad, flush=True)
        print(f"{name}: {nd} decorations ({d1k}); {npairs} pairs (state, divisor); states by case {cc}; "
              f"mismatches {bad}; not-distinct {nds}; set mismatches {sb}; law-of-N mismatches {lb}; {time.time()-t0:.0f} s", flush=True)
        total["dec"] += nd; total["pairs"] += npairs; total["bad"] += bad; total["notdistinct"] += nds
        total["setbad"] += sb; total["lawbad"] += lb
    print("TOTAL", total, flush=True)
