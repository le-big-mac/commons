"""R1066: the frame test of t_frame.py (its functions, taken by executing its source up to its main part) on a family
with N'(X) NOT EMPTY: X = five pairs of equal elements, one pair in each class modulo 5 (ten equal signs are bad at 5);
Y, Z as in t_frame.py's mode `mixed` or `pairs`.  Moves keep the classes modulo 5 of X.
usage: t_frame5.py SEED SECONDS MODE N   (5 | N)"""
import sys, time, random
src = open('t_frame.py').read()
exec(src[:src.index('seed, secs, mode, n = ')])
seed, secs, mode, n = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], int(sys.argv[4])
assert n % 5 == 0 and n % 25 != 0
rng = random.Random(seed); t0 = time.time(); cnt = 0; best = (0,); nn = 0; over = 0
m5 = n // 5
divs5 = [d for d in divisors(m5) if d > 1]
def lift(r, t): return next(b for b in range(r % m5, n, m5) if b % 5 == t)
def rndX():
    pool = [rng.randrange(m5) for _ in range(rng.randint(1, 3))]
    out = []
    for t in range(5):
        r = rng.choice(pool)
        if rng.random() < 0.7:
            d = rng.choice(divs5); r = (r + d * rng.randrange(m5 // d)) % m5
        out += [lift(r, t)] * 2
    return sorted(out)
def moveX(X):
    vals = sorted(set(X)); b = rng.choice(vals); o = rng.choice(vals)
    d = rng.choice(divs5); r = (o % m5 + d * rng.randrange(m5 // d)) % m5
    return sorted([x for x in X if x != b] + [lift(r, b % 5)] * 2)
def moveK(K):
    K2 = list(K)
    if mode == 'pairs':
        b = rng.choice(sorted(set(K2))); k = K2.count(b); d = rng.choice([x for x in divisors(n) if x > 1])
        nb = (rng.choice(K2) + d * rng.randrange(n // d)) % n
        return sorted([x for x in K2 if x != b] + [nb] * k)
    i = rng.randrange(len(K2)); d = rng.choice([x for x in divisors(n) if x > 1])
    K2[i] = (rng.choice(K2) + d * rng.randrange(n // d)) % n
    return sorted(K2)
while time.time() - t0 < secs:
    X = rndX(); Y = rnd_class(rng, n, 6, mode); Z = rnd_class(rng, n, 6, mode)
    cur, parts, npr = run(X, Y, Z, n); cnt += 1; nn += npr > 0; stale = 0
    while stale < 40 and time.time() - t0 < secs:
        which = rng.randrange(3); trial = [X, Y, Z]
        trial[which] = moveX(X) if which == 0 else moveK(trial[which])
        t, parts, npr = run(*trial, n); cnt += 1; nn += npr > 0; over += t > 16992
        if t > best[0]: best = (t, parts, npr, list(trial[0]), list(trial[1]), list(trial[2]))
        if t >= cur:
            stale = 0 if t > cur else stale + 1; X, Y, Z = trial; cur = t
        else: stale += 1
print('frame with N\'(X) not empty, seed %d, %s, Z_%d: %d triples of multisets in %.0f s, %d of them with N\'(X) not empty; the three inequalities of the frame and |T| <= 17104 held for every one; %d have |T| > 16992' % (seed, mode, n, cnt, time.time() - t0, nn, over))
print('   largest |T| met: %d, with (|T_A|, bound, |T_B|, bound, |T_C|, bound) = %s, |N\'(X)| = %d, at X %s Y %s Z %s' % best)
