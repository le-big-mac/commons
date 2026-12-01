# Referee's own: built triples for the formula R2, with K of each 3-split that has signings outside sum 0
# ((2,2,2), (3,3), (4,1,1)), and classes of eight whose congruences hold modulo a power of 3 but not modulo 5.
import itertools
from collections import Counter
from reftrip import profile, check_class, check_triple, new_stats, crt

n = 243 * 5
stats = new_stats()


def mk(r3, r5):
    return [crt([a, b], [243, 5]) for a, b in zip(r3, r5)]


def eight(scale, variant):
    r3 = [scale * x for x in [0, 0, 0, 0, 1, 1, 2, 2]]
    r5 = [0] * 8
    if variant == 'two pairs modulo 5':
        r5 = [0, 0, 1, 1, 0, 0, 0, 0]
    elif variant == 'a pair parted modulo 5':
        r5 = [0, 0, 0, 0, 0, 1, 0, 0]
    elif variant == 'two pairs modulo 243':
        r3 = [0, 0, 81, 81] + r3[4:]
    elif variant == 'one of the four moved modulo 243':
        r3 = [0, 0, 0, 81] + r3[4:]
    return mk(r3, r5)


VAR = ['plain', 'two pairs modulo 5', 'a pair parted modulo 5', 'two pairs modulo 243', 'one of the four moved modulo 243']
KS = {'(2,2,2) at level 5': mk([0, 0, 81, 81, 162, 162], [0] * 6),
      '(2,2,2) at level 3, pairs parted above': mk([0, 81, 9, 9, 18, 18], [0, 1, 0, 0, 2, 3]),
      '(3,3), split level 4, level 5': mk([0, 81, 162, 27, 108, 189], [0] * 6),
      '(3,3), split level 3, level 4, parted modulo 5': mk([0, 27, 54, 9, 36, 63], [0, 0, 0, 1, 1, 1]),
      '(4,1,1) at level 3 with 5': mk([0, 0, 0, 0, 9, 18], [1, 2, 3, 4, 0, 0]),
      '(4,1,1) at level 5 with 5': mk([0, 0, 0, 0, 81, 162], [1, 2, 3, 4, 0, 0]),
      '(3,3), split level 2 (not in one class modulo 9), level 5': mk([0, 81, 162, 3, 84, 165], [0] * 6)}
res = Counter()
for kname, K in KS.items():
    pk = profile(K, n)
    check_class(pk, stats)
    assert pk.O, kname
    vals = Counter()
    for v1, v2 in itertools.product(VAR, repeat=2):
        ps = [profile(eight(1, v1), n), profile(eight(3, v2), n), pk]
        check_class(ps[0], stats)
        check_class(ps[1], stats)
        cnt, F, Gm, E = check_triple(ps, stats, tag='r2built')
        assert cnt == 16192 or cnt <= 16096
        vals[cnt] += 1
    print("K %-58s 3-split %s, split level %s, level of O %s: counts over the 25 pairs of variants: %s"
          % (kname, pk.split, pk.j, pk.Olevels, dict(sorted(vals.items()))))
print("in the setting of R2 (formula asserted), by the 3-split of K:", dict(stats['R2']),
      "; (4,1,1) with the value of the formula at 3^b as well:", dict(stats['R2eq']))
print("ALL ASSERTIONS HELD; triples:", dict(stats['triples']))
