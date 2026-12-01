src = open("fc.py").read()
new_fn = r'''
def build25():
    """a second level of 5 inside the classes: P and P' each over the same two classes of at least six elements,
    elementwise congruent modulo 25 (and modulo 7), so that A and A' have two hosting classes ((1^5) or (3,1^4))"""
    s = list(rng.choice([(6,6,4,4,2), (6,6,6,2,2), (8,6,4,2,2), (8,8,2,2,2)]))
    order = list(range(5)); rng.shuffle(order)
    s = [s[o] for o in order]
    bigs = [t for t in range(5) if s[t] >= 6]
    a, b = rng.sample(bigs, 2)
    cl = [a, b, a, b]
    r25 = []; who = []
    for t in range(5):
        if t in (a, b):
            if s[t] == 6: ys = [0, 1, 2, 3]
            else: ys = rng.choice([[0, 0, 0, 1, 2, 3], [0, 1, 2, 3, 3, 3], [0, 0, 1, 1, 2, 3]])
        else:
            y0 = rng.randrange(5); ys = [y0] * s[t]
            if rng.random() < 0.2: ys = [rng.randrange(5) for _ in range(s[t])]
        r25 += [t + 5 * y for y in ys]
    r25 += [a + 20, b + 20, a + 20, b + 20]
    mode7 = rng.choice(["same", "list", "rand"])
    if mode7 == "same":
        x = rng.randrange(7); r7 = [x] * 22
    elif mode7 == "list":
        ls7 = [4, 4, 4, 2, 2, 2]; r7c = []
        for t, sz in enumerate(ls7): r7c += [t] * sz
        rng.shuffle(r7c)
        r7 = r7c + [6, 6, 6, 6]
    else:
        r7 = [rng.randrange(7) for _ in range(18)]
        x1, x2 = rng.randrange(7), rng.randrange(7)
        r7 += [x1, x2, x1, x2]
    r3 = [0] * 18 + [1, 1, 2, 2]
    n = 525
    B = [crt([r3[j], r25[j], r7[j]], [3, 25, 7]) for j in range(22)]
    return n, B, tuple(s), "III", cl, "h25-" + mode7
'''
src = src.replace("def count20(A, n):", new_fn + "\ndef count20(A, n):")
src = src.replace("    bb = build()\n", "    bb = build25() if rng.random() < 0.22 else build()\n")
src = src.replace('    cnt("multisets"); cnt("multisets, case " + case); cnt("multisets on Z_%d" % n)\n', '    cnt("multisets"); cnt("multisets, case " + case); cnt("multisets on Z_%d" % n)\n    if mode7.startswith("h25"): cnt("multisets with a second level of 5 (P, P\' over the same two classes)")\n')
open("fc.py", "w").write(src)
