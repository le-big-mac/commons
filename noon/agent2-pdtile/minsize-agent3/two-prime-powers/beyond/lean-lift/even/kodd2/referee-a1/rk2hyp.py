# Referee: Lemma 3's hypothesis together with A > 0 and k >= 2 (Lemma 2 (iii)): on Z_125, first live level 2 with two
# or three cells (pairs of copies outside the multiples of 5), three copies of one residue in one class 5t (mod 25)
# holding the marked pair, a fan at level 3 in each of the other classes 5t: E* has a value at 125.
import sys, random, time
import rcheck
from rcheck import check, stats, report
rng = random.Random(int(sys.argv[1]))
t0 = time.time()
while time.time() - t0 < float(sys.argv[2]):
    E = []
    x = rng.choice([z for z in range(125) if z % 5])
    E += [x, x]
    rcheck._cache.clear()
    t2 = rng.randrange(1, 5)
    y = 5 * t2 + 25 * rng.randrange(5)
    for t in range(1, 5):
        if t == t2:
            E += [y, y, y]
        else:
            E += [5 * t + 25 * s for s in range(5)]
    check(E, 125, y, y, 'k2hyp')
report('A>0, k>=2 under the hypothesis of Lemma 3, Z_125')
