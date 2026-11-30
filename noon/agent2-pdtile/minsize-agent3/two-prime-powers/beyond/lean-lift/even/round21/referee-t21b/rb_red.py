# Proposition 3 with Theorem 2's count: systems of the kind with every (j, h), reduced modulo 105 * prod(Pi) for all
# sixteen sets Pi of primes among 11, 13, 17, 19:
#   count == 247170 + 994[11] + 272[13] + 20[17] + 6[19] - j(j+1)[11 and 13 in Pi] - 2h[11 and 19 in Pi]
# usage: rb_red.py SEED      (referee's own)
import sys, time, random
import rb_cnt as C
import rb_build as Bd

seed = int(sys.argv[1])
rng = random.Random(seed)
t0 = time.time()
M = 21
PR = (3, 5, 7, 11, 13, 17, 19)
VAL = {11: 994, 13: 272, 17: 20, 19: 6}


def big_blocks(T):
    return [sorted(T)] + [[i] for i in range(M) if i not in T]


n_cnt = 0
for j in range(4):
    for h in range(4):
        S3 = [0, 1]
        S5 = [2, 3, 4, 5]
        Y = [6, 7, 8, 9, 10]
        R = list(range(11, 21))
        Z = rng.sample(Y, j) + rng.sample(R, 3 - j)
        T19 = rng.sample(Y, h) + rng.sample(S3 + S5 + R, 3 - h)
        T17 = rng.sample(range(M), 5)
        S7 = rng.sample(Y + R, 6)
        blocks = {3: Bd.single_blocks(S3), 5: Bd.single_blocks(S5), 7: Bd.single_blocks(S7), 11: big_blocks(S3 + S5 + Y),
                  13: big_blocks(S3 + S5 + Z), 17: big_blocks(T17), 19: big_blocks(T19)}
        B, n = Bd.crt([Bd.level1(blocks[p], p, rng) for p in PR], list(PR))
        for mask in range(16):
            Pi = [q for i, q in enumerate((11, 13, 17, 19)) if mask >> i & 1]
            nn = 105
            for q in Pi:
                nn *= q
            c, least, _ = C.count([b % nn for b in B], nn)
            want = 247170 + sum(VAL[q] for q in Pi) - j * (j + 1) * (11 in Pi and 13 in Pi) - 2 * h * (11 in Pi and 19 in Pi)
            assert c == want, ("DIFFERENT", j, h, Pi, c, want, B)
            assert c <= 247170 + sum(VAL[q] for q in Pi)
            n_cnt += 1
print("seed %d: %d exact counts (one system of the kind for each (j, h), reduced for each of the sixteen sets Pi): count == 247170 + 994[11] + 272[13] + 20[17] + 6[19] - j(j+1)[11 and 13 in Pi] - 2h[11 and 19 in Pi] (asserted); seconds %.0f"
      % (seed, n_cnt, time.time() - t0))
