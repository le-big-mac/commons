# Referee A: Lemma Q and Lemma U on prime powers, by the exact tree recursion (tree.py; no listing of signings).
# usage: qtest.py SEED SECONDS
import sys, time, random, itertools
from fractions import Fraction as Fr
from tree import *
seed = int(sys.argv[1]); secs = float(sys.argv[2]); EXH = (len(sys.argv) < 4 or sys.argv[3] != 'noexh'); rng = random.Random(seed); t0 = time.time()
stat = {}; fails = 0; best = {}; seen = set()
def cnt(k, n=1): stat[k] = stat.get(k, 0) + n
def fp(p): return Fr(1, 2**(p - 2))
def qp(p): return Fr(1, 2**(p - 1) - 1)
def checkQ(D, p, a, kind):
    global fails
    Ks, Ko = K_tree(D, p, a); cnt(f"[Q] {kind}: decorations on Z_{p**a}")
    if Ko > fp(p): fails += 1; print("FAILURE Lemma Q", p, a, D, Ko, flush=True)
    if Ko == fp(p): cnt(f"[Q] {kind}: equality on Z_{p**a}")
    key = (kind, p**a)
    if key not in best or Ko > best[key][0]: best[key] = (Ko, len(D), sorted(D))
    pAo, pJ, nt = first_layer(D, p, a)
    if all(n % 2 == 1 for n in nt):
        cnt(f"[Q] {kind}: Case 1 (every n_t odd) on Z_{p**a}")
        if pJ > 0:
            cnt(f"[Q] {kind}: Case 1 with P(J nonempty) > 0 on Z_{p**a}")
            key = (p**a, tuple(sorted(D)))
            if key not in seen:
                seen.add(key); cnt(f"[Q] DISTINCT decorations in Case 1 with P(J nonempty) > 0 on Z_{p**a}, {len(D)} elements")
                if min(nt) >= p: cnt(f"[Q] DISTINCT ... of these with every n_t >= p, on Z_{p**a}")
            if min(nt) < p or pJ > qp(p) or pAo > Fr(5, 16)**(p - 2) or Ko > pAo + fp(p) * pJ:
                fails += 1; print("FAILURE in the steps of Case 1", p, a, D, nt, pJ, pAo, Ko, flush=True)
            key = ("case1 with J", p**a)
            if key not in best or Ko > best[key][0]: best[key] = (Ko, len(D), sorted(D))
    return Ko
def checkU(T, p, a, kind):
    global fails
    pr = lemmaU_prob(T, p, a); cnt(f"[U] {kind}: multisets on Z_{p**a}")
    if pr > qp(p) or (pr > 0 and len(T) < p): fails += 1; print("FAILURE Lemma U", p, a, T, pr, flush=True)
    if pr > 0: cnt(f"[U] {kind}: positive on Z_{p**a}")
    key = ("U", p)
    if key not in best or pr > best[key][0]: best[key] = (pr, len(T), sorted(T))
# 1. exhaustive, small
for (p, a, kmax) in ([(5, 1, 12), (5, 2, 5), (7, 1, 9), (5, 3, 3), (7, 2, 4), (11, 1, 6), (3, 2, 7), (3, 3, 5)] if EXH else []):
    q = p**a
    for k in range(0, kmax + 1):
        for D in itertools.combinations_with_replacement(range(q), k):
            if p >= 5: checkQ(list(D), p, a, "every multiset (0 allowed) of 0..%d elements" % kmax)
            if D and D[0] == 0 or not D: checkU(list(D), p, a, "every multiset containing 0, up to %d elements" % kmax)
print("exhaustive part done at %.0f s" % (time.time() - t0), flush=True)
# 2. Case 1 with every n_t >= p and flat-capable top classes: 20 to 26 elements on Z_25 and Z_125
def odd_split(n, parts):
    """n as a sum of `parts` odd positive numbers, random"""
    c = [1] * parts; rest = (n - parts) // 2
    for _ in range(rest): c[rng.randrange(parts)] += 2
    return c
