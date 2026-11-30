import pairs7, lib18, random
rng = random.Random(3)
for n, L in ((2835, [651, 1215, 1647, 1755, 1784, 2598, 2691, 244, 244, 252, 252]), (2835, [651 - 1, 1215 - 1, 1647 - 1, 1755 - 1, 1784 - 1, 2598 - 1, 2691 - 1, 243, 243 + 405, 251, 251 + 567])):
    L = [x % 3 * 0 + x for x in L]
    print(n, pairs7.count7(L, n, lib18.divisors(n)), lib18.count(pairs7.full(L), n) - 48620)
for _ in range(4):
    n = 945; L = [3 * rng.randrange(315) for _ in range(7)] + [1 + 3 * rng.randrange(315) for _ in range(2)] + [2 + 3 * rng.randrange(315) for _ in range(2)]
    a = pairs7.count7(L, n, lib18.divisors(n)); b = lib18.count(pairs7.full(L), n) - 48620; print(n, a, b); assert a == b
