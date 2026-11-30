# A walk aimed at the row (6,6,4): multisets with classes (6,6,4) modulo 3; exact counts by rfcore at every step.
# usage: walk.py GOAL SEED SECONDS N [N ...]
#   GOAL sp    : climbs on |S'| (Lemma E664 (1): at most 18)
#   GOAL trade : climbs on |S'| + |N'| (at most 140)
#   GOAL total : climbs on the number of bad signings outside F_0 (at most 2348)
# Starts: named multisets (below) reduced to the modulus, with zero to three elements moved, or random pairs.
# A move changes one element at one prime-power component of the modulus other than its residue modulo 3
# (a random value, or the value of another element), or copies another element of its class modulo 3.
# Every multiset counted is held against |S'| <= 18, |S'| + |N'| <= 140, 2348, and (2), (3) of Lemma E664.
import sys, time, random, math
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16b')
import rfcore as rc

goal, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); MODS = [int(x) for x in sys.argv[4:]]
rng = random.Random(seed)
t0 = time.time()
REC = [184, 184, 406, 406, 700, 700, 332, 332, 620, 620, 908, 908, 183, 183, 237, 237]              # the brief's, on Z_945
TEN = [10, 1, 7, 13, 4, 4, 5, 11, 2, 8, 14, 14, 0, 6, 12, 3]                                        # |S'| = 10 on Z_15 (exh15all.py)
EIGHT = [1, 1, 1, 1, 7, 7, 5, 5, 11, 11, 2, 2, 0, 0, 6, 6]                                          # a multiset with sizes (6,4,2,2,2): see chk15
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
def start(n, comps):
    r = rng.random()
    if r < 0.7 and n % 15 == 0: base, bm = REC, 945
    elif r < 0.8: base, bm = TEN, 15
    else: base, bm = None, None
    xs = []
    if base is None:
        # random pairs: three pairs in class 1, three in class 2, two in class 0 modulo 3
        for res3, k in ((1, 3), (2, 3), (0, 2)):
            for _ in range(k):
                parts = []
                for p, q in comps:
                    if p == 3: parts.append((res3 + 3 * rng.randrange(q // 3), q))
                    else: parts.append((rng.randrange(q), q))
                xs += [crt(parts)] * 2
    else:
        for b in base:
            parts = []
            for p, q in comps:
                g = math.gcd(q, bm)
                parts.append(((b % g) + g * (rng.randrange(q // g) if rng.random() < 0.15 else 0), q) if g < q else (b % q, q))
            xs.append(crt(parts))
        # keep the residue modulo 3 of the base
        for _ in range(rng.randint(0, 3)):
            i = rng.randrange(16); xs[i] = move(xs, i, n, comps)
    return xs
def move(xs, i, n, comps):
    p, q = rng.choice(comps)
    x = xs[i]
    r = rng.random()
    if r < 0.15:
        j = rng.choice([k for k in range(16) if xs[k] % 3 == x % 3])
        return xs[j]
    if p == 3:
        if q == 3: return x
        new = (x % 3) + 3 * rng.randrange(q // 3) if r < 0.6 else (x % 3) + 3 * ((xs[rng.randrange(16)] % q) // 3)
    else:
        new = rng.randrange(q) if r < 0.6 else xs[rng.randrange(16)] % q
    parts = [(new, q)] + [(x % q2, q2) for (p2, q2) in comps if q2 != q]
    return crt(parts)
count = 0; fails = 0; permod = {}
bigS = (-1,); bigT = (-1,); bigB = (-1,); byn = {}
def evaluate(xs, n):
    global count, fails, bigS, bigT, bigB
    R = rc.analyse(xs, n)
    count += 1; byn[n] = byn.get(n, 0) + 1
    if R['split'] != (6, 6, 4): return -1, R
    fl = rc.first_live(xs, n, 5); st = fl[1] if fl else None
    Sp, Np, bey = R['Sp'], R['Np'], R['beyond']
    bad = []
    if Sp > 18: bad.append('Sp > 18')
    if Sp + Np > 140: bad.append('Sp + Np > 140')
    if bey > 2348: bad.append('beyond > 2348')
    if R['III'] > 336: bad.append('III > 336')
    if R['eq3'] > 1872: bad.append('eq3 > 1872')
    if st == (((4, 4, 4, 2, 2),), 0) and Sp > 4: bad.append('(2)')
    if st == (((6, 4, 2, 2, 2),), 0) and Sp > 8: bad.append('(3)')
    if R['lowT']: bad.append('Lemma T')
    if n % 27 and (R['III'] > 240 or bey > 2252): bad.append('Remark D16-prime (1): 27 does not divide n')
    if n % 7 and (Sp + Np > 132 or bey > 2340): bad.append('Remark D16-prime (1): 7 does not divide n')
    pm = permod.setdefault(n, [0, 0, 0]); pm[0] = max(pm[0], bey); pm[1] = max(pm[1], Sp + Np); pm[2] = max(pm[2], R['III'])
    if bad:
        fails += 1; print('FAILURE', bad, 'Z_%d' % n, sorted(xs), R, st, flush=True)
    if Sp > bigS[0]: bigS = (Sp, Np, n, sorted(xs), st)
    if Sp + Np > bigT[0]: bigT = (Sp + Np, Sp, Np, n, sorted(xs), st)
    if bey > bigB[0]: bigB = (bey, n, sorted(xs), st)
    f = {'sp': Sp + 0.001 * Np, 'trade': Sp + Np, 'total': bey}[goal]
    return f, R
starts = 0
while time.time() - t0 < secs:
    n = rng.choice(MODS); comps = factor(n)
    xs = start(n, comps); starts += 1
    cur, R = evaluate(xs, n)
    if cur < 0: continue
    steps = 150 if n < 500 else 60
    T0 = {'sp': 1.5, 'trade': 3.0, 'total': 6.0}[goal]
    for step in range(steps):
        if time.time() - t0 > secs: break
        T = T0 * (0.1) ** (step / steps)
        i = rng.randrange(16)
        new = move(xs, i, n, comps)
        if new == xs[i]: continue
        ys = xs[:]; ys[i] = new
        f, R = evaluate(ys, n)
        if f < 0: continue
        if f >= cur or rng.random() < math.exp((f - cur) / T):
            xs, cur = ys, f
print('goal', goal, 'seed', seed, 'moduli', MODS, ':', starts, 'starts,', count, 'multisets counted in', round(time.time() - t0), 's; failures', fails)
print('by modulus:', dict(sorted(byn.items())))
print('by modulus: largest count outside F_0, largest S+N, largest III outside F_0 (second look, Remark D16-prime (1)):', dict(sorted(permod.items())))
print('largest |S\'| (with its |N\'|, modulus, multiset, structure at 5):', bigS)
print('largest |S\'| + |N\'|:', bigT)
print('largest count outside F_0:', bigB)
