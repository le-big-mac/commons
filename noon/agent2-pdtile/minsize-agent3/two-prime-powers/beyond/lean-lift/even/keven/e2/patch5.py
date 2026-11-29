s = open('test_e2.py').read()
old = 'print(kind, "seed", seed, ":", n, "cases,", fails, "failures,", round(time.time() - t0), "s")\n'
new = '''elif kind == "T4":    # Lemma 7: K_other <= 0.687022
    best = Fr(0)
    def family():
        L = rnd.choice([3, 15, 105, 105, 315, 21, 45, 63, 35, 9]); M = L
        while M % 3 == 0: M //= 3
        D = []
        if L % 3 == 0:
            for t in (1, 2):
                for _ in range(rnd.choice([1, 1, 1, 1, 3, 2, 0])):
                    x = [y for y in range(L) if y % 3 == t and (y % M == 0 or rnd.random() < 0.02)]; D.append(rnd.choice(x))
        for p in (5, 7):
            if M % p == 0 and rnd.random() < 0.85:
                for j in range(1, p):
                    if rnd.random() < 0.95:
                        x = [y for y in range(L) if y % 3 == 0 and y % p == j and y % (M // p) == 0] if L % 3 == 0 else [y for y in range(L) if y % p == j and y % (M // p) == 0]
                        D += [rnd.choice(x)] * rnd.choice([1, 1, 1, 1, 1, 3, 2])
        return D[:14], L
    while time.time() - t0 < secs:
        if rnd.random() < 0.5: L = rnd.choice(MODS + [3, 15, 21, 105]); C = rand_dec(L, 11 if L < 400 else 10)
        else: C, L = family()
        if not C: continue
        Ko = K_other(C, L); n += 1; bump("with K_other > 0", int(Ko > 0)); bump("with K_other > 1/2", int(Ko > Fr(1, 2)))
        if Ko > best: best = Ko; print("T4 best", Ko, float(Ko), L, sorted(C), flush=True)
        if Ko > Fr(687022, 10**6): fails += 1; print("FAIL T4", L, C, Ko)
    print("largest K_other met:", best, float(best))
print(kind, "seed", seed, ":", n, "cases,", fails, "failures,", round(time.time() - t0), "s")
'''
assert s.count(old) == 1; open('test_e2.py', 'w').write(s.replace(old, new)); print("patched")
