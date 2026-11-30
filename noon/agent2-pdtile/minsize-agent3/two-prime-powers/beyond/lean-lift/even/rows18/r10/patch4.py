s = open('srch3.py').read()
a = "            if mods[0] == 25: r5 = [x * 5 for x in r5]"
assert s.count(a) == 1
b = """            if rng.random() < 0.6:      # a pair of vectors (k_Z, k_Y) for which the two-sided set of two10.py is not empty
                kz, ky = PAIRS[s][int(rng.integers(len(PAIRS[s])))]; perm = list(range(5)); r5 = []
                for role, vec in ((0, [s[t] - ky[t] - kz[t] for t in range(5)]), (1, ky), (2, kz)):
                    for t in range(5): r5 += [t] * vec[t]
"""
s = s.replace(a, b + a)
a2 = "CLS = [0] * 10 + [1] * 4 + [2] * 4\n"
assert s.count(a2) == 1
s = s.replace(a2, a2 + "import two10\nPAIRS = {s: [(kz, ky) for kz in two10.ks(s) for ky in two10.ks(s) if all(kz[t] + ky[t] <= s[t] for t in range(5)) and (two10.two_sided(s, kz, ky) or 0) > 0] for s in HV}\n")
open('srch3.py', 'w').write(s)
