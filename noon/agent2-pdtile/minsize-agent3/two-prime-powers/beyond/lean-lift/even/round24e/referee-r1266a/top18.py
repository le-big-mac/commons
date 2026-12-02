# Second look, referee r1266a: Lemma S1266+ (a), (b), (c) against exact counts with my own counter (reflib.py).
# A = a sub-multiset of eighteen elements of a B that is one full group at level 1 of 5 with sizes (6,6,4,4,4) or (8,4,4,4,4),
# A not large. Modulus n = 5^K * m, m prime to 15 (no 3: N' is about divisors prime to 3, so every divisor of n counts).
# For each A: all signings outside sum 0 (213524), every divisor d > 1 of n, exact (integer vectors in the tensor basis of
# Z[zeta_d]; products in float64 of small integers, exact).
# Checked for each A (a failure is recorded and printed; the run goes on):
#  (a) no signing outside F_0 is bad at 5 (k = i = 1);
#  (b) signings outside F_0 bad at 5^k, k > 1: none under (8,4,4,4,4); under (6,6,4,4,4) only if both sixes have five
#      elements in A and each five is one full group (1,1,1,1,1) at the level k; all at ONE level; five equal signs on each
#      five, the same sign on both, sum 0 on every other class; at most 72;
#  (c) |N'(A)| <= 360, respectively 288.
# usage: top18.py N COUNT SEED
import sys, random, collections
import numpy as np
from reflib import factor, divisors, elem_vec, signs

S18 = signs(18).astype(np.float64)
SUM = S18.sum(axis=1)
NZ = np.nonzero(SUM != 0)[0]

def bad_rows(A, d):
    fd = sorted(factor(d).items())
    cols = {}
    for i, b in enumerate(A):
        for ix, c in elem_vec(b, d, fd):
            v = cols.get(ix)
            if v is None:
                v = [0] * 18
                cols[ix] = v
            v[i] += c
    uniq = sorted(set(tuple(v) for v in cols.values()) - {tuple([0] * 18)})
    rows = NZ
    if not uniq:
        return rows
    M = np.array(uniq, dtype=np.float64).T
    for c0 in range(0, M.shape[1], 6):
        R = S18[rows] @ M[:, c0:c0 + 6]
        rows = rows[~R.any(axis=1)]
        if len(rows) == 0:
            break
    return rows

def crt(r5, q5, rm, m):
    if m == 1:
        return r5
    inv = pow(q5, -1, m)
    return (r5 + q5 * (((rm - r5) * inv) % m)) % (q5 * m)

LISTS = [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4)]
def is_large(a):
    return all(x > 0 and x % 2 == 0 for x in a)

def all_a(L):
    out = []
    def rec(t, left, cur):
        if t == 5:
            if left == 0:
                out.append(tuple(cur))
            return
        for x in range(0, min(L[t], left) + 1):
            rec(t + 1, left - x, cur + [x])
    rec(0, 18, [])
    return [a for a in out if not is_large(a)]

