# Referee's tests of Statements U14 and U16, of T14's Remark N14' and T16's Remark N16' (and the clauses of
# Lemmas N14, N16 that the text takes), on multisets of fourteen and sixteen elements on moduli prime to 3.
# N' is counted from the definition (every divisor, exact).  usage: runion.py MODE M SECONDS SEED
#   MODE = test  : structured and random multisets, every clause asserted, every part of eight elements
#   MODE = srch  : annealing for the largest |N'| among multisets with N_5 empty
import sys, time, random
import numpy as np
from itertools import combinations, product
from math import comb
import rlib
from rrow import a_of, p, LARGE

def crt_value(res, mods):
    n = 1
    for q in mods:
        n *= q
    x = 0
    for r, q in zip(res, mods):
        nq = n // q
        x += r * nq * pow(nq, -1, q)
    return x % n

def info(A, n):
    m = len(A)
    Np, bm = rlib.nprime(A, n)
    idx = np.flatnonzero(Np)
    lv = rlib.live_levels(A, n, 5)
    sm = rlib.sum_of(m)
    if lv:
        b5 = np.flatnonzero(bm[5 ** lv[0]])
        n5 = b5[sm[b5] != 0]
    else:
        n5 = np.zeros(0, dtype=np.int64)
    return idx, n5, lv

_masks = {}
def masks8(m):
    if m not in _masks:
        _masks[m] = np.array([sum(1 << t for t in c) for c in combinations(range(m), 8)], dtype=np.int64)
    return _masks[m]

