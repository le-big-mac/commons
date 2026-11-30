# cand.py -- named candidates for a large N' outside the five lists, on Z_175 (two levels of 5, one of 7): exact counts
# by rc20.py; the ten pairs are dealt to the classes modulo 7 in every way up to 400 random placements per structure.
import random, time
import rc20 as rc, famtest
rnd = random.Random(7)
def n_prime(B, m):
    tot, by = rc.count_all(B, m)
    return tot - by[1]
S = {
 "(10,4,2,2,2), the ten (2,2,2,2,2) at level 2, the four in one class modulo 25": [0, 0, 5, 5, 10, 10, 15, 15, 20, 20, 1, 1, 1, 1, 2, 2, 3, 3, 4, 4],
 "(10,4,2,2,2), the ten (2,2,2,2,2) at level 2, the four as two pairs modulo 25": [0, 0, 5, 5, 10, 10, 15, 15, 20, 20, 1, 1, 6, 6, 2, 2, 3, 3, 4, 4],
 "(12,2,2,2,2), the twelve (4,2,2,2,2) at level 2": [0, 0, 0, 0, 5, 5, 10, 10, 15, 15, 20, 20, 1, 1, 2, 2, 3, 3, 4, 4],
 "(12,2,2,2,2), the twelve (2,2,2,2,2) and a pair at level 2 (the pair in a class of the group)": [0, 0, 5, 5, 10, 10, 15, 15, 20, 20, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4],
 "((4,4,4,4,2); 2) at level 2": [0, 0, 0, 0, 5, 5, 5, 5, 10, 10, 10, 10, 15, 15, 15, 15, 20, 20, 1, 1],
 "((4,4,4,4,4); 0) at level 2 (one of the five lists; for comparison)": [0, 0, 0, 0, 5, 5, 5, 5, 10, 10, 10, 10, 15, 15, 15, 15, 20, 20, 20, 20],
}
t0 = time.time()
for name, r25 in S.items():
    best = (0, None); seen = set()
    for trial in range(400):
        if time.time() - t0 > 200: break
        s7 = rnd.choice([(4, 4, 4, 2, 2, 2, 2)] * 4 + [(6, 4, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2)])
        c7 = famtest.deal(rnd, s7, 1.0)
        B = sorted(famtest.crt([r25[t], c7[t]], [25, 7]) for t in range(20))
        if tuple(B) in seen: continue
        seen.add(tuple(B))
        v = n_prime(B, 175)
        if v > best[0]: best = (v, B)
    print("%s: largest |N'| in %d different placements modulo 7: %d  %s" % (name, len(seen), best[0], best[1]), flush=True)
print("%.0f s" % (time.time() - t0))