def main():
    n, count, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    f = factor(n)
    K = f[5]; q5 = 5 ** K; m = n // q5
    assert n % 3 != 0 and m % 5 != 0
    divs = [d for d in divisors(n) if d > 1]
    pure = [5 ** k for k in range(1, K + 1)]
    AV = {L: all_a(L) for L in LISTS}
    fails = []
    stat = collections.Counter()
    mx = collections.defaultdict(int)
    hist5 = collections.Counter()
    for it in range(count):
        L = LISTS[0] if rng.random() < 0.65 else LISTS[1]
        u = rng.random()
        if L == LISTS[0] and u < 0.55:
            rest = rng.choice([(4, 4, 0), (4, 0, 4), (0, 4, 4), (4, 2, 2), (2, 4, 2), (2, 2, 4)])
            a = (5, 5) + rest
        elif L == LISTS[1] and u < 0.3:
            a = rng.choice([(7, 4, 4, 3, 0), (5, 4, 4, 4, 1), (7, 4, 4, 2, 1), (5, 4, 4, 3, 2), (8, 4, 4, 2, 0), (6, 4, 4, 4, 0), (7, 3, 4, 4, 0)])
        else:
            a = rng.choice(AV[L])
        # residues modulo 5^K
        r5 = []; cls = []
        for t, at in enumerate(a):
            if at == 0:
                continue
            if at in (5, 7) and K >= 2 and rng.random() < 0.75:
                k = rng.randint(2, K)
                digs = list(range(5)) + ([rng.randrange(5) for _ in range(2)] if at == 7 and rng.random() < 0.5 else ([0, 0] if at == 7 else []))
                digs = digs[:at]
                for j in range(at):
                    x = t
                    for lev in range(2, K + 1):
                        dg = 0 if lev < k else (digs[j] if lev == k else rng.randrange(5))
                        if at == 7 and j >= 5 and lev < k:
                            dg = rng.choice([0, 1])   # the two further elements: inside the group or in another group
                        x += dg * 5 ** (lev - 1)
                    r5.append(x); cls.append(t)
            else:
                pools = [[rng.randrange(5) for _ in range(rng.choice([1, 1, 2, 3, 5]))] for _ in range(K + 1)]
                for j in range(at):
                    x = t
                    for lev in range(2, K + 1):
                        x += rng.choice(pools[lev]) * 5 ** (lev - 1)
                    r5.append(x); cls.append(t)
        assert len(r5) == 18
        # residues modulo m
        rm = [0] * 18
        if m > 1:
            parts = []
            for p, e in sorted(factor(m).items()):
                q = p ** e
                mode = rng.random()
                if p == 7 and mode < 0.5:
                    pat = rng.choice([[9, 4, 1, 1, 1, 1, 1], [12, 1, 1, 1, 1, 1, 1], [4, 4, 4, 2, 2, 1, 1], [6, 2, 2, 2, 2, 2, 2], [4, 4, 2, 2, 2, 2, 2], [8, 2, 2, 2, 2, 1, 1]])
                    res = [c for c, s in enumerate(pat) for _ in range(s)]
                    rng.shuffle(res)
                    if rng.random() < 0.5:
                        res = sorted(res) if rng.random() < 0.5 else res
                elif p == 11 and mode < 0.5:
                    pat = rng.choice([[8] + [1] * 10, [2] * 9, [4, 2, 2, 2, 2, 2, 2, 2]])
                    res = [c for c, s in enumerate(pat) for _ in range(s)][:18]
                    while len(res) < 18: res.append(rng.randrange(11))
                    rng.shuffle(res)
                elif p == 13 and mode < 0.5:
                    res = [0] * 6 + list(range(1, 13))
                    rng.shuffle(res)
                else:
                    pool = [rng.randrange(p) for _ in range(rng.choice([1, 2, 3, p]))]
                    res = [rng.choice(pool) for _ in range(18)]
                if e > 1:
                    pool2 = [rng.randrange(p) for _ in range(rng.choice([1, 2, 3]))]
                    res = [x + p * rng.choice(pool2) for x in res]
                parts.append((q, res))
            # combine the prime powers of m
            mm = 1; cur = [0] * 18
            for q, res in parts:
                cur = [crt(c, mm, x, q) if mm > 1 else x for c, x in zip(cur, res)]
                mm *= q
            rm = cur
        A = [crt(x, q5, y, m) for x, y in zip(r5, rm)]
        key = "(6,6,4,4,4)" if L == LISTS[0] else "(8,4,4,4,4)"
        stat[key] += 1
        nprime = np.zeros(1 << 18, dtype=bool)
        p5 = {}
        for d in divs:
            rows = bad_rows(A, d)
            nprime[rows] = True
            if d in pure:
                p5[d] = rows
        npr = int(nprime.sum())
        n5rows = np.unique(np.concatenate([p5[d] for d in pure])) if pure else np.array([], dtype=np.int64)
        n5 = len(n5rows)
        hist5[(key, n5)] += 1
        mx[key + " |N'|"] = max(mx[key + " |N'|"], npr)
        mx[key + " bad at a power of 5, outside F_0"] = max(mx[key + " bad at a power of 5, outside F_0"], n5)
        if n5 > 0:
            mx[key + " |N'| when some signing outside F_0 is bad at a power of 5"] = max(mx[key + " |N'| when some signing outside F_0 is bad at a power of 5"], npr)
        if n5 == 72:
            mx[key + " |N'| when 72"] = max(mx[key + " |N'| when 72"], npr)
        # (a)
        if len(p5[5]) > 0:
            fails.append(("(a) a signing outside F_0 bad at 5", A, a))
        # (b)
        if n5 > 0:
            levs = [d for d in pure if d > 5 and len(p5[d]) > 0]
            if L == LISTS[1]:
                fails.append(("(b) a signing bad at 5^k under (8,4,4,4,4)", A, a, n5))
            else:
                if not (a[0] == 5 and a[1] == 5):
                    fails.append(("(b) not two fives in the sixes", A, a, n5))
                if len(levs) != 1:
                    fails.append(("(b) not one level", A, a, levs))
                if n5 > 72:
                    fails.append(("(b) more than 72", A, a, n5))
                cl = np.array(cls)
                for d in levs:
                    k = d
                    for t in (0, 1):
                        el = [A[j] for j in range(18) if cls[j] == t]
                        if not (len(set(x % (k // 5) for x in el)) == 1 and len(set(x % k for x in el)) == 5):
                            fails.append(("(b) a five is not one full group (1,1,1,1,1) at the level", A, a, d))
                sg = S18[n5rows]
                s0 = sg[:, cl == 0]; s1 = sg[:, cl == 1]
                ok = (np.abs(s0.sum(axis=1)) == 5).all() and (np.abs(s1.sum(axis=1)) == 5).all() and (s0.sum(axis=1) == s1.sum(axis=1)).all()
                for t in (2, 3, 4):
                    if (cl == t).any():
                        ok = ok and (sg[:, cl == t].sum(axis=1) == 0).all()
                if not ok:
                    fails.append(("(b) the form of the signings", A, a))
        # (c)
        if npr > (360 if L == LISTS[0] else 288):
            fails.append(("(c) |N'(A)| above the bound", A, a, npr))
    print("Lemma S1266+ (a), (b), (c), referee r1266a's count: Z_%d, seed %d: %d unions of eighteen elements that are not large (%s)" % (n, seed, sum(stat.values()), dict(stat)))
    print("   failures: %d" % len(fails))
    for fl in fails[:10]:
        print("   FAIL", fl)
    for k_ in sorted(mx):
        print("   largest %s: %d" % (k_, mx[k_]))
    print("   numbers of signings outside F_0 bad at a power of 5 (list, number: unions): %s" % sorted(hist5.items()))

main()