def maxpart(idx, M):
    """for every mask in M: the largest number of members of idx with one common part on the mask"""
    if len(idx) == 0:
        return np.zeros(len(M), dtype=np.int64)
    D = idx[:, None] ^ idx[None, :]
    out = np.zeros(len(M), dtype=np.int64)
    ch = max(1, 6000000 // (D.size))
    for a in range(0, len(M), ch):
        same = (D[None, :, :] & M[a:a + ch, None, None]) == 0
        out[a:a + ch] = same.sum(axis=2).max(axis=1)
    return out

stats = {}
def bump(k, v=1):
    stats[k] = stats.get(k, 0) + v
def top(k, v):
    if v > stats.get(k, -1):
        stats[k] = v

class Fail(Exception):
    pass
def need(c, what, A, n):
    if not c:
        raise Fail("CLAUSE FAILS: %s; multiset %s on Z_%d" % (what, sorted(A), n))

def check14(A, n):
    idx, n5, lv = info(A, n)
    k = len(idx)
    need(k <= 34, "|N'| <= 34 (%d)" % k, A, n)
    full = (1 << 14) - 1
    const = np.array([0, full], dtype=np.int64)
    g = rlib.one_full_group(A, n, 5)
    lst = tuple(sorted((len(v) for v in g[1].values()), reverse=True)) if g else None
    M = masks8(14)
    rho = maxpart(idx, M)
    if len(n5) == 0:
        bump("14: N_5 empty")
        top("14: largest N' with N_5 empty", k)
        need(k <= 22, "Remark N14': N_5 empty and |N'| = %d" % k, A, n)
        need(rho.max() <= 11, "U14 (i), N_5 empty: %d" % rho.max(), A, n)
        top("14: largest rho with N_5 empty", int(rho.max()) if k else 0)
        need(lst != (6, 2, 2, 2, 2), "a full group (6,2,2,2,2) has N_5 not empty", A, n)
    else:
        bump("14: N_5 not empty")
        need(np.isin(idx, np.concatenate([n5, const])).all(), "Lemma N14: N_5 not empty and N' not in N_5 u constants", A, n)
        if lst == (6, 2, 2, 2, 2):
            big = [v for v in g[1].values() if len(v) == 6][0]
            bigmask = sum(1 << t for t in big)
            spec = (M == (full ^ bigmask))          # Y = complement of X is the class of six
            need(len(n5) == 30, "(6,2,2,2,2): |N_5| = 30", A, n)
            need(rho[~spec].max() <= 11, "U14 (i): (6,2,2,2,2), Y not the class of six: %d" % rho[~spec].max(), A, n)
            need(rho[spec].max() <= 16, "U14 (i): special: %d" % rho[spec].max(), A, n)
            bump("14: one full group (6,2,2,2,2)")
            top("14: largest rho, special", int(rho[spec].max()))
            top("14: largest rho, (6,2,2,2,2) not special", int(rho[~spec].max()))
            # (ii): at most one signing of N' with a given part on Y = the class of six
            _, c = np.unique(idx & bigmask, return_counts=True)
            need(c.max() <= 1, "U14 (ii)", A, n)
        else:
            need(rho.max() <= 11, "U14 (i): N_5 not empty, not (6,2,2,2,2): %d" % rho.max(), A, n)
            if lst == (4, 4, 2, 2, 2):
                bump("14: one full group (4,4,2,2,2)")
                need(len(n5) == 32, "(4,4,2,2,2): |N_5| = 32", A, n)
                need(rho.max() <= 10, "the proof's 10 for (4,4,2,2,2): %d" % rho.max(), A, n)
                top("14: largest rho, (4,4,2,2,2)", int(rho.max()))
            else:
                top("14: largest rho, N_5 not empty, other", int(rho.max()))
                top("14: largest N_5, other", len(n5))
                need(len(n5) <= 20, "Lemma N14: |N_5| <= 20 outside the two full groups (%d)" % len(n5), A, n)
    top("14: largest N'", k)
    return k, len(n5)

_atab = {}
def check16(A, n, rng, allparts):
    idx, n5, lv = info(A, n)
    k = len(idx)
    need(k <= 136, "|N'| <= 136 (%d)" % k, A, n)
    g = rlib.one_full_group(A, n, 5)
    lst = tuple(sorted((len(v) for v in g[1].values()), reverse=True)) if g else None
    large = lst in LARGE
    if not large:
        need(k <= 96, "U16 (i): not large and |N'| = %d" % k, A, n)
        top("16: largest N', not large", k)
    if len(n5) == 0:
        bump("16: N_5 empty")
        need(k <= 96, "Remark N16': N_5 empty and |N'| = %d" % k, A, n)
        top("16: largest N' with N_5 empty", k)
    else:
        bump("16: N_5 not empty")
        need(k - len(np.intersect1d(idx, n5)) <= 8, "Lemma N16 (e): more than 8 outside N_5", A, n)
        if not large:
            need(len(n5) <= 70, "Lemma N16 (a): |N_5| <= 70 outside the three (%d)" % len(n5), A, n)
            top("16: largest N_5, not large", len(n5))
    if not lv:
        bump("16: no live level of 5")
        need(k <= 80, "U16 (iii): %d" % k, A, n)
        top("16: largest N' without a live level of 5", k)
    if large:
        bump("16: large " + str(lst))
        i, c = g
        res = sorted(c.keys())
        L = tuple(len(c[r]) for r in res)
        want = 2
        for l in L:
            want *= p(l, 2)
        need(len(n5) == want, "U16 (ii): |N_5| = %d for %s" % (len(n5), L), A, n)
        need(np.isin(n5, idx).all(), "N_5 in N'", A, n)
        need(k - len(n5) <= 8, "U16 (ii): outside N_5: %d" % (k - len(n5)), A, n)
        top("16: largest number outside N_5, large", k - len(n5))
        top("16: largest N', large " + str(lst), k)
        M = masks8(16)
        if not allparts:
            M = M[rng.sample(range(len(M)), 400)]
        got = maxpart(n5, M)
        cm = [sum(1 << t for t in c[r]) for r in res]
        for j in range(len(M)):
            kX = tuple(bin(int(M[j]) & cmk).count("1") for cmk in cm)
            key = (L, kX)
            if key not in _atab:
                _atab[key] = a_of(kX, tuple(l - x for l, x in zip(L, kX)))
            need(int(got[j]) == _atab[key], "U16 (ii): a(L, k_X) = %d, counted %d, L %s k_X %s" % (_atab[key], got[j], L, kX), A, n)
        bump("16: parts of eight held against a", len(M))
        top("16: largest a met", int(got.max()))
    return k, len(n5)

# ---------- generators ----------
LISTS5_14 = [(6, 2, 2, 2, 2), (4, 4, 2, 2, 2), (10, 1, 1, 1, 1), (6, 5, 1, 1, 1), (5, 1, 1, 1, 1, "x"), (3, 3, 1, 1, 1, "x"),
             (4, 2, 2, 2, 2, "x"), (8, 3, 1, 1, 1), (6, 3, 3, 1, 1), (2, 2, 2, 2, 2, "x"), (9, 2, 1, 1, 1), (7, 4, 1, 1, 1), (5, 5, 2, 1, 1)]
LISTS5_16 = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2), (12, 1, 1, 1, 1), (7, 1, 1, 1, 1, "x"), (5, 5, 2, 2, 2), (6, 7, 1, 1, 1),
             (8, 5, 1, 1, 1), (10, 3, 1, 1, 1), (4, 4, 2, 2, 2, "x"), (6, 2, 2, 2, 2, "x"), (11, 2, 1, 1, 1), (9, 4, 1, 1, 1), (7, 6, 1, 1, 1),
             (5, 3, 1, 1, 1, "x"), (4, 4, 4, 4), (8, 8), (16,), (6, 5, 3, 1, 1), (8, 4, 2, 1, 1)]
