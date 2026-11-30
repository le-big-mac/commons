# Second look: Remark R1 and Remark R2 against exact counts (referee's own program; modulus prime to 3, so N' = all bad
# signings outside F_0).  usage: look2_r1.py SEED SECONDS
import sys, time, random
import numpy as np
import exactlib as X

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
HEAVY = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2)]

def crt(r5, r7, m5, m7):
    for b in range(r5, m5 * m7, m5):
        if b % m7 == r7:
            return b

def levels(B, p, n):
    # list of (level i, groups) ; groups: dict class mod p^(i-1) -> sorted sizes of its classes mod p^i
    out = {}
    i = 1
    while n % p ** i == 0:
        g = {}
        for b in B:
            g.setdefault(b % p ** (i - 1), {}).setdefault(b % p ** i, 0)
            g[b % p ** (i - 1)][b % p ** i] += 1
        out[i] = {c: tuple(sorted(d.values(), reverse=True)) for c, d in g.items()}
        i += 1
    return out
def live(lv, p):
    return [i for i, g in lv.items() if any(len(s) == p for s in g.values())]
def one_full_group(lv, p):
    # (level, sizes) if B is one full group that is all of B at some level of p, else None
    for i, g in lv.items():
        if len(g) == 1:
            s = list(g.values())[0]
            if len(s) == p:
                return i, s
    return None

stat = {}
def bump(k, v, B=None, n=None):
    if v > stat.get(k, (-1,))[0]:
        stat[k] = (v, n, B)
count = {'all': 0, 'heavy': 0, 'not heavy': 0, 'N7>762': 0, 'full (14,1^6) at 7': 0, 'full (11,4,1^5) at 7': 0, '2048': 0, '(4,4,4,4,4)': 0, '(12,2,2,2,2)': 0}

