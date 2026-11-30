# Second look: built and random multisets with the 3-split (15,3) on Z_405, Z_945, Z_2835, Z_135, Z_81; exact counts (rc.py).
# Asserts Lemma L153: III outside sum 0 at most 5592 (so at most 8316), bad outside sum 0 at most 6136 (so at most 8860),
# the signings of III outside sum 0 bad at one value of v_3(d) only, II inside N (two classes).   Usage: l153r.py SEED SECONDS
import sys, time, random
import numpy as np
from rc import bad_at, signs, divisors
seed = int(sys.argv[1]); limit = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
S, zero = signs(18); nz = ~zero
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def tree3(k, v, depth=1):
    # 3-adic digits (levels 2..v) for k elements of the class 0 modulo 3
    out = [[0]*(v-1) for _ in range(k)]
    def rec(idx, lev):
        if lev > v or len(idx) < 2 or rng.random() < 0.25: return
        r = len(idx); c = rng.random()
        if c < 0.3 and r >= 3: p = [r-2, 1, 1]
        elif c < 0.5 and r >= 4: p = [r-2, 2]
        elif c < 0.7 and r >= 3: a = r//3; p = [r-2*a, a, a]
        elif c < 0.85: a = rng.randint(1, r-1); p = [a, r-a]
        else:
            a = rng.randint(1, r-2) if r >= 3 else 1; b = rng.randint(1, r-a-1) if r-a >= 2 else 0
            p = [x for x in (a, b, r-a-b) if x > 0]
        ds = rng.sample(range(3), len(p)); pos = 0
        for a, d in zip(p, ds):
            sub = idx[pos:pos+a]; pos += a
            for e in sub: out[e][lev-2] = d
            rec(sub, lev+1)
    rec(list(range(k)), 2)
    return out
stats = dict(n=0, maxIII=0, maxbad=0, mods={}, withIII=0, ex=None)
fixed = [('three classes of five modulo 9 and T = {1,4,7} on Z_9', [0]*5+[3]*5+[6]*5+[1, 4, 7], 9)]
while time.time()-t0 < limit:
    if fixed: name, B, n = fixed.pop()
    else:
        v, m = rng.choice([(4, 5), (3, 35), (4, 35), (3, 5), (4, 1), (2, 35), (2, 385)])
        n = 3**v*m
        dig = tree3(15, v)
        # residues modulo m for C: pairs equal, or by a structure at 5 and 7
        c = rng.random(); resm = []
        if m == 1: resm = [0]*15
        elif c < 0.3: resm = [0]*15
        elif c < 0.6:
            r5 = rng.choice([[0]*11+[1, 2, 3, 4], [0]*7+[1, 1, 2, 2, 3, 3, 4, 4], [0]*3+[1]*3+[2]*3+[3]*3+[4]*3, [rng.randrange(5) for _ in range(15)]]); rng.shuffle(r5)
            r7 = rng.choice([[0]*15, [0]*9+[1, 2, 3, 4, 5, 6], [rng.randrange(7) for _ in range(15)]]); rng.shuffle(r7)
            resm = [next(x for x in range(m) if x % 5 == a % 5 and (m % 7 or x % 7 == b)) if m % 5 == 0 else 0 for a, b in zip(r5, r7)]
        else: resm = [rng.randrange(m) for _ in range(15)]
        C = []
        for k in range(15):
            x3 = sum(d*3**(j+1) for j, d in enumerate(dig[k]))          # 0 modulo 3
            C.append(next(x for x in range(x3, n, 3**v) if x % m == resm[k]))
        kT = rng.randint(1, v-1); t = 1+3*rng.randrange(3**(v-kT-1)) if v-kT-1 >= 0 else 1
        tm = rng.randrange(m) if rng.random() < 0.3 else 0
        t0_ = next(x for x in range(n) if x % 3**(v-kT) == t % 3**(v-kT) and x % m == tm)
        T = [(t0_ + j*n//3**kT) % n for j in range(3)]
        if rng.random() < 0.1: T[2] = T[1]
        B = C+T; name = 'random'
        if len({b % 3 for b in C}) != 1 or len({b % 3 for b in T}) != 1 or C[0] % 3 == T[0] % 3: continue
    N = np.zeros(S.shape[0], dtype=bool); II = N.copy(); III = N.copy(); lev = set()
    for d in divisors(n):
        bd = bad_at(B, d); v_ = v3(d)
        if v_ == 0: N |= bd
        elif v_ == 1: II |= bd
        else:
            III |= bd
            if (bd & nz).any(): lev.add(v_)
    a = 2*int((III & nz).sum()); b = 2*int(((N | II | III) & nz).sum())
    assert a <= 5592 and b <= 6136, (B, n, a, b)
    assert len(lev) <= 1, (B, n, lev)
    assert not (II & nz & ~N).any(), (B, n)
    stats['n'] += 1; stats['mods'][n] = stats['mods'].get(n, 0)+1
    if a: stats['withIII'] += 1
    if a > stats['maxIII']: stats['maxIII'] = a; stats['ex'] = (n, sorted(B), a, b)
    stats['maxbad'] = max(stats['maxbad'], b)
    if name != 'random': print(name, ': III outside sum 0', a, ', bad outside sum 0', b)
print('seed', seed, ':', stats['n'], 'multisets with the 3-split (15,3);', stats['withIII'], 'of them with a signing of III outside sum 0; every assertion passed')
print('largest III outside sum 0 met:', stats['maxIII'], '(bounds 5592 and 8316); largest bad outside sum 0 met:', stats['maxbad'], '(6136 and 8860); the multiset with the largest III:', stats['ex'])
print('moduli:', sorted(stats['mods'].items()), '; seconds', round(time.time()-t0))
