"""Item 1 of the brief: recounts from the definition.  usage: rc_item1.py CASE   (CASE: pic | lift2 | lift4)"""
import sys, time
import numpy as np
import rc_lib as L

PIC = [2152150, 4304300, 636636, 3435432, 1384383, 4183179, 2335620, 1458030, 76560, 3230010, 4430925, 1474830, 3053655,
       3246810, 700245, 2550765, 2121480, 4708065, 3015375]
LIFT2 = [62700, 367080, 734160, 1101240, 1468320, 1835400, 2202480, 2569560, 2662660, 3611520, 4108104, 5325320, 6075060,
         8729721, 11536800, 12609597, 14022000, 16035240, 16489473]
LIFT4 = [76560, 2121480, 2152150, 2335620, 3435432, 4430925, 6234228, 7865220, 7903500, 9033024, 9154145, 10336326,
         11157720, 11174520, 12929700, 12946500, 15249780, 17100300, 19257600]
N0 = 4849845
M = 19
TOT = L.sign_sums(M)


def count(name, B, n, both=True):
    t0 = time.time()
    B = [b % n for b in B]
    mask, per = L.bad_mask(B, n)
    t1 = time.time()
    c = int(mask.sum())
    line = '%s on Z_%d (%d divisors): %d bad signings of %d, exact, %.0f s' % (name, n, len(L.divisors(n)), c, 1 << M, t1 - t0)
    if both:
        mf, pf = L.bad_mask(B, n, use_float=True)
        same = (set(per) == set(pf)) and all(np.array_equal(per[d], pf[d]) for d in per)
        line += '; floating test: %d, the same signings at every divisor: %s, %.0f s' % (int(mf.sum()), same, time.time() - t1)
    print(line)
    seen = np.zeros(1 << M, dtype=bool)
    parts = []
    for d in sorted(per):
        new = int((~seen[per[d]]).sum())
        seen[per[d]] = True
        parts.append('%d: %d (new %d)' % (d, per[d].size, new))
    print('   bad at the divisor (divisor: signings bad there (not bad at a smaller divisor)): ' + ', '.join(parts))
    sys.stdout.flush()
    return mask, per


def structure(B, n):
    """the eight conditions of T19's Theorem 2 for a squarefree odd modulus (every level is level 1)"""
    def classes(p):
        cl = {}
        for j, b in enumerate(B):
            cl.setdefault(b % p, []).append(j)
        return sorted(cl.values(), key=lambda c: (-len(c), c))
    res = {}
    ok = True
    singles = {}
    big = {}
    for p, want in ((3, [17, 1, 1]), (5, [15] + [1] * 4), (7, [13] + [1] * 6), (11, [9] + [1] * 10), (13, [7] + [1] * 12),
                    (17, [3] + [1] * 16)):
        if n % p:
            print('   the modulus is prime to %d' % p)
            ok = False
            continue
        assert n % (p * p) != 0
        cl = classes(p)
        sz = [len(c) for c in cl]
        res[p] = sz == want
        print('   classes modulo %d: %s: %s' % (p, sz, 'as the condition wants' if sz == want else 'NOT as the condition wants'))
        big[p] = set(cl[0])
        singles[p] = set(j for c in cl[1:] for j in c)
        ok = ok and sz == want
    if not ok:
        return False
    S3, S5, S7 = singles[3], singles[5], singles[7]
    c4 = len(S3 | S5 | S7) == 12
    c5 = (S3 | S5) <= big[11]
    c6 = (S3 | S5) <= big[13]
    z = big[13] - S3 - S5
    c8 = len(z) == 1 and not (z <= big[11])
    print('   (iv) twelve different single elements of 3, 5, 7: %s; (v) the class of nine of 11 contains S_3 and S_5: %s; (vi) the '
          'class of seven of 13 contains them: %s; (viii) z (position %s) is not in the class of nine of 11: %s'
          % (c4, c5, c6, sorted(z), c8))
    print('   positions: S_3 %s, S_5 %s, S_7 %s, T_11 %s, T_13 %s, T_17 %s' % (sorted(S3), sorted(S5), sorted(S7),
          sorted(big[11]), sorted(big[13]), sorted(big[17])))
    return c4 and c5 and c6 and c8


case = sys.argv[1]
if case == 'pic':
    mask, per = count('the picture multiset', PIC, N0)
    for name, n in (('modulo 255255', 255255), ('modulo 4849845/17', N0 // 17), ('modulo 4849845/13', N0 // 13),
                    ('modulo 4849845/11', N0 // 11), ('modulo 105', 105)):
        count('the picture multiset ' + name, PIC, n)
    print('the eight conditions for the picture multiset on Z_4849845:')
    print('   all eight: %s' % structure(PIC, N0))
    # the nine sets
    ds = [3, 5, 7, 105, 11, 13, 17, 165, 195]
    sets = {d: L.bad_at(PIC, d) for d in ds}
    un = np.zeros(1 << M, dtype=bool)
    for d in ds:
        un[sets[d]] = True
        vals = sorted(set(TOT[sets[d]].tolist()))
        byv = ', '.join('%+d: %d' % (v, int((TOT[sets[d]] == v).sum())) for v in vals)
        print('   bad at %d: %d signings; sums of the signs (sum: signings): %s' % (d, sets[d].size, byv))
    print('   the union of the nine sets: %d; equal to the set of all bad signings: %s; sizes with multiplicity: %d'
          % (int(un.sum()), bool(np.array_equal(un, mask)), sum(sets[d].size for d in ds)))
    for i, d in enumerate(ds):
        for e in ds[i + 1:]:
            k = np.intersect1d(sets[d], sets[e])
            if k.size:
                print('   in common, bad at %d and at %d: %d signings, sums %s' % (d, e, k.size, sorted(set(TOT[k].tolist()))))
    print('   (every pair of the nine sets not named in the lines above has no signing in common)')
    others = {d: per[d].size for d in per if d not in ds}
    print('   other divisors with a bad signing (divisor: signings): %s' % others)
elif case == 'lift2':
    mask2, per2 = count('the lift', LIFT2, 2 * N0)
    mask1, per1 = count('the lift reduced modulo 4849845', LIFT2, N0)
    print('the eight conditions for the reduction:')
    print('   all eight: %s' % structure([b % N0 for b in LIFT2], N0))
    par = [b % 2 for b in LIFT2]
    t = sum(1 << j for j in range(M) if par[j])
    print('   parities of the elements: %s' % par)
    # the criterion: bad on 2n' iff it or its twist is bad modulo n'
    idx = np.arange(1 << M)
    tw = mask1[idx ^ t]
    print('   the criterion: {bad on Z_9699690} = {bad modulo 4849845} union its twist: %s; bad together with the twist: %d; '
          '2*%d - %d = %d' % (bool(np.array_equal(mask2, mask1 | tw)), int((mask1 & tw).sum()), int(mask1.sum()),
                              int((mask1 & tw).sum()), 2 * int(mask1.sum()) - int((mask1 & tw).sum())))
    ov = L.overlaps(mask1)
    print('   by the transform: overlap with this pattern %d; least overlap over all patterns but the two constant ones: %d'
          % (int(ov[t]), int(np.delete(ov, [0, (1 << M) - 1]).min())))
elif case == 'lift4':
    mask4, per4 = count('the multiset of section 33', LIFT4, 4 * N0)
    count('the multiset of section 33 reduced modulo 2*4849845', LIFT4, 2 * N0)
    count('the multiset of section 33 reduced modulo 4849845', LIFT4, N0)
    print('   residues modulo 4: %s' % [b % 4 for b in LIFT4])