def check(B, n, fam):
    m = 20
    s = X.sums(m)
    f0 = s == 0
    l5, l7 = levels(B, 5, n), levels(B, 7, n)
    live5, live7 = live(l5, 5), live(l7, 7)
    bad = np.zeros(1 << m, dtype=bool)
    N5 = np.zeros(1 << m, dtype=bool)
    N7 = np.zeros(1 << m, dtype=bool)
    P5 = np.zeros(1 << m, dtype=bool)
    for d in X.divisors(n):
        if d == 1:
            continue
        bd = X.bad_at(B, d)
        bad |= bd
        a7 = 0
        while d % 7 ** (a7 + 1) == 0:
            a7 += 1
        k5 = 0
        while d % 5 ** (k5 + 1) == 0:
            k5 += 1
        if d == 5 ** k5:
            P5 |= bd
            if k5 in live5:
                N5 |= bd
        if d == 7 ** a7 * 5 ** k5 and a7 >= 1 and a7 in live7 and (k5 == 0 or k5 in live5):
            N7 |= bd
    Np = int((bad & ~f0).sum())
    n5 = int((N5 & ~f0).sum()); n7 = int((N7 & ~f0).sum()); p5 = int((P5 & ~f0).sum())
    g5 = one_full_group(l5, 5)
    g7 = one_full_group(l7, 7)
    heavy = g5 is not None and g5[1] in HEAVY
    count['all'] += 1
    count['heavy' if heavy else 'not heavy'] += 1
    if g7 is not None and g7[1] == (14, 1, 1, 1, 1, 1, 1): count['full (14,1^6) at 7'] += 1
    if g7 is not None and g7[1] == (11, 4, 1, 1, 1, 1, 1): count['full (11,4,1^5) at 7'] += 1
    info = (fam, n, B, 'N\'', Np, 'N5', n5, 'N7', n7, 'P5', p5, g5, g7)
    assert n7 <= 932, ('C20 (7)', info)
    assert (n5 > 1024) == heavy, ('heavy iff N5 > 1024', info)
    if not heavy:
        assert Np <= 1906, ('R1: 1906', info)
        bump('largest N\' not heavy', Np, B, n)
        bump('largest N5 not heavy', n5, B, n)
    if n7 > 762:
        count['N7>762'] += 1
        assert g5 is not None and g5[1] in [(16, 1, 1, 1, 1), (11, 6, 1, 1, 1)], ('R1: structure at 5', info)
        assert n5 == 0 and p5 == 0, ('R1: N5 empty', info)
        assert Np <= 1052, ('R1: 1052', info)
        assert g7 is not None and g7[1] in [(14, 1, 1, 1, 1, 1, 1), (11, 4, 1, 1, 1, 1, 1)], ('R1: structure at 7', info)
        bump('largest N\' with N7 > 762', Np, B, n)
    if g7 is not None and g7[1] in [(14, 1, 1, 1, 1, 1, 1), (11, 4, 1, 1, 1, 1, 1)]:
        bump('largest N7 under %s at 7' % (g7[1][:2],), n7, B, n)
        bump('largest N\' under %s at 7' % (g7[1][:2],), Np, B, n)
        bump('largest P5 outside F_0 under %s at 7' % (g7[1][:2],), p5, B, n)
        if not (g5 is not None and g5[1] in [(16, 1, 1, 1, 1), (11, 6, 1, 1, 1)]):
            bump('largest N7 under %s at 7, B not (16,1^4) or (11,6,1^3) at 5' % (g7[1][:2],), n7, B, n)
    is444 = g5 is not None and g5[1] == (4, 4, 4, 4, 4)
    is7 = g7 is not None and g7[1] == (4, 4, 4, 2, 2, 2, 2)
    if not is444:
        assert Np <= 2048, ('R1 (i): 2048', info)
        assert (Np == 2048) == (g5 is not None and g5[1] == (6, 4, 4, 4, 2) and is7), ('R1 (i): exactly if', info)
        if Np == 2048: count['2048'] += 1
        bump('largest N\' outside (4,4,4,4,4)', Np, B, n)
    else:
        count['(4,4,4,4,4)'] += 1
        assert Np == 2178 or Np <= 2170, ('R1 (ii)', info)
        assert (Np == 2178) == is7, ('N20: 2178 exactly if', info)
        if Np < 2178: bump('largest N\' under (4,4,4,4,4) below 2178', Np, B, n)
    if Np > 1928:
        assert g5 is not None and g5[1] in [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2)], ('R1 (iii)', info)
    if g5 is not None and g5[1] == (12, 2, 2, 2, 2):
        count['(12,2,2,2,2)'] += 1
        assert Np <= 1840, ('R2: 1840', info)
        bump('largest N\' under (12,2,2,2,2)', Np, B, n)
    if heavy:
        bump('largest N\' heavy %s' % (g5[1],), Np, B, n)
    return Np