LISTS7_14 = [(8, 1, 1, 1, 1, 1, 1), (5, 4, 1, 1, 1, 1, 1), (6, 3, 1, 1, 1, 1, 1), (2, 2, 2, 2, 2, 2, 2), (4, 3, 3, 1, 1, 1, 1),
             (1, 1, 1, 1, 1, 1, 1, "x"), (6, 1, 1, 1, 1, 1, 1, "x"), (4, 1, 1, 1, 1, 1, 1, "x"), (3, 1, 1, 1, 1, 1, 1, "x"), (4, 3, 1, 1, 1, 1, 1, "x")]
LISTS7_16 = [(10, 1, 1, 1, 1, 1, 1), (7, 4, 1, 1, 1, 1, 1), (8, 3, 1, 1, 1, 1, 1), (6, 5, 1, 1, 1, 1, 1), (6, 3, 3, 1, 1, 1, 1),
             (4, 2, 2, 2, 2, 2, 2), (5, 4, 3, 1, 1, 1, 1), (4, 3, 3, 3, 1, 1, 1), (1, 1, 1, 1, 1, 1, 1, "x"), (8, 1, 1, 1, 1, 1, 1, "x"),
             (3, 3, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2, 2, "x"), (6, 1, 1, 1, 1, 1, 1, "x"), (3, 1, 1, 1, 1, 1, 1, "x")]

def lay(m, q, pr, lst, rng):
    """residues modulo q (a power of the prime pr) for m elements: the sizes of lst as the classes of one group at the
    first level (or, half the time when q = pr^2, at the second level); 'x' = the rest anywhere (random residues)"""
    sizes = [s for s in lst if s != "x"]
    rest = m - sum(sizes)
    if rest < 0 or (rest > 0 and "x" not in lst):
        return None
    cls = list(range(pr))
    rng.shuffle(cls)
    out = []
    second = (q == pr * pr and rng.random() < 0.5)
    base = rng.randrange(pr)
    for s, c in zip(sizes, cls):
        for _ in range(s):
            if q == pr:
                out.append(c)
            elif second:
                out.append(base + pr * c)
            else:
                out.append(c + pr * (rng.randrange(pr) if rng.random() < 0.3 else 0))
    for _ in range(rest):
        if rng.random() < 0.5 and out:
            out.append(rng.choice(out))
        else:
            out.append(rng.randrange(q))
    return out

