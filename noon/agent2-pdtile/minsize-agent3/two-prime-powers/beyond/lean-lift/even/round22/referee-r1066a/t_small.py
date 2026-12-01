# Referee's small checks.
# (i) Lemma L622 (2), the words "with class sums +-6, 0, 0": X with 3-split (6,2,2) whose class of six has 3-split (4,1,1) and O not empty.
# (ii) "Q6": a signing of sum 0 of six elements that is bad at e (3 does not divide e) is bad at every divisor of e.
import sys, random, time
from core22 import *

def crtd(res):
    n = 1
    b = 0
    for q, r in res.items():
        while b % q != r % q:
            b += n
        n *= q
    return b

# (i)
n = 45
C4 = [crtd({9: 0, 5: c}) for c in (1, 2, 3, 4)]
u, u2 = crtd({9: 3, 5: 0}), crtd({9: 6, 5: 0})
X = C4 + [u, u2] + [1, 1] + [2, 2]
j, sizes, cls = split(X, n)
mk = masks(X, n)
divs = divisors(n)
sm = sums(10)
print('(i) X =', X, 'on Z_45: 3-split', sizes, 'at level', j, '; the class of six', [X[i] for i in cls[0]], 'has 3-split', split([X[i] for i in cls[0]], n)[1])
found = set()
for s, m in mk.items():
    if sm[s] == 0:
        continue
    for i, d in enumerate(divs):
        if (m >> i) & 1 and v3(d) > j:
            cs = tuple(sum(1 - 2 * ((s >> t) & 1) for t in c) for c in cls)
            found.add((cs, d))
print('    signings outside F_0 that are bad at a level above j_X: (class sums, divisor):', sorted(found))

# (ii)
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
secs = float(sys.argv[2]) if len(sys.argv) > 2 else 20
t0 = time.time()
cnt = 0
hits = 0
viol = 0
sm6 = sums(6)
while time.time() - t0 < secs:
    n = rng.choice([35, 175, 245, 385, 455, 5005, 1225, 55, 77, 65, 91, 85])
    fam = rng.choice(['free', 'few', 'pairs', 'pairs'])
    K = randq(6, n, rng, fam)
    if rng.random() < 0.5:
        # make three pairs congruent modulo a divisor
        ds = [d for d in divisors(n) if d > 1]
        d = rng.choice(ds)
        K = [K[0], K[0] + d * rng.randrange(n // d), K[2], K[2] + d * rng.randrange(n // d), K[4], K[4] + d * rng.randrange(n // d)]
        K = [x % n for x in K]
    mk = masks(K, n)
    divs = divisors(n)
    cnt += 1
    for s, m in mk.items():
        if sm6[s] != 0:
            continue
        for i, e in enumerate(divs):
            if (m >> i) & 1 and e > 1:
                hits += 1
                for i2, e2 in enumerate(divs):
                    if e % e2 == 0 and not (m >> i2) & 1:
                        viol += 1
                        print('    VIOLATION', K, n, s, e, e2)
print('(ii) %d multisets of six elements on moduli prime to 3; %d pairs (signing of sum 0, divisor e > 1 at which it is bad); violations of "bad at every divisor of e": %d' % (cnt, hits, viol))
