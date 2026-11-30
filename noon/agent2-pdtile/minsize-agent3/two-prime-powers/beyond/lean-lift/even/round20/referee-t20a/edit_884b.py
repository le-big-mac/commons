# one-off edit of my own t_884.py: mode d = the deal of (4,4,4,4,4) with |S'| = 72 at 15 kept fixed,
# climbs over the residues modulo a second prime q (7, 11 or 13) for |S'| (which can only add to the 72)
s = open("t_884.py").read()
a = 'elif mode == "s":\n'
b = '''elif mode == "d":
    ends = Counter()
    key = ((0, 2, 2), (2, 0, 2), (2, 2, 0), (2, 2, 0), (2, 2, 0))
    r3, r5 = [], []
    for cls_ in range(3):
        for c, col in enumerate(key):
            r3 += [cls_] * col[cls_]; r5 += [c] * col[cls_]
    while time.time() - t0 < secs:
        q = rng.choice([7, 7, 7, 11, 13]) if seed % 2 else 7
        mods = [3, 5, q]
        k = rng.random()
        if k < .35:
            rq = [rng.choice([0, 0, 0, 1, 2]) for _ in range(20)]
        elif k < .7:
            rq = [rng.randrange(q) for _ in range(20)]
        else:
            rq = [j % q for j in range(20)]; rng.shuffle(rq)
        B = [crt((r3[j], r5[j], rq[j]), mods) for j in range(20)]
        n, m = 15 * q, 5 * q
        v = pieces(B, n, m)
        stale = 0
        while stale < 40 and time.time() - t0 < secs:
            C = list(B)
            for _ in range(rng.choice([1, 1, 2])):
                j = rng.randrange(20)
                C[j] = crt((r3[j], r5[j], rng.choice([rng.randrange(q), C[rng.randrange(20)] % q])), mods)
            w = pieces(C, n, m)
            if w >= v:
                stale = 0 if w > v else stale + 1
                B, v = C, w
            else:
                stale += 1
        climbs += 1
        ends[v] += 1
    print("mode d seed %d: %d climbs from the deal with 72 at 15, %d multisets counted in %.0f seconds; failures: %d" % (seed, climbs, stats["multisets"], time.time() - t0, len(fails)))
    print("   ends of the climbs for |S'| (value: number), the eight largest:", sorted(ends.items(), reverse=True)[:8])
elif mode == "s":
'''
assert s.count(a) == 1; s = s.replace(a, b)
open("t_884.py", "w").write(s)
print("edited")
