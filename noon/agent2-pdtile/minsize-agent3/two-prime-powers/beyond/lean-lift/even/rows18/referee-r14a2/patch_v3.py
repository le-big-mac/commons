p = '/home/agent3/lean/lift-check/even/rows18/referee-r14a2/runrow.py'
s = open(p).read()
old = "elif mode == 'climb':"
new = '''elif mode == 'v3':
    # second look: moduli with 27 exactly dividing them (and 81 for comparison): climb Bad \\ F_0 from the named
    # multisets taken modulo 945 and from built ones; the largest count by the 3-part of the modulus and by the 3-tree
    best3 = {}
    walk = 0
    starts = [(945, NAMED[2][1]), (945, [b % 945 for b in NAMED[0][1]]), (945, [b % 945 for b in NAMED[3][1]]), (2835, NAMED[0][1])]
    while time.time() - t0 < secs:
        if walk % 3 == 2:
            n, B = build()
            if v3(n) != 3:
                continue
        else:
            n, B = starts[(walk // 3) % len(starts)] if walk % 3 == 0 else starts[rng.randrange(3)]
        walk += 1
        out = analyze(B, n)
        if out is None:
            continue
        cur = -1
        stall = 0
        while stall < 40 and time.time() - t0 < secs:
            if out is not None:
                note(n, B, out)
                r = out[0]
                tree = (r['splitC'], r.get('split10'))
                key = (v3(n), 'tree (14,2,2),(10,2,2),(6,2,2)' if tree == ((10, 2, 2), (6, 2, 2)) else 'another 3-tree')
                best3[key] = max(best3.get(key, 0), r['BAD'])
                if r['BAD'] > cur:
                    cur, keepB, stall = r['BAD'], list(B), 0
                elif r['BAD'] == cur and rng.random() < 0.5:
                    keepB = list(B)
                    stall += 1
                else:
                    stall += 1
            else:
                stall += 1
            B = mutate(n, keepB)
            out = analyze(B, n)
    print('largest Bad \\\\ F_0 met by (exponent of 3 in the modulus, 3-tree):', sorted(best3.items()))
elif mode == 'climb':'''
assert old in s
s = s.replace(old, new, 1)
open(p, 'w').write(s)
