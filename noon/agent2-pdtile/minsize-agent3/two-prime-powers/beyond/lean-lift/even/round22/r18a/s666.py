"""R18a, after the reports: the first referee's E2.  Classes of eighteen with 3-split (6,6,6) on Z_1215 = Z_(3^5*5):
the record's 3-tree or a random tree of pairs and single elements, residues modulo 5 by a size vector for each class of six.
For every class: n_c = |N'(A^c)| for the three unions of two classes, |S'(C)| and |Z(C)| from the definitions.
ASSERTS: |S'(C)| <= (n_1 n_2 + n_1 n_3 + n_2 n_3)/2 (T18's Lemma E666 (1)); every n_c is 0, 4, 6 or 8;
|S'(C)| <= 36 if n_1 = n_2 = n_3 = 8 (then the classes modulo 5 are (6,3,3,3,3), (5,4,3,3,3) or (4,4,4,3,3));
|S'(C)| <= 80 and |Z(C)| <= 8512 always.   usage: s666.py SEED SECONDS"""
import sys, time, random
import numpy as np
import lib22
from after1 import sprime
seed, budget = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
n = 1215
LISTS = [[(2, 1, 1, 1, 1)] * 3, [(3, 0, 1, 1, 1), (1, 2, 1, 1, 1), (1, 2, 1, 1, 1)], [(2, 2, 0, 1, 1), (2, 0, 2, 1, 1), (0, 2, 2, 1, 1)]]
t0 = time.time(); done = 0; mx = {}
while time.time() - t0 < budget:
    # 3-tree: class t has first digit t; pairs split at level 2+t (the record's tree) or, one time in three, a random deeper digit for one element
    r3 = []
    for t in range(3):
        for u in range(6):
            d = [t, 0, 0, 0, 0]
            d[1 + t] = u // 2
            if rng.random() < 0.08: d[4] = rng.randrange(3)
            r3.append(sum(x * 3 ** i for i, x in enumerate(d)))
    kind = rng.randrange(5)
    perm = list(range(5)); rng.shuffle(perm)
    r5 = []
    if kind < 3:
        vecs = list(LISTS[kind]); rng.shuffle(vecs)
        for t in range(3):
            slots = [perm[j] for j, k in enumerate(vecs[t]) for _ in range(k)]
            rng.shuffle(slots); r5 += slots
    else:   # other deals: pairs or single elements at random over two to five classes
        k = rng.randrange(2, 6)
        for t in range(3):
            if kind == 3: slots = [perm[rng.randrange(k)] for _ in range(3) for __ in range(2)]
            else: slots = [perm[rng.randrange(k)] for _ in range(6)]
            r5 += slots
    C = [(r3[e] * 5 * pow(5, -1, 243) + r5[e] * 243 * pow(243, -1, 5)) % n for e in range(18)]
    j1, parts = lib22.split3(C)
    if tuple(len(p) for p in parts) != (6, 6, 6): continue
    e, sp, iii, Sp, split = sprime(C, n)
    ns = []
    for a in range(3):
        U = [C[i] for b in range(3) if b != a for i in parts[b]]
        ns.append(int(lib22.exc(U, n)[0].sum()))
    Z = lib22.Zset(C, n)[0]
    z = int(Z.sum())
    assert all(x in (0, 4, 6, 8) for x in ns), (ns, C)
    assert 2 * sp <= ns[0] * ns[1] + ns[0] * ns[2] + ns[1] * ns[2], (sp, ns, C)
    assert sp <= 80 and z <= 8512, (sp, z, C)
    key = 'n = (8,8,8), classes modulo 5 %s' % lib22.classes(C, 5) if ns == [8, 8, 8] else 'not all n_c = 8'
    if ns == [8, 8, 8]:
        assert sp <= 36, (sp, C)
        assert lib22.classes(C, 5) in ([6, 3, 3, 3, 3], [5, 4, 3, 3, 3], [4, 4, 4, 3, 3]), C
    m = mx.setdefault(key, [0, 0, 0])
    m[0] += 1; m[1] = max(m[1], sp); m[2] = max(m[2], z)
    done += 1
print('done %d multisets in %.0f s; no assertion failed' % (done, time.time() - t0))
for k in sorted(mx): print('   %s: %d multisets, largest |S\'(C)| %d, largest |Z(C)| %d' % (k, mx[k][0], mx[k][1], mx[k][2]))
