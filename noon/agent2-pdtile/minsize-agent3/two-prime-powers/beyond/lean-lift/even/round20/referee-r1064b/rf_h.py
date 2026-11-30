# Referee: Lemma C (H) held directly against exact counts: B heavy (4,4,4,4,4) at a level of 5, sub-multisets of ten, fourteen
# and sixteen elements (Y u Z, X u Z, X u Y, and random sub-multisets): every signing of N' against the lemma's list.
import sys, time, random, itertools
import numpy as np
import rfcount as rc
secs = float(sys.argv[1]); rng = random.Random(int(sys.argv[2])); t0 = time.time()
def crt(pairs):
    x, M = 0, 1
    for r, m in pairs:
        inv = pow(M, -1, m); x = x + M * (((r - x) * inv) % m); M *= m
    return x % M
fails = []; nsub = {10: 0, 14: 0, 16: 0}; nsig = {10: 0, 14: 0, 16: 0}; kinds = {}
def check(A, cls, m, tag):
    # A: residues modulo m (prime to 3); cls: class index (0..4) at the level of 5 of each element
    r = len(A)
    NA, bs, s = rc.nprime(A, m)
    nsub[r] += 1
    a = tuple(sorted((cls.count(t) for t in range(5)), reverse=True))
    # signings bad at some e prime to 15
    p15 = np.zeros(1 << r, dtype=bool)
    for d, b in bs.items():
        if d > 1 and d % 5: p15 |= b
    for t in np.nonzero(NA)[0]:
        t = int(t); nsig[r] += 1
        sg = [1 - 2 * ((t >> i) & 1) for i in range(r)]
        sums = [sum(sg[i] for i in range(r) if cls[i] == c) for c in range(5)]
        tot = sum(sg)
        ok = False; kind = None
        if p15[t]:
            kind = "prime to 15"
            if r == 10: ok = False
            elif r == 14: ok = abs(tot) == 14
            else: ok = abs(tot) in (14, 4)
        if not ok:
            if min(cls.count(c) for c in range(5)) > 0:
                if all(x % 2 == 0 for x in a):
                    ok = len(set(sums)) == 1 and abs(sums[0]) == 2 and a in ((2, 2, 2, 2, 2), (4, 4, 2, 2, 2), (4, 4, 4, 2, 2)); kind = "five equal sums on " + str(a)
                elif a == (4, 3, 3, 3, 3):
                    w = [sg[i] for i in range(r) if cls.count(cls[i]) == 4][0]
                    ok = all(sg[i] == (w if cls.count(cls[i]) == 4 else -w) for i in range(r)); kind = "(4,3,3,3,3)"
        kinds[(r, kind)] = kinds.get((r, kind), 0) + 1
        if not ok: fails.append((tag, r, a, A, m, t))
cols15 = [(a, b, 4 - a - b) for a in range(5) for b in range(5 - a)]
types = [c for c in itertools.combinations_with_replacement(cols15, 5) if sum(x[0] for x in c) == 10 and sum(x[1] for x in c) == 6]
rounds = 0
while time.time() - t0 < secs:
    for ty in types:
        if time.time() - t0 > secs: break
        cells = []
        for t, (x, y, z) in enumerate(ty): cells += [(0, t)] * x + [(1, t)] * y + [(2, t)] * z
        k = rounds % 5
        lev2 = (rounds % 2 == 1)
        if k == 0: other = [(0, 7)] * 20; m = 35
        elif k == 1:
            r7 = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]; rng.shuffle(r7); other = [(v, 7) for v in r7]; m = 35
        elif k == 2: other = [(rng.randrange(7), 7) for _ in range(20)]; m = 35
        elif k == 3:
            # X u Z seven pairs modulo 7, or X u Y (4,2^6) modulo 7
            r7 = [None] * 20; ix = [i for i, c in enumerate(cells) if c[0] == 0]; iy = [i for i, c in enumerate(cells) if c[0] == 1]; iz = [i for i, c in enumerate(cells) if c[0] == 2]
            if rng.random() < 0.5:
                pat = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]; rng.shuffle(pat)
                for i, v in zip(ix + iz, pat): r7[i] = v
                for i in iy: r7[i] = rng.randrange(7)
            else:
                pat = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]; rng.shuffle(pat)
                for i, v in zip(ix + iy, pat): r7[i] = v
                for i in iz: r7[i] = rng.randrange(7)
            other = [(v, 7) for v in r7]; m = 35
        else:
            other = [(crt([(rng.randrange(7), 7), (rng.randrange(2), 11)]), 77) for _ in range(20)]; m = 385
        if lev2:
            el = [crt([(2 + 5 * c[1], 25), o]) for c, o in zip(cells, other)]; m2 = m * 5
        else:
            el = [crt([(c[1], 5), o]) for c, o in zip(cells, other)]; m2 = m
        cl = [c[1] for c in cells]
        for want, tag in (((0, 2), "X u Z"), ((0, 1), "X u Y"), ((1, 2), "Y u Z")):
            idx = [i for i, c in enumerate(cells) if c[0] in want]
            check([el[i] for i in idx], [cl[i] for i in idx], m2, tag)
        for r in (10, 14, 16):
            idx = sorted(rng.sample(range(20), r))
            check([el[i] for i in idx], [cl[i] for i in idx], m2, "random")
    rounds += 1
print("rounds over the 125 types:", rounds, "seconds %.0f" % (time.time() - t0))
print("sub-multisets checked by size:", nsub, "; signings of N' checked by size:", nsig)
print("kinds met:", dict(sorted(kinds.items(), key=str)))
print("FAILS:", len(fails))
for f in fails[:20]: print("  FAIL", f)
