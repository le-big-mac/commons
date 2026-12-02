"""R20b: Lemma S24 and the frame on built multisets: B one full group (6,6,4,4,4) modulo 5, first split (20,2,2) at level 1,
every placement of the two pairs modulo 5, residues modulo 7 (and 25, 11) laid in several ways; every clause of
frame24.analyse and struct24.check ASSERTED on every multiset, over all 2^24 signings.
usage: t_s24.py MODULUS SEED SECONDS"""
import sys, time, random
import cnt24b as c, frame24, struct24, after24

n = int(sys.argv[1]); seed = int(sys.argv[2]); limit = float(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
f = c.factor(n); q3 = 3 ** f[3]; q5 = 5 ** f[5]; q7 = 7 ** f.get(7, 0); q11 = 11 ** f.get(11, 0)
PL = {  # classes modulo 5 of p1, p2, q, q'; the sizes are 6, 6, 4, 4, 4 for the classes 0, 1, 2, 3, 4
 'alpha': (4, 4, 4, 4), 'beta': (0, 0, 0, 0), "beta'": (0, 0, 2, 2), 'gamma66': (0, 0, 1, 1), 'gamma44': (2, 2, 3, 3),
 'delta1a': (0, 1, 2, 2), 'delta1b': (0, 2, 1, 3), 'delta1c': (0, 2, 0, 3), 'delta1d': (2, 3, 2, 4),
 'delta2-66': (0, 1, 0, 1), 'delta2-64': (0, 2, 0, 2), 'delta2-44': (2, 3, 2, 3)}
def build(pl, m7, m25, m3, special=''):
    cls5 = list(PL[pl]); left = {0: 6, 1: 6, 2: 4, 3: 4, 4: 4}
    for v in cls5: left[v] -= 1
    c5 = [v for v in left for _ in range(left[v])]; rng.shuffle(c5); r5 = c5 + cls5       # C first, then p1, p2, q, q'
    base5 = list(r5)
    # second digit of 5
    if q5 > 5:
        d2 = [rng.randrange(q5 // 5) for _ in range(24)]
        if m25 == 'full':                                    # each class modulo 5 gets the digits 0, 1, 2, 3, 4, ... in a random order
            for v in range(5):
                idx = [i for i in range(24) if r5[i] == v]; rng.shuffle(idx)
                for k, i in enumerate(idx): d2[i] = k % 5 if k < 5 else rng.randrange(5)
        if special == 'host':
            for v, pi, qi in ((0, 20, 22), (1, 21, 23)):
                idx = [i for i in range(20) if base5[i] == v] + [pi]; perm = [0, 1, 2, 3, 4]; rng.shuffle(perm)
                for i, r in zip(idx, perm): d2[i] = r
                d2[qi] = d2[pi]
            for v in (2, 3, 4):
                idx = [i for i in range(20) if base5[i] == v]; rng.shuffle(idx); x, y = rng.randrange(5), rng.randrange(5)
                for i, r in zip(idx, [x, x, y, y]): d2[i] = r
        r5 = [r + 5 * d for r, d in zip(r5, d2)]
    # modulo 7
    if q7 > 1:
        if m7 == 'rand': r7 = [rng.randrange(7) for _ in range(24)]
        else:
            lst = [4, 4, 4, 4, 4, 2, 2]; rng.shuffle(lst); slots = [v for v in range(7) for _ in range(lst[v])]
            fours = [v for v in range(7) if lst[v] == 4]; rng.shuffle(fours)
            if m7 == 'rec-same': pr = [fours[0]] * 4
            elif m7 == 'rec-diff': pr = [fours[0]] * 2 + [fours[1]] * 2
            else: pr = [fours[0], fours[1], fours[0], fours[1]]                               # rec-split: both pairs over the same two classes
            for v in pr: slots.remove(v)
            rng.shuffle(slots); r7 = slots + pr
        r7 = [r + 7 * rng.randrange(q7 // 7) for r in r7]
    else: r7 = [0] * 24
    if special == 'li':
        for v, pi, qi in ((0, 20, 22), (1, 21, 23)):
            idx = [i for i in range(20) if base5[i] == v] + [pi]; perm = [0, 1, 2, 3, 4]; rng.shuffle(perm)
            for i, r in zip(idx, perm): r7[i] = r
            r7[qi] = r7[pi]
        for v in (2, 3, 4):
            idx = [i for i in range(20) if base5[i] == v]; rr = rng.randrange(7); vals = [5, 6, rr, rr]; rng.shuffle(vals)
            for i, r in zip(idx, vals): r7[i] = r
    if special == 'host':
        r7[22] = r7[20]; r7[23] = r7[21]
    if q11 > 1:
        lst = [4] + [2] * 10; rng.shuffle(lst); slots = [v for v in range(11) for _ in range(lst[v])]
        four = lst.index(4); pr = [four] * 4 if m7 != 'rand' else [rng.randrange(11) for _ in range(4)]
        if m7 != 'rand':
            for v in pr: slots.remove(v)
            rng.shuffle(slots); r11 = slots + pr
        else: r11 = [rng.randrange(11) for _ in range(24)]
    else: r11 = [0] * 24
    # modulo the power of 3: C = 0, P = 1, P' = 2 modulo 3; a random tree above
    r3 = [3 * rng.randrange(q3 // 3) for _ in range(20)]
    if m3 == 'pairs':                                       # C made of ten pairs for the tree of 3 (not for the other primes)
        base = [3 * rng.randrange(q3 // 3) for _ in range(10)]; r3 = base + base; rng.shuffle(r3)
    p = 1 + 3 * rng.randrange(q3 // 3); q = 2 + 3 * rng.randrange(q3 // 3)
    r3 += [p, p if rng.random() < 0.8 else 1 + 3 * rng.randrange(q3 // 3), q, q if rng.random() < 0.8 else 2 + 3 * rng.randrange(q3 // 3)]
    mods = [q3, q5] + ([q7] if q7 > 1 else []) + ([q11] if q11 > 1 else [])
    return [c.crt([r3[i], r5[i]] + ([r7[i]] if q7 > 1 else []) + ([r11[i]] if q11 > 1 else []), mods) for i in range(24)]

k = 0; mx = {}
while time.time() - t0 < limit:
    for pl in PL:
        if time.time() - t0 > limit: break
        m7 = rng.choice(['rand', 'rec-same', 'rec-same', 'rec-diff', 'rec-split']); m25 = rng.choice(['rand', 'full', 'full']); m3 = rng.choice(['rand', 'pairs'])
        special = ''
        if pl == 'delta2-66': special = rng.choice(['', 'li', 'host'] if q5 > 5 else ['', 'li'])
        B = build(pl, m7, m25, m3, special)
        res = frame24.analyse(B, n, 1); out = struct24.check(res); after24.check2(res, out); k += 1
        print('%s/%s/%s/%s%s %s' % (pl, m7, m25, m3, '/' + special if special else '', struct24.line(res, out)), flush=True)
        key = out['pl']
        m = mx.setdefault(key, dict(S=0, S1=0, out=0, cnt=0, tw=0, XW=0, NnotE=0))
        m['S'] = max(m['S'], res['S']); m['S1'] = max(m['S1'], out['inf']['A']['S1'], out['inf']['A2']['S1']); m['out'] = max(m['out'], res['out_F0']); m['cnt'] += 1
        m['tw'] = max(m['tw'], res['eta_twice_A'], res['eta_twice_A2']); m['XW'] = max(m['XW'], res['XW']); m['NnotE'] = max(m['NnotE'], out['inf']['A']['NnotE'], out['inf']['A2']['NnotE'])
for key in sorted(mx):
    m = mx[key]
    print('SUMMARY Z_%d seed %d %s: %d multisets; largest |S| %d; largest number of signings of S with eta in Pure %d; largest number of eta taken twice %d; largest |N\'(A) minus E(A)| %d; largest X_W %d; largest Bad minus F_0 %d' % (n, seed, key, m['cnt'], m['S'], m['S1'], m['tw'], m['NnotE'], m['XW'], m['out']))
print('ALL ASSERTIONS HELD on %d multisets; %.0f s' % (k, time.time() - t0))
