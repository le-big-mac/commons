"""Lemma M on twelve elements, from the definition: N' = bad at some divisor of n (n prime to 3), outside sum 0.
usage: t_m12.py EXTRA SEED SECONDS     (modulus 25*49*EXTRA, EXTRA in 1, 11, 13)
Asserted for every multiset (the program stops at the first failure):
  (N12) if N' is not empty, 5 has a live level; |N'| in {0,4,6,8}
  (M1) a signing of N' is bad at 5^(i_1) exactly if it has eleven equal signs (sum +-10)
  (M2) a signing of N' not bad at 5^(i_1) has sum +-2 or +-12
  (M3) at most three signings of N' of sum 2 not bad at 5^(i_1); any two of them differ at exactly two elements
"""
import sys, time, random
import numpy as np
import rf

EXTRA, SEED, SECS = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
n = 25 * 49 * EXTRA
rnd = random.Random(SEED)
mods = [25, 49] + ([EXTRA] if EXTRA > 1 else [])
m = 12
tot = rf.sumarr(m, range(m))
pop = np.array([bin(i).count('1') for i in range(1 << m)])
divs = rf.divisors(n)

def lev(c, p, i):   # residue of c at level i of p: (class mod p^(i-1), digit)
    return (c % p ** (i - 1), (c // p ** (i - 1)) % p)

def first_live(C, p, maxlev):
    for i in range(1, maxlev + 1):
        groups = {}
        for c in C:
            g, dgt = lev(c, p, i)
            groups.setdefault(g, set()).add(dgt)
        if any(len(s) == p for s in groups.values()):
            return i
    return None

def res_at(p, level, cls, deeper=None):
    """a residue mod p^2 whose digit at `level` is cls (for level 1: cls + p*x; for level 2: base + p*cls)"""
    if level == 1:
        return cls + p * (rnd.randrange(p) if deeper is None else deeper)
    return (0 if deeper is None else deeper) + p * cls

def built():
    kind = rnd.choice(['i-a', 'i-b', 'i-c', 'i-d', 'ii-a', 'ii-b', 'iii', 'iv', 'n5-4', 'n5-37', 'n5-10', 'n5-55'])
    l7 = rnd.choice([1, 2]); i5 = rnd.choice([1, 2])
    p7 = list(range(7)); rnd.shuffle(p7)
    p5 = list(range(5)); rnd.shuffle(p5)
    base7 = rnd.randrange(7); base5 = rnd.randrange(5)
    out7 = (base7 + 1 + rnd.randrange(6)) % 7   # another class mod 7 (for level 2)
    out5 = (base5 + 1 + rnd.randrange(4)) % 5
    def r7(t):  # subclass t of the group
        return res_at(7, l7, p7[t], base7 if l7 == 2 else None)
    def r5(t):
        return res_at(5, i5, p5[t], base5 if i5 == 2 else None)
    el = []   # list of (res mod 25, res mod 49)
    if kind in ('i-a', 'i-b', 'i-c', 'i-d'):
        if kind in ('i-c', 'i-d'):
            i5 = 2
        if kind == 'i-a':
            f5 = [0] * 6 + [0, 0, 1, 2, 3, 4]
        elif kind == 'i-b':
            f5 = [0] * 6 + [1, 1, 1, 2, 3, 4]
        for k in range(12):
            t7 = k + 1 if k < 6 else 0
            if kind in ('i-a', 'i-b'):
                a = r5(f5[k])
            elif kind == 'i-c':   # (1,1,1,1,1) with b_0 in it, the pair in another group
                a = (base5 + 5 * p5[0]) if k < 6 else ((base5 + 5 * p5[k - 5]) if k < 10 else out5 + 5 * p5[0])
            else:                 # b_0 in the pair
                a = (out5 + 5 * p5[0]) if k < 6 else ((base5 + 5 * p5[k - 6]) if k < 11 else out5 + 5 * p5[0])
            el.append((a, r7(t7)))
    elif kind in ('ii-a', 'ii-b'):
        f5 = [0] * 5 + [1, 2, 3, 4] + ([0, 0, 0] if kind == 'ii-a' else [0, 1, 1])
        f7 = [2, 3, 4, 5, 6] + [0] * 4 + [1] * 3
        el = [(r5(f5[k]), r7(f7[k])) for k in range(12)]
    elif kind == 'iii':
        l7 = 2
        f5 = [0] * 6 + [1, 2, 3, 4]
        f7 = [1, 2, 3, 4, 5, 6] + [0] * 4
        el = [(r5(f5[k]), base7 + 7 * p7[f7[k]]) for k in range(10)]
        a = r5(rnd.randrange(5)); b = out7 + 7 * rnd.randrange(7)
        el += [(a, b), (a if i5 == 2 else a % 5 + 5 * rnd.randrange(5), b)]
    elif kind == 'iv':
        l7 = 2
        el = [(r5(0), base7 + 7 * p7[k]) for k in range(7)]
        b = out7 + 7 * rnd.randrange(7)
        el += [(r5(k), b) for k in range(5)]
    else:
        if kind == 'n5-4':
            f5 = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
            el5 = [r5(t) for t in f5]
        elif kind == 'n5-37':
            el5 = [base5 + 5 * t for t in (0, 0, 0, 1, 2, 3, 4)] + [out5 + 5 * t for t in range(5)]
        elif kind == 'n5-10':
            el5 = [base5 + 5 * (t // 2) for t in range(10)] + [out5 + 5 * p5[0]] * 2
        else:
            o2 = [x for x in range(5) if x not in (base5, out5)]
            el5 = [base5 + 5 * t for t in range(5)] + [out5 + 5 * t for t in range(5)] + [o2[0] + 5 * p5[0]] * 2
        pool = [rnd.randrange(49) for _ in range(rnd.choice([1, 1, 2, 3]))]
        el = [(a, rnd.choice(pool)) for a in el5]
    # perturb
    u = rnd.random()
    for _ in range(0 if u < .5 else (1 if u < .85 else 2)):
        k = rnd.randrange(12)
        a, b = el[k]
        if rnd.random() < .5:
            a = rnd.choice([a % 5 + 5 * rnd.randrange(5), rnd.randrange(25), el[rnd.randrange(12)][0]])
        else:
            b = rnd.choice([b % 7 + 7 * rnd.randrange(7), rnd.randrange(49), el[rnd.randrange(12)][1]])
        el[k] = (a, b)
    return kind, el

def pools():
    def pool(q, p):
        k = rnd.choice([1, 2, 2, 3, 5, 5, 6, 7, 7, 8])
        if rnd.random() < .5:   # tree-shaped: few classes mod p, several digits above
            cl = [rnd.randrange(p) for _ in range(rnd.choice([1, 1, 2, 3, p]))]
            return [rnd.choice(cl) + p * rnd.randrange(p) for _ in range(k)]
        return [rnd.randrange(q) for _ in range(k)]
    P5, P7 = pool(25, 5), pool(49, 7)
    w5 = [rnd.choice([1, 1, 2, 4]) for _ in P5]; w7 = [rnd.choice([1, 1, 2, 4]) for _ in P7]
    return 'pool', [(rnd.choices(P5, w5)[0], rnd.choices(P7, w7)[0]) for _ in range(12)]

stats = {}
def add(key, v=1):
    stats[key] = stats.get(key, 0) + v
t0 = time.time()
count = 0
worst = 0
while time.time() - t0 < SECS:
    kind, el = built() if rnd.random() < .7 else pools()
    if EXTRA > 1:
        u = rnd.random()
        if u < .5:
            x = [rnd.randrange(EXTRA)] * 12
        elif u < .8:
            pl = [rnd.randrange(EXTRA) for _ in range(rnd.choice([2, 3]))]
            x = [rnd.choice(pl) for _ in range(12)]
        else:
            x = [rnd.randrange(EXTRA) for _ in range(12)]
        U = [rf.crt([a, b, c], mods) for (a, b), c in zip(el, x)]
    else:
        U = [rf.crt([a, b], mods) for (a, b) in el]
    count += 1
    bad = {d: rf.bad_at(U, d) for d in divs}
    Nn = np.zeros(1 << m, bool)
    for d, b in bad.items():
        Nn |= b
    Np = Nn & (tot != 0)
    k = int(Np.sum())
    assert k in (0, 4, 6, 8), ('N12 count', U, n, k)
    if k == 0:
        continue
    i1 = first_live(U, 5, 2)
    assert i1 is not None, ('N12 no live level of 5', U, n)
    b5 = bad[5 ** i1]
    idx = np.flatnonzero(Np)
    s = tot[idx]
    in5 = b5[idx]
    assert (in5 == (abs(s) == 10)).all(), ('M1', U, n, idx, s, in5)
    rest = idx[~in5]
    add('multisets with N\' not empty')
    if in5.any():
        add("with a signing of N' bad at 5^(i_1) (all with eleven equal signs: asserted), |N_5| = %d" % int(in5.sum()))
    if len(rest):
        sr = tot[rest]
        assert all(abs(int(x)) in (2, 12) for x in sr), ('M2', U, n, rest, sr)
        add("with a signing of N' not bad at 5^(i_1) (none with eleven equal signs: asserted)")
        add('   of these, built kind ' + kind)
        if (abs(sr) == 12).any():
            add('   with twelve equal signs among them')
        two = [int(x) for x in rest[sr == 2]]
        assert len(two) <= 2, ('M3 number PLANTED 2 for 3', U, n, two)
        for a in range(len(two)):
            for b in range(a + 1, len(two)):
                assert pop[two[a] ^ two[b]] == 2, ('M3 shape', U, n, two)
        add('   with %d signings of sum 2' % len(two))
        add('   |N_7| = %d' % len(rest))
        # N12: bad at 7^l 5^(i_1) for the live level l of 7
        l7 = first_live(U, 7, 2)
        assert l7 is not None and bad[7 ** l7 * 5 ** i1][rest].all(), ('N_7 divisor', U, n)
        if in5.any():
            add('   N_5 and N_7 both not empty (Lemma N12 says never)')
print('modulus', n, 'seed', SEED, 'seconds', int(time.time() - t0), '; multisets', count, '; no assertion failed')
for key in sorted(stats):
    print('  ', key, ':', stats[key])
