# one-off edit of jtest.py: a family of doubled multisets; remove an unused line
p = 'jtest.py'
t = open(p).read()
old = "    yield 'random multiset', [rng.randrange(n) for _ in range(m)]\n"
new = old + "    if m % 2 == 0:\n        A = [rng.randrange(n) for _ in range(m // 2)]\n        yield 'random doubled multiset (every element twice)', A + A\n"
assert t.count(old) == 1
t = t.replace(old, new)
old2 = "        w = u * (ppart(n, 3) // 9) if ppart(n, 3) > 9 else u\n"
assert t.count(old2) == 1
t = t.replace(old2, "")
open(p, 'w').write(t)
print('edited')
