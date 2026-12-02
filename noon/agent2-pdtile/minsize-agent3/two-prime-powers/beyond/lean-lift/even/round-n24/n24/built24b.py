"""N24: the thirteen heavy lists, each built on Z_1925 = Z_(25*7*11) with its largest class split modulo 25 (ten: (2,2,2,2,2);
twelve: (4,2,2,2,2); fourteen: (4,4,2,2,2); sixteen: (4,4,4,2,2)), every other class in one class modulo 25, one full group
(4,4,4,4,4,2,2) at 7 and one full group (4,2^10) at 11, the classes of 7 and 11 drawn at random.  For the nine lists whose
number Lemma N24 (b) calls attained the count is ASSERTED to be the number; for the four others the count is printed."""
import random
import cnt24, tab24
from build24 import from_sizes, two_level, build
rng = random.Random(2412)
SPLIT = {10: (2, 2, 2, 2, 2), 12: (4, 2, 2, 2, 2), 14: (4, 4, 2, 2, 2), 16: (4, 4, 4, 2, 2)}
ATT = [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4), (10, 4, 4, 4, 2), (6, 6, 6, 4, 2), (8, 6, 4, 4, 2), (10, 6, 4, 2, 2), (8, 6, 6, 2, 2), (8, 8, 4, 2, 2), (10, 8, 2, 2, 2),
       (12, 4, 4, 2, 2), (12, 6, 2, 2, 2), (14, 4, 2, 2, 2), (16, 2, 2, 2, 2)]            # the last four since the reports and the second looks (Proposition P24 (ii), (iii))
for s, (p, t, t2) in sorted(tab24.HEAVYNUM.items(), key=lambda kv: -sum(kv[1])):
    best = 0
    for k in range(3):
        l25 = two_level(s, {0: SPLIT[s[0]]} if s[0] >= 10 else {}, 5, rng)
        B, n = build([l25, from_sizes((4, 4, 4, 4, 4, 2, 2), 7, rng), from_sizes((4,) + (2,) * 10, 11, rng)], [25, 7, 11])
        r, bs = cnt24.analyse(B, n); best = max(best, r['Nprime'])
        assert r['a'] == 2056 and p <= r['pure5'] <= p + t and r['Nprime'] <= tab24.heavy_number(s)
        if s in ATT: assert r['Nprime'] == tab24.heavy_number(s), (s, r)
        else: assert r['pure5'] == p + t and r['Nprime'] == p + t + 2056, (s, r)        # t is met; the count is p + t + 2056
    print('heavy list %s on Z_1925: |N′| = %d, signings outside sum 0 bad at a power of 5: %d = %d + %d, (a) = %d; the number of Lemma N24 (b): %d%s  B = %s' % (tab24.short(s), r['Nprime'], r['pure5'], p, r['pure5'] - p, r['a'], tab24.heavy_number(s), ' (attained: asserted, three multisets)' if s in ATT else ' (a bound; the largest of three counts: %d)' % best, B), flush=True)
print('all asserted')
