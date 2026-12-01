# Second look: search for a pair (X, Y) with |Pi^-(X, Y)| above 2952 (so for a multiset of the row with |III°| above
# 17712), with N'(X) not empty of each kind: least divisor 5 ('a'), 25 ('b', modulus with 25; 'b7' with 25 and 7),
# 7.5 with a sum +-2 at 35 ('c').  The 3-trees are those of the text's multiset with 17712 (X = (6,2,2) at level 3, its
# class of six split at level 4; Y = (4,2,2) at level 2 < 3), where the two other terms of Statement R are at their
# largest (2016 and 912); the residues prime to 3 are searched.  All counts from the definitions (s2_pi.pi_counts).
# usage: s2_search.py KIND SEED SECONDS
import sys, time, random
import numpy as np
import rf_lib as L
import s2_pi as S

kind, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
X3 = [0, 0, 27, 27, 54, 54, 9, 9, 18, 18]
Y3 = [1, 1, 1, 1, 10, 10, 19, 19]      # EQUAL LEVELS: Y splits at level 3, as X does; Statement R (2) has |Pi| <= 2944 there
m = {'a': 35, 'b': 25, 'b7': 175, 'c': 35}[kind]
e0 = {'a': 5, 'b': 25, 'b7': 25, 'c': 35}[kind]
n = 243 * m
divs = L.divisors(n)

def crt(r3, rm):
    return (r3 * m * pow(m, -1, 243) + rm * 243 * pow(243, -1, m)) % n

def make_x():
    if kind == 'a':
        r5 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
        rng.shuffle(r5)
        c7 = rng.randrange(7)
        r7 = [c7] * 10 if rng.random() < 0.6 else [rng.choice([c7, rng.randrange(7)]) for _ in range(10)]
        rm = [next(x for x in range(35) if x % 5 == a and x % 7 == b) for a, b in zip(r5, r7)]
    elif kind in ('b', 'b7'):
        c = rng.randrange(5)
        dg = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
        rng.shuffle(dg)
        r25 = [c + 5 * d for d in dg]
        if kind == 'b':
            rm = r25
        else:
            c7 = rng.randrange(7)
            r7 = [c7] * 10 if rng.random() < 0.6 else [rng.choice([c7, rng.randrange(7)]) for _ in range(10)]
            rm = [next(x for x in range(175) if x % 25 == a and x % 7 == b) for a, b in zip(r25, r7)]
    else:
        # ((4,1^6); 0) at 7 and ((6,1,1,1,1); 0) at 5: six single elements of 7 in one class a modulo 5, the four of the
        # class of 7 in the four other classes modulo 5
        r7s = rng.sample(range(7), 7)
        r5s = rng.sample(range(5), 5)
        roles = [(r5s[0], r7s[1 + t]) for t in range(6)] + [(r5s[1 + t], r7s[0]) for t in range(4)]
        rng.shuffle(roles)
        rm = [next(x for x in range(35) if x % 5 == a and x % 7 == b) for a, b in roles]
    return [crt(r3, r) for r3, r in zip(X3, rm)], rm

def make_y_res():
    r = rng.random()
    if r < 0.7:
        a, a2 = rng.sample(range(e0), 2)
        f = a if rng.random() < 0.6 else (a2 if rng.random() < 0.5 else rng.randrange(e0))
        c4 = [a, a2, f, f]
        rng.shuffle(c4)
        res = c4 + ([a, a2] if rng.random() < 0.5 else [a2, a]) + ([a, a2] if rng.random() < 0.5 else [a2, a])
        if m != e0:
            q = m // e0
            cq = rng.randrange(q)
            qs = [cq if rng.random() < 0.8 else rng.randrange(q) for _ in res]
            res = [next(x for x in range(m) if x % e0 == t and x % q == u) for t, u in zip(res, qs)]
        return res
    return [rng.randrange(m) for _ in range(8)]

t0 = time.time()
best = (0, None)
evals = 0
starts = 0
met = 0
kinds_seen = {}
maxPi = 0
while time.time() - t0 < secs:
    X, xm = make_x()
    bx = {d: L.bad_at(X, d) for d in divs}
    NpX = np.zeros(1024, dtype=bool)
    least = None
    for e in divs:
        if e % 3 and e > 1 and bx[e].any():
            NpX |= bx[e]
    NpX &= ~bx[1]
    if not NpX.any():
        continue
    i0 = int(np.nonzero(NpX)[0][0])
    least = min(e for e in divs if e % 3 and e > 1 and bx[e][i0])
    sgn = [1 if (i0 >> t) & 1 else -1 for t in range(10)]
    kinds_seen[(int(NpX.sum()), least, abs(sum(sgn)))] = kinds_seen.get((int(NpX.sum()), least, abs(sum(sgn))), 0) + 1
    starts += 1
    yres = make_y_res()
    def value(yr):
        Y = [crt(r3, r) for r3, r in zip(Y3, yr)]
        by = {d: L.bad_at(Y, d) for d in divs}
        p, pm, _, _ = S.pi_counts(n, X, Y, by=by, bx=bx, divs=divs)
        return p, pm, Y
    p, cur, Y = value(yres)
    evals += 1
    stall = 0
    while time.time() - t0 < secs and stall < 60:
        new = list(yres)
        i = rng.randrange(8)
        if rng.random() < 0.5:
            new[i] = yres[rng.randrange(8)]
        else:
            new[i] = rng.randrange(m)
        if new == yres:
            continue
        p2, c2, Y2 = value(new)
        evals += 1
        assert c2 <= 2952, ('|Pi^-| above 2952', n, X, Y2, c2)
        assert p2 <= 2944, ('|Pi| above 2944 at equal levels', n, X, Y2, p2)
        maxPi = max(maxPi, p2)
        if c2 >= cur:
            if c2 > cur:
                stall = 0
            yres, cur, Y, p = new, c2, Y2, p2
        stall += 1
    assert cur <= 2952
    if cur == 2952:
        met += 1
    if cur > best[0]:
        best = (cur, (n, X, Y, p))
print(f'kind {kind}, Z_{n}, seed {seed}: {starts} starts with N\'(X) not empty, {evals} pairs counted; no pair with |Pi^-| above 2952 and none with |Pi| above 2992; '
      f'starts that ended at |Pi^-| = 2952: {met}; largest |Pi| met: {maxPi}')
print('   N\'(X) of the starts as (|N\'(X)|, least divisor prime to 3 of a signing, absolute sum): number of starts:', dict(sorted(kinds_seen.items())))
print('   largest |Pi^-| met:', best)
