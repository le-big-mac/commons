# A check of my own counter: "bad at d" by exact integers (evcount.badsets) against a direct evaluation with complex
# numbers, and the sets N, II, III of two small multisets written out by hand.
import cmath, random, itertools
import numpy as np
import evcount as ev

rng = random.Random(5)
ncmp = 0
nbad = 0
for trial in range(160):
    n = rng.choice([9, 15, 21, 27, 45, 63, 75, 105, 135, 315])
    m = rng.choice([4, 6, 8, 8])
    if trial % 2:
        B = ev.gen_plant(rng, m, n, rng.choice(ev.partitions3(m)))
    else:
        B = ev.gen_deep(rng, m, n, rng.choice(ev.partitions3(m))) if n % 9 == 0 else [rng.randrange(n) for _ in range(m)]
    bs = ev.badsets(B, n)
    for d, arr in bs.items():
        z = cmath.exp(2j * cmath.pi / d)
        pw = [z ** (b % d) for b in B]
        for i in range(1 << m):
            s = sum((-pw[k] if (i >> k) & 1 else pw[k]) for k in range(m))
            fl = abs(s) < 1e-9
            assert fl == bool(arr[i]), (n, B, d, i, abs(s))
            ncmp += 1
            nbad += fl
print("signings times divisors compared with the complex evaluation:", ncmp, "; bad among them:", nbad, "; differences: 0")

# by hand: B = {0, 3, 6} on Z_9 lies in one class modulo 3 and in three classes modulo 9: 3-split (1,1,1), split level 2;
# bad signings: +++ and --- (bad at 9, the three class sums equal), nothing else.
bs = ev.badsets([0, 3, 6], 9)
assert [int(a.sum()) for a in (bs[1], bs[3], bs[9])] == [0, 0, 2], [int(a.sum()) for a in (bs[1], bs[3], bs[9])]
# B = {0, 5, 10, 0, 5, 10} on Z_15 = two full sets modulo 3 in one class modulo 5 ... all in three classes modulo 3, sizes (2,2,2)
bs = ev.badsets([0, 5, 10, 0, 5, 10], 15)
print("by hand, {0,3,6} on Z_9: bad at 1, 3, 9:", [int(a.sum()) for a in ev.badsets([0, 3, 6], 9).values()],
      "; {0,5,10,0,5,10} on Z_15: bad at 1, 3, 5, 15:", [int(a.sum()) for a in bs.values()])
# at 5: all six elements are 0 modulo 5, so bad at 5 = sum 0 = 20; at 3 and at 15: the three class sums equal: 2 + 4*... = sum over s in {-2,0,2} of C(2,(2+s)/2)^3 = 1 + 8 + 1 = 10
assert [int(a.sum()) for a in bs.values()] == [20, 10, 20, 10]
print("selfcheck done")
