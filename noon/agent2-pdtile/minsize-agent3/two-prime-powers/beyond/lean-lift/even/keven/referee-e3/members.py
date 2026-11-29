# Members of the three families, built from the text's definitions (with random admissible residues where the
# definition leaves a choice), evaluated by the referee's evaluator over ALL states of the pair sums (in chunks).
# usage: members.py name [seed]
import sys, random, time, math
import numpy as np
from fractions import Fraction as F
from ev import *

def K_pairs(L, residues, chunk=400_000, ds=None):
    # all groups are pairs; states enumerated by index in base 3 (digit 0,1,2 -> sum -2,0,2; weight 1,2,1)
    ng = len(residues); groups = [(x, 2) for x in residues]
    if ds is None: ds = divisors(L)
    ns = 3 ** ng
    pw = np.array([3 ** g for g in range(ng)], dtype=np.int64)
    tot = 0; per_d = {d: 0 for d in ds}
    for a in range(0, ns, chunk):
        idx = np.arange(a, min(ns, a + chunk), dtype=np.int64)
        dig = (idx[:, None] // pw[None, :]) % 3
        S = (2 * (dig - 1)).astype(np.int8)
        W = np.prod(np.where(dig == 1, 2, 1), axis=1).astype(np.int64)
        ex, val = values(L, groups, S, ds)
        cnt = count_distinct(ex, val, 0)
        tot += int(np.dot(cnt, W))
        # credit each new value to the least divisor at which it is met
        for j, d in enumerate(ds):
            new = ex[:, j].copy()
            for i in range(j):
                new &= ~(ex[:, i] & (val[:, i] == val[:, j]))
            per_d[d] += int(np.dot(new.astype(np.int64), W))
    den = 4 ** ng
    return F(tot, den), {d: F(c, den) for d, c in per_d.items() if c}

def fam_F(k, mq):
    qs = sorted(mq); L = 3 ** k
    for q in qs: L *= q ** mq[q]
    res = []
    for j in range(1, k + 1):
        for t in (1, 2):
            res.append(crt([((t * 3 ** (j - 1)) % 3 ** k, 3 ** k)] + [((1 if j == 1 else 0), q ** mq[q]) for q in qs]))
    for q in qs:
        for c in range(2, q):
            res.append(crt([(0, 3 ** k)] + [((c if q2 == q else 0), q2 ** mq[q2]) for q2 in qs]))
        for j in range(2, mq[q] + 1):
            for c in range(1, q):
                res.append(crt([(0, 3 ** k)] + [(((c * q ** (j - 1)) % q ** mq[q] if q2 == q else 0), q2 ** mq[q2]) for q2 in qs]))
    return L, res

def fam_G(n, qs, rng=None, e3=None, eq=None):
    # G-structure of depth n over qs, levels 1..n, on the modulus 3^e3 * prod q^eq[q] (default: all exponents n).
    # With rng: random admissible residues (random units alpha, random higher digits, classes of 3 in random order).
    if e3 is None: e3 = n
    if eq is None: eq = {q: n for q in qs}
    L = 3 ** e3
    for q in qs: L *= q ** eq[q]
    res = []
    for j in range(1, n + 1):
        com = {}
        al = {}
        for q in qs:
            al[q] = rng.randrange(1, q) if rng else 1
            hi = rng.randrange(q ** (eq[q] - j)) if rng else 0
            com[q] = (al[q] * q ** (j - 1) + hi * q ** j) % q ** eq[q]
        order = (1, 2)
        if rng and rng.random() < 0.5: order = (2, 1)
        for t in order:
            hi = rng.randrange(3 ** (e3 - j)) if rng else 0
            res.append(crt([((t * 3 ** (j - 1) + hi * 3 ** j) % 3 ** e3, 3 ** e3)] + [(com[q], q ** eq[q]) for q in qs]))
        for q in qs:
            for c in range(1, q):
                if c == al[q]: continue
                hi = rng.randrange(q ** (eq[q] - j)) if rng else 0
                rq = (c * q ** (j - 1) + hi * q ** j) % q ** eq[q]
                res.append(crt([(0, 3 ** e3)] + [((rq if q2 == q else 0), q2 ** eq[q2]) for q2 in qs]))
    return L, res

def fam_H(n, qs, kp, mp, rng=None):
    # hybrid: G-levels 1..n over qs on the modulus 3^(n+kp) * prod q^(n+mp[q]); below: chain of 3 (layers n+1..n+kp)
    # and chains of q (layers n+1..n+mp[q], a pair in each of the q-1 classes)
    e3 = n + kp; eq = {q: n + mp.get(q, 0) for q in qs}
    L, res = fam_G(n, qs, rng, e3, eq)
    for j in range(n + 1, n + kp + 1):
        for t in (1, 2):
            res.append(crt([((t * 3 ** (j - 1)) % 3 ** e3, 3 ** e3)] + [(0, q ** eq[q]) for q in qs]))
    for q in qs:
        for j in range(n + 1, n + mp.get(q, 0) + 1):
            for c in range(1, q):
                res.append(crt([(0, 3 ** e3)] + [(((c * q ** (j - 1)) % q ** eq[q] if q2 == q else 0), q2 ** eq[q2]) for q2 in qs]))
    return L, res

if __name__ == "__main__":
    name = sys.argv[1]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else None
    rng = random.Random(seed) if seed is not None else None
    t0 = time.time()
    spec = eval(name)   # e.g. "('F',2,{5:2})", "('G',2,[5])", "('H',2,[5],1,{5:1})"
    if spec[0] == 'F': L, res = fam_F(spec[1], spec[2])
    elif spec[0] == 'G': L, res = fam_G(spec[1], spec[2], rng)
    elif spec[0] == 'H': L, res = fam_H(spec[1], spec[2], spec[3], spec[4], rng)
    val, per = K_pairs(L, res)
    print(name, "seed", seed, "L =", L, "pairs =", len(res), "residues =", res)
    print("  K_same =", val, "=", float(val), "  terms by least divisor:", {d: str(c) for d, c in per.items()}, f"  {time.time()-t0:.0f} s", flush=True)
