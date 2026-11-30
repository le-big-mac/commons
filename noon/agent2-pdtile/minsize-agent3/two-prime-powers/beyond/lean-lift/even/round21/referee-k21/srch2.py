# srch.py with two further modes (the referee's remark on Proposition 5 by the kind of overlap): k35: S_3 meets S_5 (limit 247478); k37: S_3 disjoint from S_5 and meets S_7 (limit 247542).  A search by exact counts among systems
# S_3, S_5, S_7 are NOT pairwise disjoint (mode nd: is anything above 247556?) or are (mode dj: anything above 248462,
# or 248462 without the ten conditions?).  Climbing by exchanges of one element of one set, restarts; every count is
# from the definition (cnt.py, all 128 divisors); the best systems go through chk.check_one (all assertions).
# usage: srch.py SEED SECONDS MODE
import sys, time, random
from math import prod
import cnt, chk

seed, secs, mode = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rnd = random.Random(seed)
sg = cnt.Signs(21)
PR = (3, 5, 7, 11, 13, 17, 19)
N = prod(PR)


def crt(res, mods):
    x = 0
    for r, m in zip(res, mods):
        M = N // m
        x += r * M * pow(M, -1, m)
    return x % N


def multiset(A):
    """A[p]: the p - 1 single elements of p (a list); everything else in the class 0"""
    cols = [[1 + A[p].index(b) if b in A[p] else 0 for b in range(21)] for p in PR]
    return [crt([c[b] for c in cols], PR) for b in range(21)]


def disjoint(A):
    return not (set(A[3]) & set(A[5]) or set(A[3]) & set(A[7]) or set(A[5]) & set(A[7]))


def start():
    idx = list(range(21))
    rnd.shuffle(idx)
    A = {}
    if mode in ("nd", "k35", "k37"):
        A[3] = idx[0:2]
        kind = {"k35": "35", "k37": "37"}.get(mode) or rnd.choice(["57", "57", "37", "35", "rand"])
        if kind == "57":
            A[5] = idx[2:6]
            k = rnd.randint(1, 4)
            A[7] = A[5][:k] + idx[6:12 - k]
        elif kind == "37":
            A[5] = idx[2:6]
            k = rnd.randint(1, 2)
            A[7] = A[3][:k] + idx[6:12 - k]
        elif kind == "35":
            k = rnd.randint(1, 2)
            A[5] = A[3][:k] + idx[2:6 - k]
            A[7] = rnd.sample([b for b in range(21) if b not in A[3] and b not in A[5]], 6) if mode == "k35" else rnd.sample(range(21), 6)
        else:
            A[5] = rnd.sample(range(21), 4)
            A[7] = rnd.sample([b for b in range(21) if b not in A[3] and b not in A[5]], 6) if mode == "k35" else rnd.sample(range(21), 6)
        if disjoint(A) and mode == "nd":
            A[7] = A[5][:2] + [b for b in range(21) if b not in A[5] and b not in A[3]][:4]
    else:
        A[3], A[5], A[7] = idx[0:2], idx[2:6], idx[6:12]
    for q in (11, 13, 17, 19):
        if rnd.random() < 0.7:
            # the class of 22 - q elements begins with S_3, S_5 (and S_7 for 11 when there is room)
            core = list(dict.fromkeys(A[3] + (A[7] if (q == 13 and mode == "k35") else A[5]) + (A[7] if q == 11 else [])))
            T = core[:22 - q]
            others = [b for b in range(21) if b not in T]
            rnd.shuffle(others)
            T += others[:22 - q - len(T)]
        else:
            T = rnd.sample(range(21), 22 - q)
        A[q] = [b for b in range(21) if b not in T]
    return A


def ok(A):
    m35 = bool(set(A[3]) & set(A[5])); m37 = bool(set(A[3]) & set(A[7]))
    return m35 if mode == "k35" else ((not m35) and m37)


def neighbour(A):
    for _ in range(100):
        Bn = {p: list(v) for p, v in A.items()}
        p = rnd.choice(PR)
        i = rnd.randrange(len(Bn[p]))
        out = [b for b in range(21) if b not in Bn[p]]
        Bn[p][i] = rnd.choice(out)
        if ok(Bn):
            return Bn
    return A


def value(A):
    c, _, _ = cnt.count_all(sg, multiset(A), N)
    return c


t0 = time.time()
evals = 0
restarts = 0
best = (0, None)
tops = {}
limit = 247478 if mode == "k35" else 247542
while time.time() - t0 < secs:
    A = start()
    if not ok(A):
        continue
    restarts += 1
    v = value(A)
    evals += 1
    stale = 0
    while stale < 25 and time.time() - t0 < secs:
        Bn = neighbour(A)
        w = value(Bn)
        evals += 1
        assert w <= limit, ("REFUTATION", mode, w, multiset(Bn), Bn)
        if w >= v:
            stale = 0 if w > v else stale + 1
            A, v = Bn, w
        else:
            stale += 1
    tops[v] = tops.get(v, 0) + 1
    if v > best[0]:
        best = (v, A)
    if v >= limit - 6:
        r = chk.check_one(sg, multiset(A), N)   # every statement asserted on the end point of the climb
        assert r["count"] == v
print(f"seed {seed}, mode {mode}, {time.time() - t0:.0f} s: restarts {restarts}, exact counts {evals}; every count <= {limit} "
      f"(ASSERTED); the largest end point: {best[0]} at {best[1]}; the multiset {multiset(best[1]) if best[1] else None}")
print(f"  end points of the climbs by count (the five largest): {sorted(tops.items(), reverse=True)[:5]}; every end point "
      f"within 6 of the limit went through chk.check_one (all statements asserted)")