def gen(m, rng):
    mods = rng.choice([(5, 7), (5, 7), (25, 7), (5, 49), (5, 7, 11), (5, 7, 11), (25, 7, 11), (5, 7, 13), (5, 11), (7, 11), (5, 7, 11, 13), (25,), (125,), (7, 13), (25, 49)])
    cols = []
    for q in mods:
        pr = [x for x in (5, 7, 11, 13) if q % x == 0][0]
        col = None
        mode = rng.random()
        if pr == 5 and mode < 0.8:
            col = lay(m, q, 5, rng.choice(LISTS5_14 if m == 14 else LISTS5_16), rng)
        elif pr == 7 and mode < 0.8:
            col = lay(m, q, 7, rng.choice(LISTS7_14 if m == 14 else LISTS7_16), rng)
        elif pr == 11 and mode < 0.8:
            col = lay(m, q, 11, rng.choice([(4,) + (1,) * 10, (m - 10,) + (1,) * 10, (1,) * 11 + ("x",), (3,) + (1,) * 10 + ("x",)]), rng)
        elif pr == 13 and mode < 0.8:
            col = lay(m, q, 13, rng.choice([(m - 12,) + (1,) * 12, (1,) * 13 + ("x",)]), rng)
        if col is None:
            k = rng.choice([2, 3, 4, 6, q])
            vals = [rng.randrange(q) for _ in range(min(k, q))]
            col = [rng.choice(vals) for _ in range(m)]
        # the order of the elements inside a column: sometimes aligned with the other columns, sometimes shuffled
        if rng.random() < 0.6:
            rng.shuffle(col)
        cols.append(col)
    n = 1
    for q in mods:
        n *= q
    A = [crt_value([cols[j][t] for j in range(len(mods))], mods) for t in range(m)]
    return A, n, mods, cols

def run_test(m, seconds, seed):
    rng = random.Random(seed)
    t0 = time.time()
    cnt = 0
    while time.time() - t0 < seconds:
        A, n, mods, cols = gen(m, rng)
        if m == 14:
            check14(A, n)
        else:
            check16(A, n, rng, allparts=(cnt % 25 == 0))
        cnt += 1
        bump("multisets on Z_%d" % n)
    print("multisets of", m, "elements:", cnt, "seconds %.0f" % (time.time() - t0))
    for k in sorted(stats):
        print("  ", k, stats[k])

def run_srch(m, seconds, seed):
    """annealing: the largest |N'| among multisets with N_5 empty"""
    rng = random.Random(seed)
    t0 = time.time()
    best_all = (-1, None, None)
    evals = 0
    starts = 0
    hist = {}
    while time.time() - t0 < seconds:
        A, n, mods, cols = gen(m, rng)
        if n % 5 or n % 7:
            continue
        def val(cols):
            A = [crt_value([cols[j][t] for j in range(len(mods))], mods) for t in range(m)]
            idx, n5, lv = info(A, n)
            return (len(idx) if len(n5) == 0 else -1), A, len(n5)
        cur, curA, _ = val(cols)
        evals += 1
        starts += 1
        T = 2.0
        steps = 0
        bestloc = cur
        while steps < 260 and time.time() - t0 < seconds:
            new = [c[:] for c in cols]
            j = rng.randrange(len(mods))
            t = rng.randrange(m)
            r = rng.random()
            if r < 0.5:
                new[j][t] = new[j][rng.randrange(m)]
            elif r < 0.8:
                new[j][t] = rng.randrange(mods[j])
            else:
                u = rng.randrange(m)
                new[j][t], new[j][u] = new[j][u], new[j][t]
            v, A2, k5 = val(new)
            evals += 1
            steps += 1
            if v >= cur or rng.random() < pow(2.718281828, (v - cur) / T):
                cols, cur, curA = new, v, A2
            T = max(0.3, T * 0.99)
            if cur > bestloc:
                bestloc = cur
            if cur > best_all[0]:
                best_all = (cur, sorted(curA), n)
                print("  new best with N_5 empty:", cur, "on Z_%d" % n, sorted(curA), flush=True)
            lim = 22 if m == 14 else 96
            if cur > lim:
                print("ABOVE THE REMARK'S NUMBER:", cur, sorted(curA), "on Z_%d" % n, flush=True)
        hist[bestloc] = hist.get(bestloc, 0) + 1
    print("search", m, "elements: starts", starts, "evaluations", evals, "seconds %.0f" % (time.time() - t0))
    print("largest |N'| with N_5 empty:", best_all)
    print("best value of each start -> number of starts:", sorted(hist.items()))

if __name__ == "__main__":
    mode, m, seconds, seed = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    if mode == "test":
        run_test(m, seconds, seed)
    else:
        run_srch(m, seconds, seed)
