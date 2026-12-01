import time, random, sys
from pairsmitm import Setup
for K, N in ((13, 25515), (14, 25515), (15, 76545), (16, 76545)):
    t0 = time.time(); S = Setup(N, K); t1 = time.time(); rng = random.Random(1); n = 0
    while time.time() - t1 < 4: S.count([rng.randrange(N) for _ in range(K)]); n += 1
    print('K = %d on Z_%d: setup %.1f s; %.1f counts a second (random pairs); sum 0: %d' % (K, N, t1 - t0, n / (time.time() - t1), S.sum0), flush=True)
