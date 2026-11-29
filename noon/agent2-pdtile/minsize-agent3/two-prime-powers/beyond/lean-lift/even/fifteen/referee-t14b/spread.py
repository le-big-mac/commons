r"""Referee: E1 spread to Z_945 literally (each pair of E1 keeps its residue modulo 135; the seven pairs get the seven
residues modulo 7, in each of the 5040 orders): exact counts by rlib.count for a sample, the first order by rlib.pieces."""
import itertools, random
from collections import Counter
import rlib
E1 = [19, 28, 51, 56, 112, 115, 118]
rng = random.Random(5); perms = list(itertools.permutations(range(7))); rng.shuffle(perms)
hist = Counter(); first = None
for perm in [tuple(range(7))] + perms[:60]:
    B = sorted(rlib.crt([a, k], [135, 7]) for a, k in zip(E1, perm) for _ in (0, 1))
    c = rlib.count(B, 945); hist[c] += 1
    if first is None: first = (B, c)
print('E1 spread to Z_945, the pairs in seven classes modulo 7: orders counted %d; by count: %s' % (sum(hist.values()), dict(hist)))
print('   the first (pair a_k in the class k modulo 7): %s has %d' % first)
