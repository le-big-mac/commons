import re
s = open('reflib.py').read()
old = s[s.index("    r = len(tails)\n    if m == 1:\n        res = [0] * r"):]
new = '''    r = len(tails)
    if m == 1:
        res = [0] * r
    else:
        mode = int(rng.integers(0, 5))
        if mode == 0:
            res = [int(rng.integers(0, m))] * r
        else:
            if mode == 1:
                q = int(rng.integers(2, 8))
                pal = [int(x) for x in rng.integers(0, m, size=q)]
            elif mode in (2, 4) and m % 5 == 0:
                base = int(rng.integers(0, m))
                pal = [(base + (m // 5) * i) % m for i in range(5)]
                if mode == 4 and m % 25 == 0:
                    pal += [(base + (m // 25) * i) % m for i in range(1, 5)]
            elif m % 7 == 0:
                base = int(rng.integers(0, m))
                pal = [(base + (m // 7) * i) % m for i in range(7)]
            else:
                base = int(rng.integers(0, m))
                pal = [(base + (m // 5) * i) % m for i in range(5)]
            heavy = rng.random() < 0.6
            res = []
            for _ in range(r):
                if heavy and rng.random() < 0.55:
                    res.append(pal[0])
                else:
                    res.append(pal[int(rng.integers(0, len(pal)))])
    return [int(crt(t, K, c, m)) for t, c in zip(tails, res)]
'''
s = s.replace(old, new)
open('reflib.py', 'w').write(s)
t = open('m12_ref.py').read()
t = t.replace("mods = [(3, 1), (4, 1), (5, 1), (3, 5), (4, 5), (5, 5), (3, 7), (4, 7), (2, 35), (3, 35), (3, 25), (2, 49), (2, 175)]",
 "mods = [(3, 1)] * 4 + [(4, 1)] * 4 + [(5, 1)] + [(2, 5)] * 3 + [(3, 5)] * 4 + [(4, 5)] + [(2, 7)] * 3 + [(3, 7)] * 2 + [(2, 35)] * 3 + [(3, 35)] + [(2, 25)]")
t = t.replace("j = int(rng.integers(1, min(K, 3)))  # leave at least one level above the split", "j = int(rng.integers(1, K))  # leave at least one level above the split")
t = t.replace("best = {s: (-1, None) for s in O12}", "best = {s: (-1, None) for s in O12}\nbestII = {s: (-1, None) for s in O12}")
t = t.replace("    if z > best[s][0]:", "    ii = c.n_(c.II & ~c.F0)\n    if ii > bestII[s][0]:\n        bestII[s] = (ii, (n, [int(a) for a in c.A]))\n    if z > best[s][0]:")
t = t.replace("best[s] = (z, (n, list(c.A), c.j, c.n_(c.O)))", "best[s] = (z, (n, [int(a) for a in c.A], c.j, c.n_(c.O)))")
t = t.replace("outside_guess.setdefault(s, []).append((z, n, list(c.A)))", "outside_guess.setdefault(s, []).append((z, n, [int(a) for a in c.A]))")
t = t.replace('''    print(f"   {s}: {count[s]} classes; Lemma M12 (b): {M12[s]}; the largest |Z_>=| met: {z}" + (" (MET)" if z == M12[s] else "") + f" at {w}")''',
 '''    print(f"   {s}: {count[s]} classes; Lemma M12 (b): {M12[s]}; the largest |Z_>=| met: {z}" + (" (MET)" if z == M12[s] else "") + f" at {w}; the largest |II minus F_0| met: {bestII[s][0]} (T12's column II: see its table) at {bestII[s][1]}")''')
open('m12_ref.py', 'w').write(t)
