# Referee's remark on the proof of Proposition 5: its first two cases have forced common signings that the proof
# does not use.  A few systems of single elements (modulus 4849845), each through chk.check_one (all assertions).
from math import prod
import random
import cnt, chk

sg = cnt.Signs(21)
PR = (3, 5, 7, 11, 13, 17, 19)
N = prod(PR)


def crt(res):
    x = 0
    for r, m in zip(res, PR):
        M = N // m
        x += r * M * pow(M, -1, m)
    return x % N


def multiset(S3, S5, S7, T11, T13, T17, T19):
    A = {3: S3, 5: S5, 7: S7}
    for q, T in ((11, T11), (13, T13), (17, T17), (19, T19)):
        assert len(T) == 22 - q and len(set(T)) == len(T)
        A[q] = [b for b in range(21) if b not in T]
    cols = [[1 + A[p].index(b) if b in A[p] else 0 for b in range(21)] for p in PR]
    return [crt([c[b] for c in cols]) for b in range(21)]


def show(name, *sets):
    r = chk.check_one(sg, multiset(*sets), N)
    print(f"{name}: count {r['count']}; |Z_q| = {r['zsize']}; nonempty F_q(P): {r['fsize']}; by least divisor "
          f"(divisors with a signing): {sorted(r['per'].items())}", flush=True)
    return r["count"]


rnd = random.Random(5)
# case 2 of the proof: S_3 disjoint from S_5, S_3 meets S_7; |Z_11| = 1000, |Z_13| = 272
best2 = 0
for trial in range(40):
    S3 = [0, 1]
    S5 = [2, 3, 4, 5]
    share = rnd.choice([1, 2])
    S7 = S3[:share] + [6, 7, 8, 9, 10, 11][:6 - share]
    core = list(dict.fromkeys(S3 + S5 + S7))
    others = [b for b in range(21) if b not in core]
    rnd.shuffle(others)
    T11 = core + others[:11 - len(core)]
    o13 = [b for b in range(21) if b not in S3 + S5]
    rnd.shuffle(o13)
    T13 = S3 + S5 + o13[:3]
    T17 = rnd.sample(range(21), 5)
    T19 = rnd.sample(range(21), 3)
    c = show(f"case 2, trial {trial}", S3, S5, S7, T11, T13, T17, T19) if trial < 2 else \
        chk.check_one(sg, multiset(S3, S5, S7, T11, T13, T17, T19), N)["count"]
    best2 = max(best2, c)
    assert c <= 247542, ("case 2 above 247542", c)
print("case 2 (S_3 meets S_7 and not S_5; 11 with S_3, S_5, S_7 in its class of eleven; 13 with S_3, S_5 in its class of "
      "nine): 40 systems, each <= 247542 (ASSERTED); the largest:", best2)
# case 1 of the proof: S_3 meets S_5; S_7 disjoint from both; |Z_11| = 950, |Z_13| = 258
best1 = 0
for trial in range(40):
    S3 = [0, 1]
    share = rnd.choice([1, 2])
    S5 = S3[:share] + [2, 3, 4, 5][:4 - share]
    S7 = [6, 7, 8, 9, 10, 11]
    core = list(dict.fromkeys(S3 + S5 + S7))
    others = [b for b in range(21) if b not in core]
    rnd.shuffle(others)
    T11 = core + others[:11 - len(core)]
    o13 = [b for b in range(21) if b not in S3 + S7]
    rnd.shuffle(o13)
    T13 = S3 + S7 + o13[:1]
    T17 = rnd.sample(range(21), 5)
    T19 = rnd.sample(range(21), 3)
    c = show(f"case 1, trial {trial}", S3, S5, S7, T11, T13, T17, T19) if trial < 2 else \
        chk.check_one(sg, multiset(S3, S5, S7, T11, T13, T17, T19), N)["count"]
    best1 = max(best1, c)
    assert c <= 247478, ("case 1 above 247478", c)
print("case 1 (S_3 meets S_5; S_7 disjoint from both; all three in the class of eleven; S_3, S_7 in the class of nine): "
      "40 systems, each <= 247478 (ASSERTED); the largest:", best1)
