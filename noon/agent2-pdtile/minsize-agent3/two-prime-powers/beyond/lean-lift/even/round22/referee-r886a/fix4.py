s = open('reftrip.py').read()
old = """    stats['triples'][tag] += 1
    stats['byE'][E] += 1
"""
new = """    if cnt > 16096:
        # the referee's Proposition R1: both classes of eight (4,2,2) at different split levels,
        # O(K) not empty, at a level above both
        stats['above16096'][tag] += 1
        assert ps[0].split == (4, 2, 2) and ps[1].split == (4, 2, 2), ("R1 fails: 3-splits", [p.elems for p in ps], ps[0].n)
        assert ps[0].j != ps[1].j, ("R1 fails: equal levels", [p.elems for p in ps], ps[0].n)
        assert ps[2].Olevels and ps[2].Olevels[0] > max(ps[0].j, ps[1].j), ("R1 fails: K", [p.elems for p in ps], ps[0].n)
        stats['above_values'][cnt] += 1
    if cnt == 16096:
        stats['at16096'][tag] += 1
    stats['triples'][tag] += 1
    stats['byE'][E] += 1
"""
assert s.count(old) == 1
s = s.replace(old, new)
old = """argE={}, metG=Counter())"""
new = """argE={}, metG=Counter(),
                above16096=Counter(), above_values=Counter(), at16096=Counter())"""
assert s.count(old) == 1
s = s.replace(old, new)
old = """    print("triples whose count equals the largest G of their levels:", dict(stats['metG']))
"""
new = """    print("triples whose count equals the largest G of their levels:", dict(stats['metG']))
    print("triples with more than 16096 (Proposition R1 asserted for each):", dict(stats['above16096']),
          " their counts:", dict(sorted(stats['above_values'].items())), " with exactly 16096:", dict(stats['at16096']))
"""
assert s.count(old) == 1
s = s.replace(old, new)
# a generator mode near the extremal shape for the triples test
old = """            ps = [profile(gen_class(m, k, qs, rng), n) for m in (8, 8, 6)]
"""
new = """            if k >= 3 and rng.random() < 0.3:
                # near the extremal shape: three classes of pairs at three different levels, in a random order,
                # the pairs given residues modulo the other primes, and up to two elements moved
                mult = n // 3 ** k
                lev = rng.sample(range(1, k + 1), 3)
                cl = []
                for base, lv in zip(([0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 1, 1, 2, 2]), lev):
                    el = [(mult * x * 3 ** (lv - 1)) % n for x in base]
                    if rng.random() < 0.5:
                        mp = {x: (x + 3 ** k * rng.randrange(mult)) % n for x in set(el)}
                        el = [mp[x] for x in el]
                    if rng.random() < 0.5:
                        i = rng.randrange(len(el))
                        el[i] = (el[i] + rng.choice([n // 3, n // 9, n // 27, 3 ** k, rng.randrange(n)])) % n
                    if rng.random() < 0.2:
                        el[rng.randrange(len(el))] = rng.randrange(n)
                    cl.append(el)
                ps = [profile(c, n) for c in cl]
            else:
                ps = [profile(gen_class(m, k, qs, rng), n) for m in (8, 8, 6)]
"""
assert s.count(old) == 1
s = s.replace(old, new)
open('reftrip.py', 'w').write(s)
print("reftrip patched (R1 asserted; near-extremal family added)")
