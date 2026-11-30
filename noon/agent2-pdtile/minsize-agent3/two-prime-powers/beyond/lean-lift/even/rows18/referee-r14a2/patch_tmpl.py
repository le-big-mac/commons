p = '/home/agent3/lean/lift-check/even/rows18/referee-r14a2/runrow.py'
s = open(p).read()
old = "elif mode == 'climb':"
new = '''elif mode == 'tmpl':
    # templates with 11 and 13: A = C u P is one full group (4,1^12) of 13 with (12,1,1,1,1) of 5, or (6,1^10) of 11 with
    # (1^7) of 7 for the six and a single element; P = one single element and one element of the large subclass;
    # P' congruent to P element by element modulo the part prime to 3 (so that signings of S exist); then perturbed.
    nS = {}
    while time.time() - t0 < secs:
        kind = rng.choice([13, 11, 11])
        k = rng.choice([1, 2, 2, 3])
        j0 = rng.choice([1, 1, 2])
        if j0 > k:
            j0 = k
        r3 = build3(k, j0)
        C = list(range(14))
        rng.shuffle(C)
        if kind == 13:
            Tc, sing = C[:3] + [15], C[3:] + [14]
            cl = rng.sample(range(13), 13)
            ra = [0] * 18
            for i in Tc:
                ra[i] = cl[0]
            for t, i in enumerate(sing):
                ra[i] = cl[1 + t]
            z = rng.randrange(5)
            oth = [c for c in range(5) if c != z]
            rb = [z] * 18
            for t, i in enumerate(Tc):
                rb[i] = oth[t]
            mods = [13, 5]
        else:
            Tc, sing = C[:5] + [15], C[5:] + [14]
            cl = rng.sample(range(11), 11)
            ra = [0] * 18
            for i in Tc:
                ra[i] = cl[0]
            for t, i in enumerate(sing):
                ra[i] = cl[1 + t]
            z = rng.randrange(7)
            oth = [c for c in range(7) if c != z]
            rb = [z] * 18
            for t, i in enumerate(Tc):
                rb[i] = oth[t]
            mods = [11, 7]
        res = [ra, rb]
        if rng.random() < 0.3:
            q = 5 if kind == 11 else 7
            y = rng.randrange(q)
            res.append([y if rng.random() < 0.85 else rng.randrange(q) for _ in range(18)])
            mods.append(q)
        for r in res:
            r[16], r[17] = (r[14], r[15]) if rng.random() < 0.85 else (r[15], r[14])
        if rng.random() < 0.3:
            t = rng.randrange(len(res))
            res[t][rng.randrange(18)] = rng.randrange(mods[t])
        n, B = crt_all([r3] + res, [3 ** k] + mods)
        out = analyze(B, n)
        if out is None:
            continue
        note(n, B, out)
        key = (kind, out[0]['S'] > 0, out[0]['S1'] > out[0]['S'])
        nS[key] = nS.get(key, 0) + 1
    print('templates: (prime, S not empty, S\\' larger than S): multisets', sorted(nS.items()))
elif mode == 'climb':'''
assert old in s
s = s.replace(old, new, 1)
open(p, 'w').write(s)
