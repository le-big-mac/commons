u = open('u18.py').read()
old = "    elif MODE == 'e15': n = rng.choice(MODS15); A = build(n) if rng.random() < 0.5 else build15(n)"
new = """    elif MODE == 'e15': n = rng.choice(MODS15); A = build(n) if rng.random() < 0.5 else build15(n)
    elif MODE == 'e15plan':
        t = planned(rng.choice([[(11, 7)], [(11, 7)], [(13, 7)], [(13, 7)], [(17, 7)], [(19, 7)], [(7,)], [(13, 11)], [(11, 7), (13,)], [(13, 7), (11,)], [(7,), (11, 13)], [(11, 13), (7,)]]))
        if t is None: continue
        n, A = t"""
assert u.count(old) == 1; u = u.replace(old, new)
old = "def planned():"
new = "def planned(force=None):"
assert u.count(old) == 1; u = u.replace(old, new)
old = "    idx = list(range(M)); t = rng.choice([2, 4, 6, 6, 8, 10, 12, 14, 16, 18, 6, 18, 4, 8]) "
new = "    idx = list(range(M)); t = rng.choice([2, 4, 6, 6, 8, 10, 12, 14, 16, 18, 6, 18, 4, 8] + ([20, 20, 14, 4, 18, 6] if M == 20 else []))"
assert u.count(old) == 1; u = u.replace(old, new)
old = "    res = {}\n    for pl in plans:"
new = "    if force is not None: plans = force\n    res = {}\n    for pl in plans:"
assert u.count(old) == 1; u = u.replace(old, new)
u = u.replace("    if MODE == 'e15':\n        assert all(d % 5 for d in divs)", "    if MODE in ('e15', 'e15plan'):\n        assert all(d % 5 for d in divs)")
u = u.replace("if MODE == 'e15':\n    print('seed %d mode e15:", "if MODE in ('e15', 'e15plan'):\n    print('seed %d mode e15 (builder " + "%s" + "):")
u = u.replace("% (seed, cnt, M, time.time() - t0, 128 if M == 20 else 32))", "% (seed, MODE, cnt, M, time.time() - t0, 128 if M == 20 else 32))")
u = u.replace("    if M == 18 and MODE != 'e15':", "    if M == 18 and MODE not in ('e15', 'e15plan'):")
u = u.replace("        if npr >= (112 if M == 20 else 30): bigs", "        if MODE == 'e15plan' and npr: e15kinds[(tuple(sorted(describe(A, n).items())), npr)] += 1\n        if npr >= (112 if M == 20 else 30): bigs")
u = u.replace("    print('primes of the bad divisors with the absolute sum (half counts): %s' % sorted(sums20.items()))", "    print('primes of the bad divisors with the absolute sum (half counts): %s' % sorted(sums20.items()))\n    if MODE == 'e15plan': print('structures met with their numbers (classes at each prime; number; multisets): %s' % sorted(e15kinds.items(), key=lambda kv: -kv[1])[:40])")
u = u.replace("nE = 0; nI = 0;", "e15kinds = Counter()\nnE = 0; nI = 0;")
assert "e15kinds = Counter()" in u and "MODE in ('e15', 'e15plan'):\n    print" in u and "builder %s" in u
open('u18.py', 'w').write(u)
