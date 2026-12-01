"""Remark 14, the column (6,6,6): all multisets of Z_15 with first split (6,6,6) that can have a signing of S'.
On Z_15 a signing of S' is bad at 15 (bad at 3 means equal class sums), so two unions of two classes have a signing of N',
and a union of twelve elements on Z_5 has one only with the sizes (4,2,2,2,2).  By the order of the classes we may take the
unions K_2 u K_3 and K_1 u K_3.  |S'| by the criterion (the differences of the class sums on the five residues are constant),
s_C = the signings of S' that are not bad at 5 (the five sums on the residues are not all equal) [witness (1,5); the
witness (1,1) needs equal class sums].  A sample is counted from the definition with rf.analyse.
"""
import itertools, math
import rf

def tables(k):
    out = {}
    opts = [[(2 * j - r, math.comb(r, j)) for j in range(r + 1)] for r in k]
    for combo in itertools.product(*opts):
        key = tuple(c[0] for c in combo)
        w = 1
        for c in combo:
            w *= c[1]
        out[key] = out.get(key, 0) + w
    return out

def count(vecs):
    T = [tables(k) for k in vecs]
    sp = sc = 0
    for s1, w1 in T[0].items():
        for s2, w2 in T[1].items():
            if len({s1[t] - s2[t] for t in range(5)}) != 1:
                continue
            for s3, w3 in T[2].items():
                if len({s1[t] - s3[t] for t in range(5)}) != 1:
                    continue
                a, b, c = sum(s1), sum(s2), sum(s3)
                if a + b + c == 0 or (a == b == c):
                    continue
                sp += w1 * w2 * w3
                if len({s1[t] + s2[t] + s3[t] for t in range(5)}) != 1:
                    sc += w1 * w2 * w3
    return sp, sc

perms = sorted(set(itertools.permutations((4, 2, 2, 2, 2))))
best = {}
seen = set()
ntrip = 0
sample = []
for P1 in perms:          # K_2 u K_3
    for P2 in perms:      # K_1 u K_3
        for k3 in itertools.product(*[range(min(P1[t], P2[t]) + 1) for t in range(5)]):
            if sum(k3) != 6:
                continue
            k2 = tuple(P1[t] - k3[t] for t in range(5))
            k1 = tuple(P2[t] - k3[t] for t in range(5))
            key = (k1, k2, k3)
            if key in seen:
                continue
            seen.add(key)
            ntrip += 1
            sp, sc = count(key)
            sizes = tuple(sorted((k1[t] + k2[t] + k3[t] for t in range(5)), reverse=True))
            b = best.setdefault(sizes, [0, 0, 0])
            b[0] = max(b[0], sp); b[1] = max(b[1], sc); b[2] += 1
            if ntrip % 37 == 0 or sp >= 32:
                sample.append((key, sp, sc))
print('triples of vectors counted:', ntrip)
for sizes in sorted(best, reverse=True):
    print('   sizes modulo 5', sizes, ": triples", best[sizes][2], "; largest |S'|", best[sizes][0], '; largest s_C', best[sizes][1])
print("largest |S'| over all:", max(b[0] for b in best.values()), '; largest s_C:', max(b[1] for b in best.values()))
bad = 0
for key, sp, sc in sample:
    C = []
    for c in range(3):
        for t in range(5):
            C += [rf.crt([c, t], [3, 5])] * key[c][t]
    r = rf.analyse(C, 15)
    if not (r['Sp'] == sp and r['s'] == sc and r['L1a'] and r['L1b'] and r['L1c']):
        bad += 1
        print('DIFFERENT', key, sp, sc, r['Sp'], r['s'])
print('sample counted from the definition:', len(sample), '; different:', bad)
