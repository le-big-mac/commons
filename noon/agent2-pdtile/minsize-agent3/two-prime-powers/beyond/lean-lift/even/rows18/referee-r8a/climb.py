# Referee's search: climb on |S'| + |N'(B)| (and on |S'| alone) for multisets of eighteen elements on Z_(3m) with
# X = 0, Y = 1, Z = 2 modulo 3 (first split (8,6,4), III empty).  Everything from the definition (rc.py).
# usage: climb.py M SEED SECONDS OBJECTIVE(sum|sp)
import sys, time, random
import numpy as np
import rc

m = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3]); obj = sys.argv[4]
rnd = random.Random(seed)
t0 = time.time()
n = 3 * m
primes = [p for p in (5, 7, 11) if m % p == 0]
pp = {p: p ** rc.vp(m, p) for p in primes}
S = rc.signs(18)
PART = [0] * 8 + [1] * 6 + [2] * 4
divs = rc.divisors(n)
tot = S.sum(axis=1)
F0 = tot == 0
sx = S[:, :8].sum(axis=1); sy = S[:, 8:14].sum(axis=1); sz = S[:, 14:].sum(axis=1)
eq = (sx == sy) & (sy == sz)
_crt = {}
def elem(part, res):
    key = (part,) + tuple(res)
    if key not in _crt:
        for x in range(n):
            if x % 3 == part and all(x % pp[p] == r for p, r in zip(primes, res)):
                _crt[key] = x
                break
    return _crt[key]

def value(state):
    B = [elem(PART[j], state[j]) for j in range(18)]
    bm = rc.bad_masks(B, divs)
    N = np.zeros(len(tot), dtype=bool); II = np.zeros(len(tot), dtype=bool)
    for d in divs:
        if d % 3:
            N |= bm[d]
        else:
            II |= bm[d]
    Sp = II & ~F0 & ~eq
    Np = N & ~F0
    return 2 * int(Sp.sum()), 2 * int(Np.sum()), 2 * int((Sp | Np).sum()), B

HEAVY = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]
def start():
    r = rnd.random()
    state = []
    if r < 0.8 and 5 in primes:
        s = rnd.choice(HEAVY)
        cls = []
        for t, c in enumerate(s):
            cls += [t] * c
        if rnd.random() < 0.5:
            rnd.shuffle(cls)
        else:
            # deal in pairs
            prs = [cls[i:i + 2] for i in range(0, 18, 2)]
            rnd.shuffle(prs)
            cls = [x for pr in prs for x in pr]
        seven = []
        if 7 in primes:
            lab = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
            if rnd.random() < 0.5:
                prs = [lab[i:i + 2] for i in range(0, 18, 2)]
                rnd.shuffle(prs)
                lab = [x for pr in prs for x in pr]
            else:
                rnd.shuffle(lab)
            seven = lab
        for j in range(18):
            res = []
            for p in primes:
                if p == 5:
                    res.append(cls[j] if pp[5] == 5 else cls[j] + 5 * rnd.choice([0, 0, rnd.randrange(5)]))
                elif p == 7:
                    res.append(seven[j])
                else:
                    res.append(0)
            state.append(res)
    else:
        state = [[rnd.randrange(pp[p]) if rnd.random() < 0.7 else 0 for p in primes] for j in range(18)]
    return state

best = (-1, None)
bests = {}
starts = 0; evals = 0
while time.time() - t0 < secs:
    st = start(); starts += 1
    sp, np_, un, B = value(st); evals += 1
    cur = sp + np_ if obj == 'sum' else sp
    stale = 0
    while stale < 150 and time.time() - t0 < secs:
        new = [list(r) for r in st]
        k = rnd.choice([1, 1, 2])
        js = rnd.sample(range(18), k)
        pi = rnd.randrange(len(primes))
        if k == 2 and rnd.random() < 0.5:
            new[js[0]][pi], new[js[1]][pi] = new[js[1]][pi], new[js[0]][pi]
            if new == st:
                continue
        else:
            v = rnd.randrange(pp[primes[pi]])
            for j in js:
                new[j][pi] = v
        sp2, np2, un2, B2 = value(new); evals += 1
        val = sp2 + np2 if obj == 'sum' else sp2
        if val >= cur:
            if val > cur:
                stale = 0
            else:
                stale += 1
            st, cur, sp, np_, un, B = new, val, sp2, np2, un2, B2
        else:
            stale += 1
        if cur > best[0]:
            best = (cur, (sp, np_, un, sorted(B)))
    key = cur
    bests[key] = bests.get(key, 0) + 1
print('climb.py: Z_%d, seed %d, objective %s, %d starts, %d exact counts, %.0f seconds' % (n, seed, obj, starts, evals, time.time() - t0))
print('   largest value met: %d as (S-prime %d, N-prime %d, union %d) on %s' % (best[0], best[1][0], best[1][1], best[1][2], best[1][3]))
print('   end values of the climbs (value: number of climbs):', sorted(bests.items(), reverse=True)[:12])
