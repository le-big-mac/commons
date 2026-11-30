# A walk aimed at the row (12,2,2): multisets with classes (12,2,2) modulo 3; exact counts by rfcore at every step;
# climbs on the number of bad signings outside F_0 (the row: at most 2338; 2349 or more would refute Theorem A16).
# Starts: the multisets below (met by r1222.py), with zero to three elements moved.
# usage: walk1222.py SEED SECONDS
import sys, time, random, math
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16b')
import rfcore as rc

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
STARTS = [
 (945, [465, 780, 192, 867, 777, 462, 690, 690, 666, 666, 558, 243, 34, 34, 884, 884]),     # 2264 outside F_0 (r1222.py, seed 21)
 (945, [144, 144, 12, 12, 792, 792, 744, 744, 240, 240, 816, 816, 442, 442, 827, 827]),     # III outside N' 576
 (945, [129, 909, 591, 831, 240, 210, 294, 639, 153, 558, 777, 477, 427, 802, 428, 53]),    # N' 136
]
def factor(n):
    out = []; p = 3
    while n > 1:
        if n % p == 0:
            q = 1
            while n % p == 0: n //= p; q *= p
            out.append((p, q))
        p += 2
    return out
def crt(parts):
    x, m = 0, 1
    for r, mod in parts:
        t = ((r - x) * pow(m, -1, mod)) % mod
        x += m * t; m *= mod
    return x % m
def move(xs, i, comps):
    p, q = rng.choice(comps)
    x = xs[i]; r = rng.random()
    if r < 0.15:
        return xs[rng.choice([k for k in range(16) if xs[k] % 3 == x % 3])]
    if p == 3:
        new = (x % 3) + 3 * rng.randrange(q // 3) if r < 0.6 else (x % 3) + 3 * ((xs[rng.randrange(16)] % q) // 3)
    else:
        new = rng.randrange(q) if r < 0.6 else xs[rng.randrange(16)] % q
    return crt([(new, q)] + [(x % q2, q2) for (p2, q2) in comps if q2 != q])
count = 0; fails = 0; big = {}
def evaluate(xs, n):
    global count, fails
    R = rc.analyse(xs, n)
    count += 1
    if R['split'] != (12, 2, 2): return -1
    bad = []
    if R['lowT']: bad.append('Lemma T')
    if R['eq3'] > 1584: bad.append('T > 1584')
    if R['SxN'] > 34: bad.append('S > 34')
    if R['IIxN'] > 1618: bad.append('II outside N\' > 1618')
    if R['IIIxN'] > 584: bad.append('III outside N\' > 584')
    if R['Np'] > 136: bad.append('N\' > 136')
    if R['beyond'] > 2338: bad.append('beyond > 2338')
    if bad:
        fails += 1; print('FAILURE', bad, 'Z_%d' % n, sorted(xs), R, flush=True)
    for nm in ('SxN', 'IIxN', 'IIIxN', 'Np', 'beyond'):
        if R[nm] > big.get(nm, (-1,))[0]: big[nm] = (R[nm], n, sorted(xs))
    return R['beyond']
starts = 0
while time.time() - t0 < secs:
    n, base = rng.choice(STARTS); comps = factor(n)
    xs = base[:]
    for _ in range(rng.randint(0, 3)):
        i = rng.randrange(16); xs[i] = move(xs, i, comps)
    starts += 1
    cur = evaluate(xs, n)
    if cur < 0: continue
    steps = 80
    for step in range(steps):
        if time.time() - t0 > secs: break
        T = 8.0 * (0.1) ** (step / steps)
        i = rng.randrange(16); new = move(xs, i, comps)
        if new == xs[i]: continue
        ys = xs[:]; ys[i] = new
        f = evaluate(ys, n)
        if f < 0: continue
        if f >= cur or rng.random() < math.exp((f - cur) / T):
            xs, cur = ys, f
print('row (12,2,2), walk, seed', seed, ':', starts, 'starts,', count, 'multisets counted in', round(time.time() - t0), 's; failures', fails)
names = dict(SxN='S (row: 34)', IIxN='II outside F_0 and N\' (row: 1618)', IIIxN='III outside F_0 and N\' (row: 584)', Np='N\' (136)', beyond='Bad outside F_0 (row: 2338)')
for nm in big: print('largest', names[nm], ':', big[nm])
