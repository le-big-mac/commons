# Theorem 2's count for multisets with a REPEATED element: with (i) to (viii) two elements can be equal only if both
# lie in Y n Z n T_17 n T_19 and outside S_7 (so j >= 2 and h >= 2).  usage: rb_twin.py SEED REPS   (referee's own)
import sys, time, random
import rb_cnt as C
import rb_build as Bd

seed = int(sys.argv[1])
reps = int(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
M = 21
PR = (3, 5, 7, 11, 13, 17, 19)


def big_blocks(T):
    return [sorted(T)] + [[i] for i in range(M) if i not in T]


n_sys = 0
met = {}
for rep in range(reps):
    for j in (2, 3):
        for h in (2, 3):
            S3 = [0, 1]
            S5 = [2, 3, 4, 5]
            Y = [6, 7, 8, 9, 10]
            R = list(range(11, 21))
            tw = [6, 7] if (j == 2 or h == 2 or rng.random() < 0.5) else [6, 7, 8]
            Z = tw + rng.sample([y for y in Y if y not in tw], j - len(tw)) + rng.sample(R, 3 - j)
            T19 = tw + rng.sample([y for y in Y if y not in tw], h - len(tw)) + rng.sample(S3 + S5 + R, 3 - h)
            T17 = tw + rng.sample([i for i in range(M) if i not in tw], 5 - len(tw))
            S7 = rng.sample([i for i in Y + R if i not in tw], 6)
            blocks = {3: Bd.single_blocks(S3), 5: Bd.single_blocks(S5), 7: Bd.single_blocks(S7), 11: big_blocks(S3 + S5 + Y),
                      13: big_blocks(S3 + S5 + Z), 17: big_blocks(T17), 19: big_blocks(T19)}
            B, n = Bd.crt([Bd.level1(blocks[p], p, rng) for p in PR], list(PR))
            assert len(set(B)) <= M - (len(tw) - 1), (len(set(B)), tw)
            a = Bd.analyse(B, n)
            assert a['setting'] and a['disjoint'] and a['W'] == 247170 and a['union'] == a['count']
            assert a['Z'] == {11: 994, 13: 272, 17: 20, 19: 6} == a['formula']
            assert Bd.theorem2_data(B, n, a['S']) == (j, h)
            assert a['count'] == 248462 - j * (j + 1) - 2 * h, ("REFUTATION of the count formula", B, n, a['count'])
            if C.count_float(B, n) != a['count']:
                raise AssertionError("the two counters differ")
            n_sys += 1
            met[(j, h, M - len(set(B)))] = met.get((j, h, M - len(set(B))), 0) + 1
print("seed %d: %d multisets with (i) to (viii) and an element taken two or three times (j, h, number of repeats: %s): count == 248462 - j(j+1) - 2h, by the exact rows and by floating point (asserted); seconds %.0f"
      % (seed, n_sys, sorted(met.items()), time.time() - t0))
