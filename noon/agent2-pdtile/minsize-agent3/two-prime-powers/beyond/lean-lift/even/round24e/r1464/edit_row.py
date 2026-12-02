"""one-off edit of test_row24.py: a second kind of random multiset of the row, aligned with the classes at 3 (second form of the program)"""
p = 'test_row24.py'; s = open(p).read()
old = "    kind = rng.random(); keys = sorted(set(res3))\n"
new = '''    if m % 5 == 0 and rng.random() < 0.65:
        # second form: aligned with the classes at 3.  A = X u Z one full group at 5 with a list of T18's Lemma C18 (5), Z a class of four, or inside
        # the largest class, or at random; Y in the class of Z, or Y u Z one full group (2,2,2,2,2), or at random
        sizes = list(rng.choice([(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2), (4, 4, 4, 4, 2), (4, 4, 4, 4, 2)])); rng.shuffle(sizes)
        slots = [c for c, sz in enumerate(sizes) for _ in range(sz)]; zk = rng.random(); zc = None
        if zk < 0.4 and 4 in sizes: zc = [sizes.index(4)] * 4
        elif zk < 0.7 and max(sizes) > 4: zc = [max(range(5), key=lambda t: sizes[t])] * 4
        if zc is not None:
            xc = slots[:]
            for c in zc: xc.remove(c)
            if rng.random() < 0.3: rng.shuffle(xc)
        else:
            rng.shuffle(slots); xc = slots[:14]; zc = slots[14:]
            if rng.random() < 0.7: xc.sort()
        yk = rng.random()
        if yk < 0.5: yc = [zc[0]] * 6
        elif yk < 0.75:
            yc = []
            for c in range(5): yc += [c] * max(0, 2 - zc.count(c))
            if len(yc) != 6: yc = [rng.randrange(5) for _ in range(6)]
        else: yc = [rng.randrange(5) for _ in range(6)]
        r5 = xc + yc + zc; other = m // 5
        if other == 1: rm = r5
        elif other == 7:
            pal = rng.sample(range(7), rng.choice([1, 2, 3])); r7 = [rng.choice(pal) for _ in range(12)]
            rm = [(21 * a + 15 * r7[i // 2]) % 35 for i, a in enumerate(r5)]
        else: rm = [a + 5 * rng.choice([0, 0, 0, 1, 2]) for a in r5]
        return [crt(r, 3 ** K, x, m) for r, x in zip(res3, rm)], n
'''
assert s.count(old) == 1
s = s.replace(old, new + old)
s = s.replace("usage: test_row24.py named", "SECOND FORM (the first is test_row24.first-form.py, which made no run that the text reports): a second kind of random\nmultiset, aligned with the classes at 3, so that S' is not empty.\nusage: test_row24.py named")
open(p, 'w').write(s); print('edited')
