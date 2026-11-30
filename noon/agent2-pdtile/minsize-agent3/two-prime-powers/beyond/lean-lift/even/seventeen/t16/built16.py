"""T16.  Built multisets for Lemma R16 (the structure (5,5,2,2,2) with a second live level of 5) and for Lemma N16 (d)
(two signings of N_11 beside |N_5| = 128), counted exactly (t16lib.analyse; moduli prime to 3, so N' = bad outside F_0)."""
import itertools, random
import numpy as np
import t16lib
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods): x += r * (n // m) * pow(n // m, -1, m)
    return x % n
def look(name, B, n):
    r = t16lib.analyse(B, n); A, s, bm, N, II, III = r['masks']; F0 = s == 0
    byd = {d: 2 * int((m & ~F0).sum()) for d, m in bm.items() if (m & ~F0).any()}
    print('%s: %s on Z_%d: N\' = %d; bad outside F_0 by divisor: %s; live levels of 5: %s; of 7: %s' % (name, sorted(B), n, r['Np'], byd, t16lib.live_levels(B, n, 5), t16lib.live_levels(B, n, 7)), flush=True)
    return r['Np']
# R16: classes modulo 5 of sizes (5,5,2,2,2); the fives are full groups modulo 25; the pairs are equal elements
B = [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4]
assert look('R16, Z_25', B, 25) == 16
B7 = [crt((b, 0), (25, 7)) for b in B]
assert look('R16 spread to Z_175, all congruent modulo 7', B7, 175) == 16
rng = random.Random(7)
for t in range(6):
    Bt = [crt((b, rng.randrange(7)), (25, 7)) for b in B]
    x = look('R16 with random residues modulo 7, no. %d' % t, Bt, 175); assert x <= 118
# N16 (d): modulo 11 (6,1^10), modulo 7 (10,1^6) with the six in six classes other than that of the ten, modulo 5 (4,4,4,2,2)
r5 = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4]
for t in range(4):
    rng.shuffle(r5)
    Bn = [crt((r5[i], 0, i + 1), (5, 7, 11)) for i in range(10)] + [crt((r5[10 + j], j + 1, 0), (5, 7, 11)) for j in range(6)]
    x = look('N16 (d): N_11 beside N_5, no. %d' % t, Bn, 385); assert x <= 136
print('all assertions held')
