s = open('shape_e2.py').read()
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:50]); return s.replace(a, b)
s = rep(s, "    return tri + tri + [lift(x)] * (size - 6)\n",
'''    m = rnd.random()                              # seven (or more): (size-2, 1, 1), (3, 3, 1), or a triple with two pairs
    if m < 0.4: return [lift(x) for _ in range(size - 2)] + [lift(x + d // 3), lift(x + 2 * d // 3)]
    if m < 0.7: return [lift(x) for _ in range(3)] + [lift(x + d // 3) for _ in range(size - 4)] + [lift(x + 2 * d // 3)]
    u = t + 3 * rnd.randrange(L // 3); w = t + 3 * rnd.randrange(L // 3)
    return tri + [u % L, (u + d * rnd.randrange(L // d)) % L] + [w % L, (w + d * rnd.randrange(L // d)) % L] + [lift(x)] * (size - 7)
''')
s = rep(s, '    kind = rnd.choice(["beta", "beta", "OO", "mixed"]); t = rnd.choice([1, 2])\n',
'''    kind = rnd.choice(["beta", "beta", "OO", "mixed"]); t = rnd.choice([1, 2])
    if SEVEN:
        if kind == "beta": top = odd_class(L, t, 7)
        elif kind == "OO": top = odd_class(L, t, 7) + odd_class(L, 3 - t, rnd.choice([3, 3, 5]))
        else: top = odd_class(L, t, 7) + odd_class(L, 3 - t, 2)
        room = 14 - len(top); L3 = L // 3
        inner = [(1 + 3 * rnd.randrange(L3 // 3)) % L3, (2 + 3 * rnd.randrange(L3 // 3)) % L3][: room] if rnd.random() < 0.6 else rand_dec(L3, max(2, room))[: room]
        if len(inner) < room and rnd.random() < 0.5: inner += [(3 * rnd.randrange(L3 // 3)) % L3 for _ in range(rnd.randint(0, room - len(inner)))]
        return top + [3 * b for b in inner]
''')
s = rep(s, 'FAMILY = len(sys.argv) > 3 and sys.argv[3] == "family"\n', 'FAMILY = len(sys.argv) > 3 and sys.argv[3] == "family"\nwhile SEVEN and time.time() - t0 < secs:\n    L = rnd.choice([27, 45, 63, 81, 135, 189, 225, 315]); run(aimed(L), L)\n')
s = rep(s, "seed, secs = int(sys.argv[1]), float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()\n",
        "seed, secs = int(sys.argv[1]), float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()\nSEVEN = len(sys.argv) > 3 and sys.argv[3] == \"seven\"\n")
open('shape_e2.py', 'w').write(s); print("patched")
