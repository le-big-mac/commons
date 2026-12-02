# Referee u22b: climbs under (14,2,2,2,2) from my copy's three multisets: one residue of one element modulo one prime
# power is changed (copied from another element, or at random); the change is kept if the list stays (14,2,2,2,2) and
# |Exc| does not fall.  Every multiset is counted exactly and held against fam2.check; |Exc| above 8 is PRINTED (it
# would refute my copy's bound 8), and counted.
# usage: climb14.py SEED MAXSECONDS
import sys, time, random
import fam2 as F
import uc2 as uc

STARTS = [
 ([1078, 3500, 4004, 4851, 4851, 5075, 6650, 7777, 7777, 8225, 8360, 8503, 9800, 14795, 15225, 16800, 17655, 18375, 19950, 20229, 21525, 24090], 25025),
 ([3500, 7777, 8503, 18375, 29029, 29876, 33250, 33385, 40250, 45254, 54901, 55125, 70000, 74140, 76153, 84875, 91875, 106750, 107877, 114895, 117755, 121625], 125125),
 ([5551, 67977, 71435, 95480, 129220, 130403, 168630, 173355, 187005, 192829, 200655, 201025, 238425, 268576, 271502, 274428, 275825, 277354, 313040, 313225, 350625, 388025], 425425),
]
def to_res(A, n):
    return {p ** a: [b % p ** a for b in A] for p, a in uc.factor(n).items()}

if __name__ == "__main__":
    seed = int(sys.argv[1]); maxsec = float(sys.argv[2])
    rnd = random.Random(seed); t0 = time.time()
    above = 0; best = 0; hist = {}
    while time.time() - t0 < maxsec:
        A, n = rnd.choice(STARTS)
        res = to_res(A, n)
        if rnd.random() < 0.3 and 17 not in res:
            # add a structure of 17 at random
            six = rnd.sample(range(22), 6); r17 = [0] * 22; t = 1
            for j in range(22):
                if j not in six: r17[j] = t; t += 1
            res[17] = r17
        A, n = F.crt(res); s = F.check(A, n); cur = s["exc"]
        for step in range(30):
            res2 = F.perturb(res, rnd, 1)
            A2, n2 = F.crt(res2); s2 = F.check(A2, n2)
            if s2["list5"] == (14, 2, 2, 2, 2):
                hist[s2["exc"]] = hist.get(s2["exc"], 0) + 1
                if s2["exc"] > 8:
                    above += 1
                    print("ABOVE 8:", F.line("climb", A2, n2, s2))
                if s2["exc"] >= cur:
                    res, cur = res2, s2["exc"]
                best = max(best, s2["exc"])
            if time.time() - t0 > maxsec: break
    print("MODE climb14 seed %d: %.0f s; no assertion failed" % (seed, time.time() - t0))
    print("  multisets with the list (14,2,2,2,2) met on the climbs, by |Exc|: %s" % sorted(hist.items()))
    print("  largest |Exc| under (14, 2, 2, 2, 2) on the climbs: %d ; multisets above 8: %d" % (best, above))
    for k in sorted(F.STAT):
        print("  %s: %d" % (k, F.STAT[k]))