def flat_capable_class(p, a, t, n):
    """a top class t with n elements (n odd, n >= p) that can be flat at a level >= 2 with an odd sum"""
    q = p**a
    lev = rng.randrange(2, a + 1)
    if lev == 2:      # every class t + p*j mod p^2 gets an odd number; inside it one residue mod p^a, or spread with zero-sum pairs
        c = odd_split(n, p); out = []
        for j in range(p):
            base = t + p * j
            lift = [base + p * p * rng.randrange(q // (p * p)) for _ in range(rng.choice([1, 1, 2]))] if a > 2 else [base]
            out += [lift[0]] * c[j] if rng.random() < 0.7 else [rng.choice(lift) for _ in range(c[j])]
        return out
    else:             # level 3 (a = 3): one class modulo p^2 holds p residues mod p^3 with odd numbers; the others hold even numbers at one residue
        c = odd_split(n, p) if rng.random() < 0.7 else None
        base = t + p * rng.randrange(p)
        if c is None:
            c = odd_split(p + 2 * ((n - p) // 4), p); extra = n - sum(c)
        else: extra = 0
        out = []
        for j in range(p): out += [base + p * p * j] * c[j]
        if extra:
            other = t + p * ((base // p + 1) % p) + p * p * rng.randrange(p)
            out += [other] * extra
        return out
while time.time() - t0 < (secs * 0.6 if EXH else secs * 0.85):
    p = 5; a = rng.choice([2, 2, 3]); q = p**a
    nW = rng.choice([20, 22, 24, 26]); extra0 = 0
    if nW > 20 and rng.random() < 0.4:
        extra0 = nW - 20 if rng.random() < 0.5 else rng.randrange(0, nW - 20 + 1); nW -= extra0
    c = odd_split(nW, 4)
    while min(c) < 5: c = odd_split(nW, 4)
    D = []
    for t in range(1, 5): D += flat_capable_class(p, a, t, c[t - 1])
    how = rng.randrange(3)
    for _ in range(extra0):
        if how == 0: D.append(p * rng.randrange(q // p))
        elif how == 1: D.append(p * rng.randrange(1, p) * (p if a == 3 and rng.random() < 0.3 else 1) % q)
        else: D.append(0)
    Ko = checkQ(D, p, a, "Case-1 shaped, %d elements" % len(D))
# 3. random larger decorations and multisets
while time.time() - t0 < secs:
    p, a = rng.choice([(5, 2), (5, 3), (7, 2), (5, 4), (11, 2), (3, 3), (3, 4), (7, 3)]); q = p**a
    k = rng.randrange(5, 31); how = rng.randrange(4)
    if how == 0: D = [rng.randrange(q) for _ in range(k)]
    elif how == 1:
        pool = [rng.randrange(q) for _ in range(rng.randrange(2, 9))]; D = [rng.choice(pool) for _ in range(k)]
    elif how == 2:   # full classes: residues c + p^(i-1) * t, t = 0..p-1, with small multiplicities, at several places
        D = []
        for _ in range(rng.randrange(1, 5)):
            i = rng.randrange(1, a + 1); c0 = rng.randrange(p**(i - 1)); m = rng.choice([1, 1, 1, 2, 3])
            for t in range(p): D += [(c0 + p**(i - 1) * t + (p**i) * rng.randrange(q // p**i)) % q] * m
        D = D[:34]
    else:
        D = []
        for j in range(a):
            for t in range(1, p):
                if rng.random() < 0.8: D += [t * p**j % q] * rng.choice([1, 1, 2, 3])
        D = D[:34]
    if p >= 5: checkQ(D, p, a, "random or shaped, 5..34 elements")
    checkU(D, p, a, "random or shaped, 5..34 elements")
print("== summary qtest seed", seed)
for k in sorted(stat): print("  ", k + ":", stat[k])
for k in sorted(best, key=str): print("   largest", k, ":", best[k][0], "=", float(best[k][0]), " elements:", best[k][1], " D =", best[k][2] if best[k][1] <= 26 else "(long)")
print("   failures:", fails)
