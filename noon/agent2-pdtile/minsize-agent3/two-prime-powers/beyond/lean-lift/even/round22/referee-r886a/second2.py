# Referee's second look: the pair of kinds (gamma, gamma) with A_1 not large, ALL vector triples at level 1 of 5,
# each as a multiset on Z_15 (X = 0, X' = 1, Y = 2 modulo 3; the classes modulo 5 by the vectors), counted from
# the definition over all 4194304 signings; and the family "B one full group (6,4,4,4,4), Y its class of six".
import sys, time
from collections import Counter
from second import families, count22, nprime, kind, full_group, crt, LARGE

fam = families()
t0 = time.time()
n = 15
res = Counter()
mx = Counter()
arg = {}
for name in ('gg', 'h6'):
    for (kX, kXp, kY) in fam[name]:
        B = []
        for t, kv in enumerate((kX, kXp, kY)):
            for c in range(5):
                B += [crt([t, c], [3, 5])] * kv[c]
        X, Xp, Y = B[:8], B[8:16], B[16:]
        r = count22(B, n)
        assert r['split'] == (8, 8, 6) and r['f0'] == 705432
        Sp = r['ii_out'] - 103616
        n1, _ = nprime(X + Xp, n, 8)
        n2, rho2 = nprime(X + Y, n, 8)
        n3, rho3 = nprime(Xp + Y, n, 8)
        k2, k3 = kind(X + Y, Y, n), kind(Xp + Y, Y, n)
        fg1 = full_group(X + Xp, n)
        large = fg1 is not None and fg1[1] in LARGE
        assert Sp <= 2624 and r['total'] - 705432 <= 130638
        if name == 'gg':
            assert (k2, k3) == ('gamma', 'gamma') and not large, (B, k2, k3, large)
            assert n2 <= 32 and n3 <= 32 and rho2 <= 11 and rho3 <= 11 and n1 <= 96
            assert Sp <= (rho2 + rho3) * n1 + n2 * n3 // 2
            key = 'gamma, gamma'
        else:
            assert n1 <= 8
            if k2 == 'special' or k3 == 'special':
                assert k2 == k3 == 'special' and Sp <= 290
                key = 'h6 special'
            else:
                assert k2 == k3 == 'alpha' and Sp <= 418
                key = 'h6 not special'
        res[key] += 1
        res[(key, 'n2, n3', n2, n3)] += 1
        if Sp >= mx[key]:
            mx[key] = Sp
            arg[key] = (kX, kXp, kY, 'n1 %d n2 %d n3 %d rho %d %d' % (n1, n2, n3, rho2, rho3))
        mx[(key, 'n1')] = max(mx[(key, 'n1')], n1)
        mx[(key, 'total')] = max(mx[(key, 'total')], r['total'])
    print("family", name, "done after %.0f s" % (time.time() - t0), flush=True)
for key in ('gamma, gamma', 'h6 special', 'h6 not special'):
    print("%-16s multisets on Z_15: %4d; largest |S'| %4d at %s; largest n_1 %d; most bad signings %d"
          % (key, res[key], mx[key], arg.get(key), mx[(key, 'n1')], mx[(key, 'total')]))
print("pairs (n_2, n_3) met under (gamma, gamma):", sorted(set((k[2], k[3]) for k in res if isinstance(k, tuple) and k[0] == 'gamma, gamma')))
print("ALL ASSERTIONS HELD; seconds %.0f" % (time.time() - t0))
