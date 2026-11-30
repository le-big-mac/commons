# t_small_r.py -- Fact O and Fact E14 against exact counts (referee's counter).
# Exhaustive: all multisets of Z_7, Z_11, Z_13 (the count depends on the class sizes only: all partitions) and of
# Z_49, Z_121, Z_169 (it depends on the two-level sizes only: all partitions of partitions), for r = 3, 5, 7, 9, 11
# (Fact O) and r = 14 (Fact E14).  Then random and low-entropy multisets on Z_77, Z_91, Z_143, Z_539, Z_637, Z_1001.
# usage: t_small_r.py SEED SECONDS_FOR_THE_RANDOM_PART
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/rows18/referee-r10a')
import numpy as np
import rfc

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rnd = random.Random(seed)


def partitions(g, k, mx=None):
    """partitions of g into at most k positive parts"""
    if mx is None:
        mx = g
    if g == 0:
        yield ()
        return
    if k == 0:
        return
    for x in range(min(g, mx), 0, -1):
        for r in partitions(g - x, k - 1, x):
            yield (x,) + r


def two_level(g, q):
    """all multisets of partitions (each into at most q parts) with total g and at most q members"""
    def rec(rem, k, last):
        if rem == 0:
            yield ()
            return
        if k == 0:
            return
        for size in range(min(rem, last[0] if last else rem), 0, -1):
            for p in partitions(size, q):
                key = (size, p)
                if last and key > last:
                    continue
                for rest in rec(rem - size, k - 1, key):
                    yield (p,) + rest
    yield from rec(g, q, None)


def check(A, n, r, tally):
    Np, No = rfc.nprime14(A, n)     # bad at some divisor > 1 (n is prime to 3), outside sum 0; and without r equal signs
    cnt, cnt0 = 2 * int(Np.sum()), 2 * int(No.sum())
    tally[r] = max(tally.get(r, 0), cnt)
    if r in (3, 5):
        return cnt == 0
    if r == 7:
        return cnt0 == 0
    if r == 9:
        return cnt <= 6
    if r == 11:
        return cnt <= 22
    if r == 14:
        return cnt0 == 0
    raise ValueError


t0 = time.time()
fails = 0
tally = {}
counts = {}
for q in (7, 11, 13):
    for r in (3, 5, 7, 9, 11, 14):
        for p in partitions(r, q):
            A = [j for j, c in enumerate(p) for _ in range(c)]
            counts[(q, r)] = counts.get((q, r), 0) + 1
            if not check(A, q, r, tally):
                fails += 1
                print('FAILURE', q, r, A, flush=True)
print('exhaustive, prime moduli (multisets by class sizes):', counts, '; largest number of signings outside sum 0 bad at a divisor > 1, by r:', dict(sorted(tally.items())), '; seconds', round(time.time() - t0))
tally2 = {}
counts2 = {}
for q in (7, 11, 13):
    for r in (3, 5, 7, 9, 11, 14):
        for tl in two_level(r, q):
            A = [j + q * t for j, p in enumerate(tl) for t, c in enumerate(p) for _ in range(c)]
            assert len(A) == r
            counts2[(q * q, r)] = counts2.get((q * q, r), 0) + 1
            if not check(A, q * q, r, tally2):
                fails += 1
                print('FAILURE', q * q, r, A, flush=True)
    print('exhaustive, Z_%d (multisets by two-level sizes):' % (q * q), {k: v for k, v in counts2.items() if k[0] == q * q}, '; largest by r so far:', dict(sorted(tally2.items())), '; seconds', round(time.time() - t0), flush=True)
t1 = time.time()
tally3 = {}
counts3 = {}
MODS = [(7, 11), (7, 13), (11, 13), (49, 11), (49, 13), (7, 11, 13), (7, 121)]
while time.time() - t1 < secs:
    mods = rnd.choice(MODS)
    r = rnd.choice([3, 5, 7, 9, 11, 11, 14, 14, 14])
    comp = []
    for q in mods:
        mode = rnd.choice(['rand', 'distinct', 'few', 'pairs', 'one-many'])
        if mode == 'rand':
            col = [rnd.randrange(q) for _ in range(r)]
        elif mode == 'distinct':
            pool = list(range(q))
            rnd.shuffle(pool)
            col = [pool[j % q] for j in range(r)]
        elif mode == 'few':
            pool = [rnd.randrange(q) for _ in range(rnd.choice([1, 2, 3]))]
            col = [rnd.choice(pool) for _ in range(r)]
        elif mode == 'pairs':
            col = []
            while len(col) < r:
                x = rnd.randrange(q)
                col += [x, x]
            col = col[:r]
        else:
            p = 7 if q % 7 == 0 else q
            pool = list(range(p))
            rnd.shuffle(pool)
            k = rnd.randrange(1, r)
            col = [pool[0]] * k + [pool[1 + (j % (p - 1))] for j in range(r - k)]
        rnd.shuffle(col)
        comp.append(col)
    n = 1
    for q in mods:
        n *= q
    A = [rfc.crt([c[i] for c in comp], list(mods)) for i in range(r)]
    counts3[r] = counts3.get(r, 0) + 1
    if not check(A, n, r, tally3):
        fails += 1
        print('FAILURE', n, r, A, flush=True)
print('random part: seed %d, %d seconds, multisets by r: %s on the moduli %s; largest by r: %s' % (seed, secs, dict(sorted(counts3.items())), [int(np.prod(m)) for m in MODS], dict(sorted(tally3.items()))))
print('asserted: r = 3, 5: none; r = 7: only seven equal signs; r = 9: at most 6; r = 11: at most 22; r = 14: outside sum 0 only fourteen equal signs')
print('all assertions passed' if not fails else 'FAILURES: %d' % fails)
