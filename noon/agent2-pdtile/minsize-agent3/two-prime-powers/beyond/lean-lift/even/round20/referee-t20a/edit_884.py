# one-off edit of my own t_884.py: better starts for mode s (preset deals of the classes of 5; mostly Z_105), longer climbs,
# and a mode f: all deals of (4,4,4,4,4) over X, Y, Z on Z_15, |S'| by the formula of the equal slices, checked by exact count
s = open("t_884.py").read()
a = "    m = rng.choice([35, 35, 35, 5, 175, 55, 385])\n"
b = "    m = rng.choice([35, 35, 35, 35, 35, 35, 5, 175, 55, 385])\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "        for _ in range(200):\n            x = [rng.randint(0, 4 - z[c]) for c in range(5)]\n            if sum(x) == 8:\n                break\n"
b = ("        zz = list(z); rng.shuffle(zz); z = tuple(zz)\n"
     "        for _ in range(200):\n            x = [rng.choice([v for v in range(0, 5 - z[c]) if rng.random() < .3 or (v - z[c]) % 2 == 0] or [0]) for c in range(5)]\n"
     "            if sum(x) == 8:\n                break\n")
assert s.count(a) == 1; s = s.replace(a, b)
a = "        while stale < 12 and time.time() - t0 < secs:\n"
b = "        while stale < 25 and time.time() - t0 < secs:\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "t0 = time.time()\nclimbs = 0\nif mode == \"s\":\n"
b = '''t0 = time.time()
climbs = 0
if mode == "f":
    from math import comb
    from itertools import product
    def comps(total, caps):
        if len(caps) == 1:
            if 0 <= total <= caps[0]:
                yield (total,)
            return
        for v in range(min(total, caps[0]) + 1):
            for rest in comps(total - v, caps[1:]):
                yield (v,) + rest
    def ways(r, s):
        return comb(r, (r + s) // 2) if abs(s) <= r and (r + s) % 2 == 0 else 0
    seen, vals = set(), Counter()
    top = []
    for z in comps(4, (4,) * 5):
        for x in comps(8, tuple(4 - v for v in z)):
            y = tuple(4 - a_ - b_ for a_, b_ in zip(x, z))
            key = tuple(sorted(zip(x, y, z)))
            key = min(key, tuple(sorted(zip(y, x, z))))
            if key in seen:
                continue
            seen.add(key)
            tot = 0
            for a_ in range(-8, 9):
                for b_ in range(-8, 9):
                    if (a_, b_) == (0, 0):
                        continue
                    # per class: sum of X minus sum of Y is a_, sum of X minus sum of Z is b_; generating function by total sum
                    poly = {0: 1}
                    for xc, yc, zc in key:
                        cl = Counter()
                        for u in range(-xc, xc + 1):
                            w3 = ways(xc, u) * ways(yc, u - a_) * ways(zc, u - b_)
                            if w3:
                                cl[3 * u - a_ - b_] += w3
                        new = Counter()
                        for t1, c1 in poly.items():
                            for t2, c2 in cl.items():
                                new[t1 + t2] += c1 * c2
                        poly = new
                        if not poly:
                            break
                    tot += sum(c for t, c in poly.items() if t != 0)
            vals[tot] += 1
            top.append((tot, key))
    top.sort(reverse=True)
    print("mode f: all %d deals (up to order of the classes and X <-> Y) of one full group (4,4,4,4,4) of 5 over the classes (8,8,4) on Z_15: |S'| by the formula; values (value: deals):" % len(seen), sorted(vals.items(), reverse=True)[:8])
    for tot, key in top[:3]:
        B = []
        for cls_ in range(3):
            for c, col in enumerate(key):
                B += [crt((cls_, c), (3, 5))] * col[cls_]
        v = pieces(B, 15, 5)
        print("   deal (x, y, z by class):", key, "formula", tot, "exact count of |S'|:", v, flush=True)
        check(v == tot, "formula against exact count", B, 15)
elif mode == "s":
'''
assert s.count(a) == 1; s = s.replace(a, b)
open("t_884.py", "w").write(s)
print("edited")
