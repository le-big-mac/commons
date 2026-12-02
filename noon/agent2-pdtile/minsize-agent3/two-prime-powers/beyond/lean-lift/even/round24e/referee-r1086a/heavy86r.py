# Statement C86 on multisets of the row with a large S': twelve pairs (five in X, four in Y, three in Z), the
# classes 0, 1, 2 modulo 3 (some with a higher digit of 3), the residues modulo 5 (and 7) drawn so that every class
# of 5 is met (B one full group at 5 with even sizes); every multiset goes through row86r.pieces, which asserts the
# cover, E in II, |E| = 393840, the clause on N' of the three unions of two classes and the clause on III.
# usage: heavy86r.py N SEED NREP
import sys, time, random
from rlib86 import v3, crt
from row86r import pieces

n, seed, nrep = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed)
K = v3(n)
M = n // 3 ** K
st = {'multisets': 0, 'maxunion': 0, 'maxIIIo': 0, 'maxSp': 0, 'maxNp': 0, 'Sp>0': 0, 'n_XY>0': 0, 'n_XZ>0': 0, 'n_YZ>0': 0}
t0 = time.time()
while st['multisets'] < nrep and time.time() - t0 < 500:
    while True:
        r5 = [rng.randrange(5) for _ in range(12)]
        if len(set(r5)) == 5:
            break
    r7 = [rng.randrange(7) if rng.random() < 0.3 else 0 for _ in range(12)]
    B = []
    for i in range(12):
        c = 0 if i < 5 else (1 if i < 9 else 2)
        hi = rng.randint(0, 2) * 3 if (K > 1 and rng.random() < 0.3) else 0
        res = [((c + hi) % 3 ** K, 3 ** K), (r5[i], 5)]
        if M % 7 == 0:
            res.append((r7[i], 7))
        B += [crt(res)] * 2
    o = pieces(B, n, 'heavy', verbose=False)
    st['multisets'] += 1
    for k_, key in (('maxunion', 'union'), ('maxIIIo', 'IIIo'), ('maxSp', 'Sp'), ('maxNp', 'Np')):
        st[k_] = max(st[k_], o[key])
    st['Sp>0'] += o['Sp'] > 0
    for u in ('n_XY', 'n_XZ', 'n_YZ'):
        st[u + '>0'] += o.get(u, 0) > 0
    assert o['IIIo'] <= 61472 and o['union'] <= 500952
print('Z_%d seed %d: %s; %d s; Statement C86 asserted on each' % (n, seed, st, time.time() - t0))
