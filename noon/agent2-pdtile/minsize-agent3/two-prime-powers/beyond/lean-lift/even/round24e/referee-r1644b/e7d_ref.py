# Referee: the clause "more exactly" of Lemma E7, signing by signing: for every eps of S' outside N'(B) with eta(eps) in E(A) outside Pure_i(A)
# and sigma(eta) = +-14, and every class g of B modulo 7^l (l the first live level of 7 of A): |Y n g| + |Z n g| is even,
# sigma(Y n g) = sigma(Z n g), and these sums are not all 0.  The same from the side of A'.  Multisets: every laying of F9 (Z_105, main placement),
# and layings with a second level of 7 (Z_735).
import random, sys, itertools
import numpy as np
import cnt_ref
from cnt_ref import analyse, PC
exec(open('tab_ref.py').read().split("print('== as the text")[0])
exec(open('t7_ref.py').read().split("comps = [c for c in itertools.product(range(5), repeat=7)")[0])
rng = random.Random(77)
def crt(rs, ms):
    n = 1
    for m in ms: n *= m
    x = 0
    for r, m in zip(rs, ms):
        M = n // m; x += r * M * pow(M, -1, m)
    return x % n
def assign5main():
    t5 = [None]*24
    cl = [t for t in range(1, 5) for _ in range(4)]; rng.shuffle(cl); t5[:16] = cl; t5[16:24] = [0]*8
    return t5
def popc(x): return PC[x & 0xFFFF].astype(np.int16) + PC[x >> 16]
def clause(B, n, r, tag):
    bad = 0; tested = 0
    for side, Ymask_bits, Zmask_bits in (('A', range(16, 20), range(20, 24)), ('A2', range(20, 24), range(16, 20))):
        codes = r.get(side + '_R14codes'); lA = r.get(side + '_l7')
        if codes is None or len(codes) == 0 or lA is None: continue
        q = 7**lA
        cls = {}
        for i in range(24): cls.setdefault(B[i] % q, []).append(i)
        allzero = np.ones(len(codes), dtype=bool)
        for g, idx in cls.items():
            ym = sum(1 << i for i in idx if i in Ymask_bits); zm = sum(1 << i for i in idx if i in Zmask_bits)
            ny = bin(ym).count('1'); nz = bin(zm).count('1')
            if ny + nz == 0: continue
            if (ny + nz) % 2: bad += len(codes); print('PARITY FAILS', tag, side, g, ny, nz); continue
            sy = ny - 2*popc(codes & ym); sz = nz - 2*popc(codes & zm)
            bad += int((sy != sz).sum())
            allzero &= (sy == 0)
        bad += int(allzero.sum())
        tested += len(codes)
    return tested, bad
comps7 = [c for c in itertools.product(range(5), repeat=7) if sum(c) == 4]
LISTS7 = [(4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2), (8,6,2,2,2,2,2), (10,4,2,2,2,2,2), (12,2,2,2,2,2,2)]
seen = set(); pats = []
for L in LISTS7:
    for z7 in comps7:
        for y7 in comps7:
            if any(y7[g] + z7[g] > L[g] for g in range(7)): continue
            w = W(L, y7, z7)
            if not w: continue
            key = (L, tuple(sorted(zip(L, y7, z7))))
            if key in seen: continue
            seen.add(key); pats.append((L, y7, z7, w))
r3 = [0]*16 + [1]*4 + [2]*4
tot = 0; totbad = 0; nm = 0
for second in (False, True):
    for L, y7, z7, w in pats:
        r7 = [None]*24
        cl = [g for g in range(7) for _ in range(L[g]-y7[g]-z7[g])]; rng.shuffle(cl); r7[:16] = cl
        r7[16:20] = [g for g in range(7) for _ in range(y7[g])]; r7[20:24] = [g for g in range(7) for _ in range(z7[g])]
        if second:
            # the same list at the SECOND level of 7: all of B in one class modulo 7
            res7 = [7*x for x in r7]; mods = [3, 5, 49]
        else:
            res7 = r7; mods = [3, 5, 7]
        t5 = assign5main()
        B = [crt([r3[k], t5[k], res7[k]], mods) for k in range(24)]
        n = mods[0]*mods[1]*mods[2]
        r = analyse(B, n, detail=True); nm += 1
        t, b = clause(B, n, r, (L, y7, z7, second))
        tot += t; totbad += b
        if b: print('CLAUSE FAILS', L, y7, z7, second, b, flush=True)
print('multisets: %d; signings of S\' outside N\'(B) with eta of sum +-14 tested (both sides counted): %d; failures of the clause: %d' % (nm, tot, totbad))
