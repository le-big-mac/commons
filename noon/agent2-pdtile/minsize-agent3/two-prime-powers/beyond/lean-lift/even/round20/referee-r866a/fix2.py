p = 't_classes.py'
s = open(p).read()
old = """    k = int(rng.integers(1, 6))
    q = QS[int(rng.integers(4))]
"""
new = """    if rng.random() < 0.3:
        K, n, m, name = built.built(rng)
        bcnt[name] = bcnt.get(name, 0) + 1
        a = chk.check6(K, n) if m == 6 else chk.check8(K, n)
        if a['O']:
            bO[name] = bO.get(name, 0) + 1
            osplit[(m, a['split'])] = osplit.get((m, a['split']), 0) + 1
            if m == 8 and len(set(a['lev'].values())) > 1:
                twolev += 1
        continue
    k = int(rng.integers(1, 6))
    q = QS[int(rng.integers(4))]
"""
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "import exact3 as ex, chk, gen\n"
assert s.count(old2) == 1
s = s.replace(old2, "import exact3 as ex, chk, gen, built\n")
old3 = "twolev = 0\n"
assert s.count(old3) == 1
s = s.replace(old3, "twolev = 0\nbcnt = {}\nbO = {}\n")
old4 = 'print("classes with O nonempty, by (size, 3-split):"'
assert s.count(old4) == 1
s = s.replace(old4, 'print("built classes by shape:", sorted(bcnt.items()))\nprint("built classes with O nonempty:", sorted(bO.items()))\n' + old4)
open(p, 'w').write(s)
print("done")
