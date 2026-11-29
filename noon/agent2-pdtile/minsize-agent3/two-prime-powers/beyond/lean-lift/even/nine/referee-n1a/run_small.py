# Referee: Lemma 5 (six elements on powers of 3) and Lemma 4 for m = 7, 13 (the text tested 9 and 11 only).
# usage: run_small.py seconds seed
import sys, time, random, itertools
import numpy as np
from ref_eng import *

budget = float(sys.argv[1])
rng = random.Random(int(sys.argv[2]))
t0 = time.time()

# Lemma 5
fails = 0
for n, mode in ((9, 'all'), (27, 'all'), (81, 'rand'), (243, 'rand')):
    c = Ctx(n, 6)
    a = vp(n, 3)
    cnt = 0
    withX = 0
    if mode == 'all':
        it = ([0] + list(t) for t in itertools.combinations_with_replacement(range(n), 5))
    else:
        def gen():
            tt = time.time()
            while time.time() - tt < budget / 8:
                r = rand_tree(list(range(6)), 3, a, rng, stay=rng.choice([0.1, 0.4]), heavy=rng.choice([0.2, 0.6]))
                yield [r[t] for t in range(6)]
        it = gen()
    for B in it:
        flag = c.badmat(B)
        X = np.zeros(c.H, bool)
        for j in range(1, a + 1):
            X |= flag[:, c.dix[3 ** j]]
        X &= ~flag[:, c.dix[1]]
        cnt += 1
        if X.any():
            withX += 1
            if X[1:].any():      # row 0 is the signing with six equal signs
                fails += 1
                print('LEMMA 5 FAILS', n, B)
    print('Lemma 5 on Z_%d (%s): multisets %d, with X nonempty %d' % (n, mode, cnt, withX))
print('Lemma 5 failures:', fails)

# Lemma 4 for other odd m
for m in (7, 13):
    mods = [15, 45, 135, 75, 225, 105, 315]
    st = {'n': 0, 'fail': 0, 'near': 0, 'nearL_ne_bad5': 0}
    tm = time.time()
    while time.time() - tm < budget / 4:
        n = rng.choice(mods)
        c = Ctx(n, m) if (n, m) not in globals().setdefault('_c', {}) else _c[(n, m)]
        _c[(n, m)] = c
        u = crt_units(n)
        f = factor(n)
        i3 = list(range(m))
        rng.shuffle(i3)
        i5 = list(range(m))
        rng.shuffle(i5)
        near = rng.random() < 0.3
        comps = {}
        if near:   # near miss: the 3-split (m-3,2,1) or (m-2,2)
            three = [i3[:m - 3], i3[m - 3:m - 1], i3[m - 1:]] if rng.random() < 0.5 else [i3[:m - 2], i3[m - 2:]]
        else:
            three = [i3[:m - 2], i3[m - 2:m - 1], i3[m - 1:]]
        comps[3] = pattern_tree(three, 3, f[3], rng.randint(1, f[3]), rng)
        i5lev = rng.randint(1, f[5])
        comps[5] = pattern_tree([i5[:m - 4]] + [[t] for t in i5[m - 4:]], 5, f[5], i5lev, rng)
        if 7 in f:
            comps[7] = rand_tree(list(range(m)), 7, f[7], rng)
        B = combine(n, comps, u)
        flag = c.badmat(B)
        S, H = c.S, c.H
        L = np.zeros(H, bool)
        for d in c.Ldivs[(5, i5lev)]:
            L |= flag[:, c.dix[d]]
        T = i5[:m - 4]
        sing = i5[m - 4:]
        v = S[:, sing[0]]
        ev = (S[:, T].sum(axis=1) == v)
        for t in sing[1:]:
            ev &= (S[:, t] == v)
        bad5 = flag[:, c.dix[5 ** i5lev]]
        assert (bad5 == ev).all()
        if near:
            st['near'] += 1
            st['nearL_ne_bad5'] += int(not (L == ev).all())
        else:
            st['n'] += 1
            if not (L == ev).all() or Fr(int(ev.sum()), H) != psum(m - 4, 1) / 8:
                st['fail'] += 1
                print('LEMMA 4 FAILS', m, n, B)
    print('Lemma 4, m = %d: multisets with the two patterns %d, failures %d; near misses at 3: %d, of which L_(5,i) larger than "bad at 5^i": %d'
          % (m, st['n'], st['fail'], st['near'], st['nearL_ne_bad5']))
print('seconds %.0f' % (time.time() - t0))
