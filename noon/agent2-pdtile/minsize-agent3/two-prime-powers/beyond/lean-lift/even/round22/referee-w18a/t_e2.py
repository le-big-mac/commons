"""The referee's remark E2: if two of the three unions are one group (4,2,2,2,2) at one level of 5 (n_c = 8) and the third is
not, the third union has no signing of N' at all.  Test: every triple of vectors over the five classes with K_2 u K_3 and
K_1 u K_3 of sizes (4,2,2,2,2) and K_1 u K_2 not, on Z_(25*49) [the level 1 of 5 carries the vectors; the digits at level 2
of 5 and the residues modulo 49 are drawn so that full groups at level 2 and at the levels of 7 occur];
N'(K_1 u K_2) is counted from the definition (4096 signings, every divisor of 1225) and asserted empty; the two other
unions are asserted to have n = 8.
usage: t_e2.py SEED SECONDS"""
import sys, time, random, itertools
import numpy as np
import rf
SEED, SECS = int(sys.argv[1]), float(sys.argv[2])
rnd = random.Random(SEED)
m0 = 25 * 49
perms = sorted(set(itertools.permutations((4, 2, 2, 2, 2))))
triples = []
for P1 in perms:
    for P2 in perms:
        for k3 in itertools.product(*[range(min(P1[t], P2[t]) + 1) for t in range(5)]):
            if sum(k3) != 6:
                continue
            k2 = tuple(P1[t] - k3[t] for t in range(5)); k1 = tuple(P2[t] - k3[t] for t in range(5))
            if tuple(sorted(a + b for a, b in zip(k1, k2))) != (2, 2, 2, 2, 4):
                triples.append((k1, k2, k3))
print('triples of vectors with exactly two unions (4,2,2,2,2):', len(triples), '; vectors of the third union:', sorted({tuple(sorted((a + b for a, b in zip(k1, k2)), reverse=True)) for k1, k2, k3 in triples}))
tot12 = rf.sumarr(12, range(12))
def nprime_count(U):
    Nn = np.zeros(4096, bool)
    for e in rf.divisors(m0):
        Nn |= rf.bad_at(U, e)
    return int((Nn & (tot12 != 0)).sum())
t0 = time.time(); count = 0; chk = 0
while time.time() - t0 < SECS:
    k1, k2, k3 = rnd.choice(triples)
    # digits at level 2 of 5 for the elements of K_1 and K_2 in each class: built to make full groups inside the classes
    K = []
    for k in (k1, k2, k3):
        el = []
        for t in range(5):
            u = rnd.random()
            if u < .5:
                dg = [rnd.randrange(5) for _ in range(k[t])]
            elif u < .8:
                st = rnd.randrange(5); dg = [(st + j) % 5 for j in range(k[t])]
            else:
                dg = [rnd.randrange(5)] * k[t]
            el += [t + 5 * d for d in dg]
        K.append(el)
    u = rnd.random()
    if u < .3:
        pl = [rnd.randrange(49) for _ in range(rnd.choice([1, 2, 3]))]
        r7 = [[rnd.choice(pl) for _ in range(6)] for _ in range(3)]
    elif u < .6:      # by the class modulo 5 or the residue modulo 25
        f = {}
        r7 = [[f.setdefault(x % rnd.choice([5, 25]), rnd.randrange(49)) for x in K[c]] for c in range(3)]
    else:             # full groups of 7 in K_1 u K_2: seven residues, a subclass of six or of four
        sh = rnd.choice([[0] * 6 + [1, 2, 3, 4, 5, 6], [0] * 4 + [1] * 3 + [2, 3, 4, 5, 6], list(range(7)) + [7] * 5])
        rnd.shuffle(sh) if rnd.random() < .7 else None
        r7 = [[x if x < 7 else 14 for x in sh[:6]], [x if x < 7 else 14 for x in sh[6:]], [rnd.randrange(49) for _ in range(6)]]
    C = [[rf.crt([a, b], [25, 49]) for a, b in zip(K[c], r7[c])] for c in range(3)]
    count += 1
    n3 = nprime_count(C[0] + C[1])
    assert n3 == 0, ('E2', C, m0, k1, k2, k3, n3)
    if count % 10 == 0:
        chk += 1
        assert nprime_count(C[1] + C[2]) == 8 and nprime_count(C[0] + C[2]) == 8, ('n = 8', C)
print('seed', SEED, 'seconds', int(time.time() - t0), '; multisets', count, "; the third union has no signing of N' in every one; the two others have n = 8 in the", chk, 'checked ; no assertion failed')
