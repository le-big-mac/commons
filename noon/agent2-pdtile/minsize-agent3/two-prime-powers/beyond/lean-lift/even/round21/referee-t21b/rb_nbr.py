# One-step neighbours of the known multiset on Z_4849845: one element moved to another class modulo one prime
# (all classes for 3, 5, 7; for 11, 13, 17, 19 the class of 0 and two classes at random).  Any count above 248462,
# or 248462 itself for a neighbour without Theorem 2's conditions, would be a refutation.  usage: rb_nbr.py SEED SECONDS
import sys, time, random
import rb_cnt as C
import rb_build as Bd

seed = int(sys.argv[1])
limit = float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
N = 4849845
PR = (3, 5, 7, 11, 13, 17, 19)
B0 = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725,
      3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]


def moved(b, p, r):
    c = N // p
    return (b + (r - b % p) * c * pow(c, -1, p)) % N


jobs = []
for i in range(21):
    for p in PR:
        cur = B0[i] % p
        if p <= 7:
            targets = [r for r in range(p) if r != cur]
        else:
            targets = ([0] if cur != 0 else []) + rng.sample([r for r in range(1, p) if r != cur], 2)
        for r in targets:
            jobs.append((i, p, r))
rng.shuffle(jobs)
done = 0
top = 0
hist = {}
n62 = 0
byprime = {p: 0 for p in PR}
for i, p, r in jobs:
    if time.time() - t0 > limit:
        break
    B = list(B0)
    B[i] = moved(B[i], p, r)
    assert B[i] % p == r and all(B[i] % q == B0[i] % q for q in PR if q != p)
    c, least, _ = C.count(B, N)
    assert c <= 248462, ("REFUTATION: more than 248462", B, c)
    if c == 248462:
        ok = all(C.single_structure(B, q, N) is not None for q in (3, 5, 7))
        jh = None
        if ok:
            S = {q: C.single_structure(B, q, N)[1] for q in (3, 5, 7)}
            jh = Bd.theorem2_data(B, N, S)
        assert jh == (0, 0), ("REFUTATION: 248462 without Theorem 2's conditions", B)
        n62 += 1
    top = max(top, c)
    byprime[p] = max(byprime[p], c)
    done += 1
print("seed %d: %d of %d one-step neighbours of the known multiset counted exactly: none above 248462; with exactly 248462: %d (each with (i) to (x): asserted); the largest count by the prime moved: %s; seconds %.0f"
      % (seed, done, len(jobs), n62, byprime, time.time() - t0))
