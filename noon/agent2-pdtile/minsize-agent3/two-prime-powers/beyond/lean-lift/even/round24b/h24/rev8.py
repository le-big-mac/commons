"""H24, after the reports: one more built multiset in after1.py (case C without a live level of 5 below i, with 3736)."""
s = open('after1.py').read()
a = "print('%d multisets counted; every expected value asserted' % COUNT[0])\n"
b = '''# mine: case C without a live level below i: (7,1^4)+(1^5) with classes (4,2,2) in three groups at level 3 of 5 (three groups in one class
# modulo 5, two in another), one full group (4,4,4,4,4,2,2) at 7 and one full group (4,2^10) at 11, on Z_9625
import random
rng = random.Random(5)
groups = [((7, 1, 1, 1, 1), 0 + 5 * 0), ((1, 1, 1, 1, 1), 0 + 5 * 1), ((4,), 0 + 5 * 2), ((2,), 1 + 5 * 0), ((2,), 1 + 5 * 1)]
r5 = []
for sizes, pre in groups:
    for dg, size in enumerate(sizes): r5 += [pre + 25 * dg] * size
r7 = [c for c, size in enumerate([4, 4, 4, 4, 4, 2, 2]) for _ in range(size)]; rng.shuffle(r7)
r11 = [c for c, size in enumerate([4] + [2] * 10) for _ in range(size)]; rng.shuffle(r11)
B = [next(t for t in range(x, 9625, 125) if t % 7 == y and t % 11 == z) for x, y, z in zip(r5, r7, r11)]
show('mine: case C without a live level below i', B, 9625, 3736, case='C', below=0, A=2056)
print('%d multisets counted; every expected value asserted' % COUNT[0])
'''
assert s.count(a) == 1; s = s.replace(a, b)
open('after1.py', 'w').write(s)
print('rev8 made')
