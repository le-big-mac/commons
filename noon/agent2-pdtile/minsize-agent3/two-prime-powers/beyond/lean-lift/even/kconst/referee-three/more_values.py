"""Referee: the remaining exact values quoted in section 6 of the text (best decorations of its searches, the families
it mentions), recomputed with kk.K; and Proposition C in its wider reading (each top class on ONE residue, any residue)."""
import random
from fractions import Fraction as F
from math import comb
from kk import K
def mult(spec):
    D = []
    for t in spec.split(','):
        b, _, k = t.partition('^'); D += [int(b)] * (int(k) if k else 1)
    return D
cases = [
 ("hillA Z_45", 45, "11^2,12^4,16^2,18^4,24^4", F(38273, 32768)),
 ("hillA Z_105", 105, "27^1,48^4,87^3,89^4,94^4,96^4", F(598557, 524288)),
 ("hillA Z_315", 315, "4^2,48^4,81^2,89^2,117^4,231^2,285^2", F(38273, 32768)),
 ("hillB Z_27", 27, "1^2,3^2,5^2,6^2,9^4,18^4", F(2385, 2048)),
 ("hillB Z_135", 135, "6^2,9^2,23^2,30^2,43^2,72^4", F(601, 512)),
 ("slothill v25 Z_14175", 14175, "975^2,4455^2,5104^2,5346^2,5373^2,7263^2,7377^2,9479^2,11196^2,11997^2", F(38549, 32768)),
 ("slothill random Z_14175", 14175, "1460^2,2755^2,3726^4,4455^4,4542^2,6579^2,7560^2,9315^2,10620^2,11667^2,14148^2", F(9866353, 8388608)),
 ("fam c4-4", 405, "84^2,162^4,164^2,171^2,216^2,243^4,244^2,249^2,261^2,351^2", F(19223, 16384)),
 ("fam c5-4", 405, "6^2,9^2,99^2,162^4,164^2,216^2,243^4,244^2,246^2,351^2", F(615089, 524288)),
 ("fam c1-5", 1215, "6^2,18^2,27^2,244^2,246^2,297^2,405^2,738^2,810^2,974^2", F(38545, 32768)),
 ("fam w7-5", 8505, "738^2,810^2,974^2,2676^2,2727^2,3672^2,5104^2,6075^4,6093^2,6480^2,7296^2", F(9872641, 8388608)),
]
for name, L, spec, claim in cases:
    s, o, per = K(L, mult(spec))
    print(f"{name}: Z_{L} r={len(mult(spec))}: K_same = {s} = {float(s):.6f}, claimed {claim}: {'AGREES' if s == claim else 'DIFFERS'}; "
          + "; ".join(f"{d}:{a}" for d, (a, b) in per.items() if d > 1), flush=True)
# Proposition C, wider reading: the top class t of layer j is n copies of ONE residue x = t p^(j-1) mod p^j (x arbitrary beyond that)
def Pn(n, w): return F(comb(n, (n + w) // 2), 2 ** n) if (n + w) % 2 == 0 and abs(w) <= n else F(0)
rng = random.Random(7); n = 0; bad = 0
for _ in range(600):
    p, kmax, nmax = rng.choice([(3, 4, 4), (5, 2, 3), (3, 3, 6)]); k = rng.randrange(1, kmax + 1); q = p ** k
    sizes = [[2 * rng.randrange(0, nmax // 2 + 1) if rng.random() < 0.6 else rng.randrange(0, nmax + 1) for _ in range(p - 1)] for _ in range(k)]
    st = 1
    for row in sizes:
        for m in row: st *= m + 1
    if st > 1_000_000: continue
    D = []
    for j, row in enumerate(sizes):
        for t, m in zip(range(1, p), row):
            x = (t * p ** j + p ** (j + 1) * rng.randrange(q)) % q
            D += [x] * m
    val = F(0)
    for row in reversed(sizes):
        e = F(0)
        for w in range(-max(row), max(row) + 1):
            if w and w % 2 == 0:
                y = F(1)
                for m in row: y *= Pn(m, w)
                e += y
        z = F(1)
        for m in row: z *= Pn(m, 0)
        val = e + z * val
    s, o, _ = K(q, D); n += 1
    if s != 1 + val: bad += 1; print("DIFFERS", q, sorted(D), s, 1 + val)
print(f"Proposition C with each top class on one arbitrary residue of its class: {n} chains, {bad} differ from the formula")
