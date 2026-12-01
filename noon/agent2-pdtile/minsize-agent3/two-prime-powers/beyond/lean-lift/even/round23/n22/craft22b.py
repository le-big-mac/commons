"""N22: three more built multisets.  (1) Z_55: one full group (6,4,4,4,4) at 5 and (2^11) at 11 (Lemma N22 (e): 7694).
(2) the multiset of section 36 (836512 bad signings on Z_2835) given residues modulo 11 with every class twice: all bad
signings on Z_31185, and its N'.  (3) the same with two full groups (1^11), (1^11) at the second level of 11 is not
counted here (the modulus 2835 * 121 has 60 divisors; (2) is enough for the point)."""
import random
import cnt22, build22
rng = random.Random(5)
for k in range(3):
    B, n = build22.build([build22.from_sizes((6, 4, 4, 4, 4), 5, rng), build22.from_sizes((2,) * 11, 11, rng)], [5, 11])
    res, bs = cnt22.analyse(B, n); print('E55-%d' % k, 'n =', n, 'B =', B, {k2: v for k2, v in res.items() if k2 != 'live'}); assert res['Nprime'] == 7694 and res['a'] == 2
B0 = [104, 104, 752, 752, 827, 827, 1201, 1201, 1223, 1223, 1757, 1757, 2000, 2000, 2249, 2249, 2706, 2706, 2708, 2708, 2780, 2780]
c0 = cnt22.count_all(B0, 2835); assert c0 == 836512
for k in range(2):
    l11 = build22.from_sizes((2,) * 11, 11, rng)
    B = sorted(build22.crt([b, r], [2835, 11]) for b, r in zip(B0, l11)); n = 2835 * 11
    assert sorted(b % 2835 for b in B) == B0
    c = cnt22.count_all(B, n); res, bs = cnt22.analyse(B, n)
    print('S36x11-%d' % k, 'n =', n, 'B =', B, ' all bad signings:', c, ' N\' =', res['Nprime'], ' (a) =', res['a'], flush=True)
    assert res['Nprime'] == 8206
print('all asserted')
