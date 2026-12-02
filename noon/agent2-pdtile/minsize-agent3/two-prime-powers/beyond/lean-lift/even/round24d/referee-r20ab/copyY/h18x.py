# Copy Y: R16a's Lemma U18 (III) (Exc empty for one full group at a level of 5 with sizes in H18) where it could fail:
# the residues modulo 7, 11, 13 of R16a's A_X (which carry its signings without a least divisor), the residues modulo 5 dealt as a list of H18
# (or as (10,2,2,2,2), or as A_X has them with a few elements moved into a list of H18).
import sys, random, time
sys.path.insert(0, '..'); sys.path.insert(0, '.')
from cnt24 import crt
from y20ref import eighteen, AX, H18
rng = random.Random(int(sys.argv[1])); tmax = float(sys.argv[2])
t0 = time.time(); cnt = 0; kinds = {}; mx = dict(N_H18=0, Exc_H18=0, N_other=0, Exc_other=0, exc_sets_other=0, a15=0)
while time.time() - t0 < tmax:
    lst = rng.choice(H18 + H18 + [(10, 2, 2, 2, 2), (14, 1, 1, 1, 1)])
    n = rng.choice([5005, 5005, 25025])
    cls = []
    for c, s in enumerate(lst): cls += [c] * s
    rng.shuffle(cls)
    perm7 = list(range(7)); perm11 = list(range(11)); perm13 = list(range(13))
    A = []
    for t in range(18):
        x = AX[t]
        r5 = cls[t] if n == 5005 else (rng.choice([cls[t] + 5 * rng.randrange(5), 5 * cls[t] + 1]) if False else cls[t] + 5 * rng.randrange(5))
        res = {(5 if n == 5005 else 25): r5, 7: x % 7, 11: x % 11, 13: x % 13}
        if rng.random() < 0.05:
            q = rng.choice([7, 11, 13]); res[q] = rng.randrange(q)
        A.append(crt(res)[0])
    Np, Exc, bm, info = eighteen(A, n)     # asserts: H18 -> Exc empty; otherwise N' <= 484, Exc <= 34; N' + Exc <= 544
    cnt += 1
    k = 'H18' if info['H18'] else str(info['list5'])
    kinds[k] = kinds.get(k, 0) + 1
    if info['H18']:
        mx['N_H18'] = max(mx['N_H18'], info['N']); mx['Exc_H18'] = max(mx['Exc_H18'], info['Exc'])
    else:
        mx['N_other'] = max(mx['N_other'], info['N']); mx['Exc_other'] = max(mx['Exc_other'], info['Exc'])
        if info['Exc']: mx['exc_sets_other'] += 1
print('KINDS', kinds)
print('LARGEST', mx)
print(f'RESULT: h18x: {cnt} multisets of eighteen elements with the residues modulo 7, 11, 13 of A_X and a list dealt at 5; every assertion held')
