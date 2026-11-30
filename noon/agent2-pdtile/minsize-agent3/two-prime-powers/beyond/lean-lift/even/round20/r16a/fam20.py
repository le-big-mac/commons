"""R16a: the family of the record.  The ten pairs of the brief's multiset keep their residues modulo 81 (the 3-tree
(((2,2,2),(2,2,2),4),2,2)); the pairs are dealt at random to the five classes modulo 5 (two pairs each: (4,4,4,4,4)) and to the
seven classes modulo 7 with sizes (4,4,4,2,2,2,2).  For every placement the pieces are counted (rows1622.pieces, which ASSERTS
(1) to (6): in particular Bad outside F0 <= 34434, |S| <= 544, X_W <= 2208 + s_C, |N'(B)| <= 2178), and it is ASSERTED that a
placement with 34434 has P and P' filling one class modulo 5 (Remark R20'').  usage: fam20.py SEED SECONDS"""
import sys, time, random
from collections import Counter
import rows1622
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
REC = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]
r81 = [REC[2 * k] % 81 for k in range(10)]; pairsP = [k for k in range(10) if REC[2 * k] % 3 != REC[0] % 3]     # the two pairs outside the class of sixteen
assert len(pairsP) == 2
def crt(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        m = n // q; x += r * m * pow(m, -1, q)
    return x % n
t0 = time.time(); seen = set(); dist = Counter(); cnt = 0
while time.time() - t0 < secs:
    p5 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]; rng.shuffle(p5)
    p7 = [0, 0, 1, 1, 2, 2, 3, 4, 5, 6]; rng.shuffle(p7)
    key = (tuple(p5), tuple(p7))
    if key in seen: continue
    seen.add(key)
    B = []
    for k in range(10): B += [crt([r81[k], p5[k], p7[k]], [81, 5, 7])] * 2
    o = rows1622.pieces(B, 2835); cnt += 1
    same5 = p5[pairsP[0]] == p5[pairsP[1]]
    in4 = all(sum(1 for k in range(10) if p7[k] == p7[j]) == 2 for j in pairsP)        # each of the two pairs in a class of four modulo 7
    same7 = p7[pairsP[0]] == p7[pairsP[1]]
    if o['BAD'] == 34434: assert same5 and same7 and o['S'] == 544 and o['XW'] == 2208 and o['NP'] == 2178 and o['sCfull'] == 0, ("Remark R20'', with the class modulo 7 (after the reports)", B, o)
    if not same5: assert o['S'] <= 32, ('Lemma H20 (b), 32', B, o)
    dist[('P and P\' fill a class mod 5' if same5 else 'P, P\' in two classes mod 5', 'P and P\' fill a class of four mod 7' if same7 else ('each pair in a class of four mod 7, not the same' if in4 else 'not so mod 7'), o['BAD'], o['S'], o['XW'], o['NP'])] += 1
print('seed %d: %d different placements counted, %.0f seconds; all assertions passed' % (seed, cnt, time.time() - t0))
for k, v in sorted(dist.items(), key=lambda kv: (kv[0][0], kv[0][1], -kv[0][2])): print('   %s; %s: Bad outside F0 %d; S %d, X_W %d, N\' %d: %d placements' % (k[0], k[1], k[2], k[3], k[4], k[5], v))
