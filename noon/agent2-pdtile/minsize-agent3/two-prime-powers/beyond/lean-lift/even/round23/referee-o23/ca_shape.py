# COUNTS-A: for a full group of 7 (level 1, modulus 35 or 175) with given sizes, look for residues modulo 5 (25)
# that carry many signings bad at 7 * 5^k (k >= 0): design starts and random starts, then a climb by single changes.
# usage: ca_shape.py SEED SECONDS MODULUS SIZES(comma)    e.g. 4,4,3,3,3,3,3
import sys, time, random
from ca_count import Counter, factor

seed, secs, n = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
shape = [int(x) for x in sys.argv[4].split(',')]
m = sum(shape)
A5 = factor(n)[5]
P5 = 5 ** A5
rnd = random.Random(seed)
r7 = []
for c, s in enumerate(shape):
    r7 += [c] * s
M7, M5 = n // 7, n // P5
i7, i5 = pow(M7, -1, 7), pow(M5, -1, P5)


def build(r5):
    return [(a * M7 * i7 + b * M5 * i5) % n for a, b in zip(r7, r5)]


def score(r5):
    C = Counter(build(r5), n)
    mask = C.badmask([7 * 5 ** k for k in range(A5 + 1)])
    return 2 * int(mask.sum())


def start():
    r0 = rnd.randrange(5)
    oth = [x for x in range(5) if x != r0]
    out = []
    u = rnd.random()
    for s in shape:
        if u < 0.5:      # design A: classes of three inside r0, classes of four on the four others
            if s == 4:
                out += oth
            elif s == 3 and rnd.random() < 0.8:
                out += [r0] * 3
            elif s == 3:
                y = rnd.choice(oth)
                out += [r0, y, y]
            else:
                out += [rnd.choice([r0, rnd.randrange(5)]) for _ in range(s)]
        else:
            mode = rnd.choice(['r0', 'pool', 'rand', 'oth'])
            if mode == 'r0':
                out += [r0] * s
            elif mode == 'pool':
                pool = [r0, rnd.choice(oth)]
                out += [rnd.choice(pool) for _ in range(s)]
            elif mode == 'oth' and s == 4:
                out += oth
            else:
                out += [rnd.randrange(5) for _ in range(s)]
    if A5 == 2:
        out = [x + 5 * rnd.choice([0, 0, 0, 1]) for x in out]
    return out


t0 = time.time()
best = (-1, None)
ncount = 0
nstart = 0
hist = {}
while time.time() - t0 < secs:
    r5 = start()
    cur = score(r5)
    ncount += 1
    nstart += 1
    stale = 0
    while time.time() - t0 < secs and stale < 60:
        r2 = list(r5)
        j = rnd.randrange(m)
        r2[j] = rnd.randrange(P5)
        if rnd.random() < 0.3:
            j2 = rnd.randrange(m)
            r2[j2] = rnd.randrange(P5)
        if r2 == r5:
            continue
        new = score(r2)
        ncount += 1
        if new > cur:
            stale = 0
        else:
            stale += 1
        if new >= cur:
            r5, cur = r2, new
    hist[cur] = hist.get(cur, 0) + 1
    if cur > best[0]:
        best = (cur, list(r5))
        print('  best so far', cur, 'residues modulo %d by class of 7:' % P5,
              [r5[sum(shape[:c]):sum(shape[:c + 1])] for c in range(len(shape))], 'at %.0f s' % (time.time() - t0))
        sys.stdout.flush()
print('shape', tuple(shape), 'on Z_%d, %d elements, seed %d: starts %d, exact counts %d, seconds %.0f' %
      (n, m, seed, nstart, ncount, time.time() - t0))
print('the largest number of signings bad at 7*5^k met:', best[0], '; multiset:', sorted(build(best[1])))
print('end values of the climbs (value: climbs), the ten largest:', sorted(hist.items(), reverse=True)[:10])
