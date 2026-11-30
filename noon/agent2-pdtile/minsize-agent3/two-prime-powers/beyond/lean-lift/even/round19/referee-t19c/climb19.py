# Referee: a climb inside the case "3-split (17,1,1), not heavy at 5": how close to 65126 does a count come?
# usage: climb19.py SEED SECONDS
import sys, time, random
import numpy as np
import cnt19 as C

SEED, SECONDS = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(SEED)
n = 4849845
PR = [3, 5, 7, 11, 13, 17, 19]
START = [2809407, 1090599, 4704027, 2590317, 1100070, 2703210, 2830512, 205022, 1155642, 1298002, 383802, 3426132,
         1083642, 886572, 1610118, 404760, 1394217, 2243007, 1297806]


def sizes(B, p):
    cl = {}
    for b in B:
        cl[b % p] = cl.get(b % p, 0) + 1
    return sorted(cl.values(), reverse=True)


def in_case(B):
    return sizes(B, 3) == [17, 1, 1] and sizes(B, 5) != [15, 1, 1, 1, 1]


def count(B):
    sets = C.bad_sets(B, n)
    z = C.union(sets, sets.keys(), 2 ** 18)
    return 2 * int(z.sum())


def set_res(x, p, r):
    m = n // p
    return (x + m * (((r - x) * pow(m, -1, p)) % p)) % n


t0 = time.time()
B = START[:]
assert in_case(B)
cur = count(B)
best, bestB = cur, B[:]
tried = acc = 0
while time.time() - t0 < SECONDS:
    B2 = B[:]
    for _ in range(rng.choice([1, 1, 2])):
        e = rng.randrange(19)
        p = rng.choice(PR[1:])
        if rng.random() < 0.6:
            r = B2[rng.randrange(19)] % p        # move into the class of another element
        else:
            r = rng.randrange(p)
        B2[e] = set_res(B2[e], p, r)
    if not in_case(B2):
        continue
    c = count(B2)
    tried += 1
    assert c <= 65126, ("REFUTATION of the case 65126", c, B2, n)
    if c >= cur or rng.random() < 0.02:
        B, cur = B2, c
        acc += 1
        if c > best:
            best, bestB = c, B2[:]
print("seed", SEED, "seconds", round(time.time() - t0), "modulus", n, "start", count(START), "multisets counted", tried,
      "accepted", acc, "best count in the case (17,1,1), not heavy at 5:", best)
print("best multiset:", bestB, "classes modulo 5:", sizes(bestB, 5), "modulo 7:", sizes(bestB, 7), "modulo 11:",
      sizes(bestB, 11), "modulo 13:", sizes(bestB, 13), "modulo 17:", sizes(bestB, 17))
sets = C.bad_sets(bestB, n)
seen = np.zeros(2 ** 18, dtype=bool)
least = {}
for d in sorted(sets):
    new = ~seen[sets[d]]
    if new.sum():
        least[d] = 2 * int(new.sum())
    seen[sets[d]] = True
print("by the least divisor:", least)
