s = open('test_c.py').read()
old = "    elif k == 2: x = rnd.choice(c); T = [(x + 3 * rnd.randrange(L // 3) * rnd.choice([0, 0, 1])) % L for _ in range(n)]\n    else:\n"
new = "    elif k == 2 or L % 9: x = rnd.choice(c); T = [(x + 3 * rnd.randrange(L // 3) * rnd.choice([0, 0, 1])) % L for _ in range(n)]\n    else:                    # triples x, x + L/3, x + 2L/3 (in the class of x when 9 | L)\n"
assert s.count(old) == 1; s = s.replace(old, new)
old2 = "    return L, T, [3 * x for x in inner(L // 3, rnd.randint(0, 13 - n))]"
new2 = "    assert all(b % 3 == t for b in T)\n" + old2
assert s.count(old2) == 1; s = s.replace(old2, new2)
open('test_c.py', 'w').write(s)
