import re
s = open("chk20.py").read()
old = "        # referee's Lemma Y: bad at p^i t and q^j t (p != q) implies bad at t\n"
new = '''        # referee's E3: the forms of the minimal divisors; E1: the least divisor of the kind 13 has no 11
        for d in M:
            ps = [p for p, _ in factor(d)]; k5 = vp(d, 5); rest = d // 5**k5
            okform = (rest == 1) or (l1 and rest == 7**l1) or (a11 and rest == 11**a11 and k5 >= 1) \\
                or (a11 and l1 and d == 11**a11 * 7**l1) or (c13 and rest == 13**c13 and k5 >= 1) \\
                or (c13 and l1 and d == 13**c13 * 7**l1) or (17 in ps and len(ps) == 2 and k5 >= 1)
            if not okform: bad("E3 (referee): a minimal divisor of another form", idx, d, M)
        if g is not None and g % 13 == 0 and g % 11 == 0: bad("E1 (referee): least divisor of kind 13 with 11", idx, g)
        if len(M) >= 2:
            okk = (g is not None and g in M and max(p for p, _ in factor(g)) in (11, 13) and len(M) == 2)
            if not okk:
                if len(live.get(5, [])) <= 1: bad("E4 (referee): Exc signing not of kind 11/13 with at most one live level of 5", idx, M)
                else: FAIL.append(("NOTE new kind of Exc (two live levels of 5)", idx, M, n, list(A)))
        # referee's Lemma Y2: bad at 5^k t and 5^k' t (k < k') implies bad at t
        for e in Dl:
            k5 = vp(e, 5)
            if k5 >= 1:
                t = e // 5**k5
                if t > 1 and t not in Ds and any(vp(e2, 5) not in (0, k5) and e2 // 5**vp(e2, 5) == t for e2 in Dl): bad("Lemma Y2 fails", idx, e, Dl)
        # referee's Lemma Y: bad at p^i t and q^j t (p != q) implies bad at t
'''
assert old in s; s = s.replace(old, new)
old = "    if exc > 120: bad(\"S3(II): Exc > 120\", exc)\n"
new = old + "    if len(live.get(5, [])) <= 1 and exc > 26: bad(\"E4 (referee): Exc > 26 with at most one live level of 5\", exc)\n"
assert old in s; s = s.replace(old, new)
old = 'print("mode", mode, "seed", seed, ":", "NO FAILURE" if not [f for f in FAIL if not str(f[1]).startswith("NOTE")] else "FAILURES")'
new = 'print("mode", mode, "seed", seed, ":", "NO FAILURE" if not [f for f in FAIL if not (str(f[1]).startswith("NOTE") or str(f[0]).startswith("NOTE"))] else "FAILURES")'
assert old in s; s = s.replace(old, new)
old = '''        gen = {"two5": gen_two5, "blocks": gen_blocks, "h20": gen_h20, "ax": gen_ax}[mode]
        while time.time() - t0 < secs:
            n, A = gen(rnd)
            analyse(A, n, mode)
'''
new = '''        if mode == "climb":
            START = [(5005, [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430]),
                     (5005, NAMED[4][2]), (5005, NAMED[5][2])]
            best = (0, None)
            while time.time() - t0 < secs:
                n, A = rnd.choice(START); A = list(A)
                if rnd.random() < 0.3:
                    n2 = 25025; A = [crt([5 * (b % 5) if rnd.random() < 0.9 else rnd.randrange(25), b % 1001], [25, 1001]) for b in A]; n = n2
                comps = [p**k for p, k in factor(n)]
                cur = analyse(A, n, mode)[1]
                for step in range(60):
                    if time.time() - t0 > secs: break
                    B = list(A)
                    for _ in range(rnd.choice([1, 1, 2])):
                        i = rnd.randrange(20); q = rnd.choice(comps)
                        r = B[rnd.randrange(20)] % q if rnd.random() < 0.6 else rnd.randrange(q)
                        B[i] = crt([r if c == q else B[i] % c for c in comps], comps)
                    e = analyse(B, n, mode)[1]
                    if e >= cur: A, cur = B, e
                    if cur > best[0]: best = (cur, (n, list(A)))
            print("climb: best Exc", best)
        else:
            gen = {"two5": gen_two5, "blocks": gen_blocks, "h20": gen_h20, "ax": gen_ax}[mode]
            while time.time() - t0 < secs:
                n, A = gen(rnd)
                analyse(A, n, mode)
'''
assert old in s; s = s.replace(old, new)
open("chk20.py", "w").write(s)
