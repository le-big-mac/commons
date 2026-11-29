"""Referee copy B: two extras.
(1) Section 7 (1) of the text: "the pattern 25 at 1/1024 is attained with the parity of r".  The share of N_25
    ("new at 25": differs from v_5) against the share of C_25 (differs from v_5 AND from v_1: what K_same counts).
(2) Statement 3 (d), a wider neighbourhood: a random sample of decorations that differ from the product on Z_35 by
    moving TWO pairs (seed 7), exact K_same each."""
import random, time
from fractions import Fraction as Fr
from engB import analyse, NS

print("== (1) the pattern 25 ==")
for name, D in (("the text's example", [5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4]),
                ("the same with the pairs as two different residues of their classes", [5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 7, 3, 8, 4, 9]),
                ("two odd full cells, zero cell empty (the other equality case of Lemma E-circle)", [1, 6, 11, 16, 21, 2, 7, 12, 17, 22, 3, 3, 4, 4]),
                ("the text's example with the pairs replaced by fours", [5, 10, 15, 20, 1, 6, 11, 16, 21] + [2] * 4 + [3] * 4 + [4] * 4),
                ("the text's example, three copies of each single of the side cell", [5, 10, 15, 20] + [1, 6, 11, 16, 21] * 3 + [2, 2, 3, 3, 4, 4]),
                ("chain of pairs of depth 2", [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 10, 10, 15, 15, 20, 20])):
    a = analyse(D, 25, 'sums')
    print(f"{name}: {sorted(D)} ({a['r']} elements)\n    K_same = {a['K_same']}; N_5 = {a['N'][5]}, N_25 = {a['N'][25]}; C_5 = {a['C'][5]}, C_25 = {a['C'][25]}; NS(5,1) = {NS(D, 25, 5, 1)}, NS(5,2) = {NS(D, 25, 5, 2)}")

print("== (2) two pairs of the product moved (random sample, seed 7) ==")
prod = [7 * i for i in (1, 2, 3, 4) for _ in range(2)] + [5 * x for x in range(1, 7) for _ in range(2)]
k0 = analyse(prod, 35)['K_same']; rng = random.Random(7); t = time.time()
seen = set(); n = 0; above = 0; equal = 0; best = (Fr(0), None); residues = sorted(set(prod))
while n < 4000 and time.time() - t < 420:
    a1, a2 = rng.sample(residues, 2); b1 = rng.randrange(35); b2 = rng.randrange(35)
    if b1 in (a1, a2) or b2 in (a1, a2): continue
    D = list(prod)
    for a in (a1, a2): D.remove(a); D.remove(a)
    D += [b1, b1, b2, b2]; key = tuple(sorted(D))
    if key in seen: continue
    seen.add(key); k = analyse(D, 35)['K_same']; n += 1
    above += k > k0; equal += k == k0
    if k > best[0]: best = (k, key)
print(f"{n} different decorations; K_same above the product: {above}; equal: {equal}; largest {best[0]} = {float(best[0]):.10f} at {best[1]}  ({time.time() - t:.0f} s)")