def fam_7(kind, m5, m7=7):
    # a full group (14,1^6) or (11,4,1^5) at level 1 of 7; residues of 5 by pattern
    r7 = [0] * 14 + [1, 2, 3, 4, 5, 6] if kind == 14 else [0] * 11 + [1] * 4 + [2, 3, 4, 5, 6]
    mode = rng.random()
    lift = (lambda c: c) if m5 == 5 else (lambda c: (rng.choice([0, 1, 2, 3, 4]) if False else 0) + c)
    def res(c):   # class c (0..4) at the chosen level of 5
        if m5 == 5: return c
        return LV[0] + 5 * c if LV[1] == 2 else c + 5 * rng.randrange(5)
    LV = (rng.randrange(5), rng.choice([1, 2]))
    if kind == 14:
        # T u {b0}: (11,1,1,1,1) at 5; the other singles congruent to b0
        cls = [0] * 11 + [1, 2, 3, 4]
        rng.shuffle(cls)
        tcls = cls[:14]
        c0 = cls[14]
        r5c = tcls + [c0] * 6
    else:
        perm = rng.sample(range(5), 5)
        c0 = perm[0]
        r5c = [c0] * 11 + perm[1:] + [c0] * 5
    if mode < 0.3:
        pass
    elif mode < 0.5:
        # other structures of T u {b0} at 5 (N7 at most 762 expected), the other singles congruent to b0 or not
        if kind == 14:
            st = rng.choice([(9, 3, 1, 1, 1), (7, 5, 1, 1, 1), (7, 3, 3, 1, 1), (11, 1, 1, 1, 1), (5, 5, 3, 1, 1), (13, 2), (15,)])
            cls = [c for c, sz in enumerate(st) for _ in range(sz)]
            rng.shuffle(cls)
            c0 = cls[14]
            r5c = cls[:14] + [c0] + [c0 if rng.random() < 0.9 else rng.randrange(5) for _ in range(5)]
        else:
            perm = rng.sample(range(5), 5)
            c0 = perm[0]
            k = rng.choice([11, 10, 9, 8, 7])
            t11 = [c0] * k + [rng.choice(perm[1:3]) for _ in range(11 - k)]
            r5c = t11 + perm[1:] + [c0 if rng.random() < 0.9 else rng.randrange(5) for _ in range(5)]
    elif mode < 0.75:
        for _ in range(rng.choice([1, 1, 2, 3])):
            r5c[rng.randrange(20)] = rng.randrange(5)
    else:
        pal = rng.sample(range(5), rng.choice([1, 2, 3, 5]))
        r5c = [rng.choice(pal) for _ in range(20)]
    if m5 == 5:
        r5 = r5c
    elif LV[1] == 2:
        r5 = [LV[0] + 5 * c for c in r5c]
    else:
        r5 = [c + 5 * rng.randrange(5) for c in r5c]
    if m5 == 5 and rng.random() < 0.25:
        m7 = 49
        r7 = [3 + 7 * c for c in r7]
    return [crt(a, b, m5, m7) for a, b in zip(r5, r7)], m5 * m7

def fam_heavy(m5):
    sizes = list(rng.choice(HEAVY))
    rng.shuffle(sizes)
    pairs5 = [c for c, sz in enumerate(sizes) for _ in range(sz // 2)]
    rng.shuffle(pairs5)
    s7 = rng.choice([(4, 4, 4, 2, 2, 2, 2), (4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2), (4, 4, 2, 2, 2, 2, 4), None])
    if s7 is None:
        pairs7 = [rng.randrange(7) for _ in range(10)]
    else:
        pairs7 = [c for c, sz in enumerate(s7) for _ in range(sz // 2)]
        rng.shuffle(pairs7)
    r5 = [c for c in pairs5 for _ in (0, 1)]
    r7 = [c for c in pairs7 for _ in (0, 1)]
    if m5 == 25:
        # the classes modulo 5 split again modulo 25 at random (pairs kept)
        r5 = [c + 5 * rng.choice([0, 0, 1, 2, 3, 4]) for c in pairs5 for _ in (0, 1)]
        r5 = [r5[2 * (k // 2)] for k in range(20)]
    mode = rng.random()
    if mode < 0.3:      # one or two elements moved: mostly not heavy any more
        for _ in range(rng.choice([1, 2])):
            k = rng.randrange(20)
            if rng.random() < 0.6:
                r5[k] = (r5[k] + rng.randrange(1, 5)) % 5 if m5 == 5 else (r5[k] + rng.randrange(1, 25)) % 25
            else:
                r7[k] = rng.randrange(7)
    return [crt(a, b, m5, 7) for a, b in zip(r5, r7)], m5 * 7

while time.time() - t0 < secs:
    r = rng.random()
    m5 = rng.choice([5, 5, 25])
    if r < 0.3:
        B, n = fam_7(14, m5); fam = 'full (14,1^6) at 7'
    elif r < 0.6:
        B, n = fam_7(11, m5); fam = 'full (11,4,1^5) at 7'
    else:
        B, n = fam_heavy(m5); fam = 'heavy lists and neighbours'
    check(B, n, fam)
print('seed %d: %d multisets of twenty counted exactly in %d seconds on Z_35, Z_175 and Z_245; NO ASSERTION FAILED' % (seed, count['all'], time.time() - t0))
print('   by kind:', count)
for k in sorted(stat):
    print('   %s: %d on Z_%s %s' % (k, stat[k][0], stat[k][1], stat[k][2]))
