"""Remark 14, the columns (10,4,4) and (8,6,4): all multisets of Z_15 with these first splits in which at least two of the
three unions of two classes have five even sizes >= 2 modulo 5 (the only unions with a signing of N' on Z_5), one from each
orbit of the permutations of the five residues; s_C and |S'| counted from the definition (rf.analyse).
usage: t_r14b.py a b c   (the sizes of the three classes)"""
import sys, itertools, time
import rf
split = tuple(int(x) for x in sys.argv[1:4])
t0 = time.time()
def vecs(s):
    return [v for v in itertools.product(range(s + 1), repeat=5) if sum(v) == s]
V = [vecs(s) for s in split]
def good(u):
    return all(x >= 2 and x % 2 == 0 for x in u)
perms = list(itertools.permutations(range(5)))
seen = set()
orbits = []
for k1 in V[0]:
    if tuple(sorted(k1, reverse=True)) != tuple(k1[t] for t in sorted(range(5), key=lambda t: -k1[t])) or list(k1) != sorted(k1, reverse=True):
        continue    # k1 with decreasing entries (one from each orbit of k1)
    for k2 in V[1]:
        u12 = tuple(a + b for a, b in zip(k1, k2))
        g12 = good(u12)
        for k3 in V[2]:
            g = g12 + good(tuple(a + b for a, b in zip(k1, k3))) + good(tuple(a + b for a, b in zip(k2, k3)))
            if g < 2:
                continue
            best = min(tuple(tuple(k[p] for p in pp) for k in (k1, k2, k3)) for pp in perms)
            if split[1] == split[2]:
                best = min(best, min(tuple(tuple(k[p] for p in pp) for k in (k1, k3, k2)) for pp in perms))
            if best in seen:
                continue
            seen.add(best)
            orbits.append(best)
print('first split', split, '; multisets of Z_15 with at least two unions of five even sizes >= 2 (orbits):', len(orbits), '; seconds', int(time.time() - t0))
res = {}
tops = tops2 = 0
for key in orbits:
    C = []
    for c in range(3):
        for t in range(5):
            C += [rf.crt([c, t], [3, 5])] * key[c][t]
    r = rf.analyse(C, 15)
    assert r['split'] == split and r['L1a'] and r['L1b'] and r['L1c']
    sizes = tuple(sorted((sum(k[t] for k in key) for t in range(5)), reverse=True))
    b = res.setdefault(sizes, [0, 0, 0])
    b[0] = max(b[0], r['s']); b[1] = max(b[1], r['Sp']); b[2] += 1
    tops = max(tops, r['s']); tops2 = max(tops2, r['Sp'])
print("largest s_C over all:", tops, "; largest |S'|:", tops2)
for sizes in sorted(res, reverse=True):
    print('   sizes modulo 5', sizes, ': orbits', res[sizes][2], '; largest s_C', res[sizes][0], "; largest |S'|", res[sizes][1])
print('seconds', int(time.time() - t0))
