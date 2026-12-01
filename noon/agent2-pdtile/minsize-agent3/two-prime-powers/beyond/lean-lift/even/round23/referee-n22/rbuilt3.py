# Referee: counts for the offered sharpening (|A| <= |A_7| + 2 for the five structures of 7).
import random
import rcount as rc, rcheck as ck
rnd = random.Random(11)
ID = list(range(22))
def perm():
    p = ID[:]; rnd.shuffle(p); return p
for s7, v in ck.FIVE7.items():
    # with beta: 13 ((10,1^12);0), 11 (12,1^10) whose class of twelve is the set of the single elements of 13
    p = perm()
    res = {7: ck.by_sizes(s7, perm(), 7, rnd), 13: ck.by_sizes((1,) * 12 + (10,), p, 13, rnd), 11: ck.by_sizes((12,) + (1,) * 10, p, 11, rnd)}
    B = ck.crt(res, 1001); r = ck.check(B, 1001)
    print('7:', s7, 'with (beta) on Z_1001: A =', r['A'], 'Aq =', dict(sorted(r['Aq'].items())), flush=True)
    assert r['A'] == v + 2
    # with (6,4,4,4,4) at 5 and (2^11)
    res = {5: ck.by_sizes((6,4,4,4,4), perm(), 5, rnd), 7: ck.by_sizes(s7, perm(), 7, rnd), 11: ck.by_sizes((2,) * 11, perm(), 11, rnd)}
    B = ck.crt(res, 385); r = ck.check(B, 385)
    print('   (6,4,4,4,4) at 5,', s7, 'at 7, (2^11) at 11 on Z_385: Nprime =', r['Nprime'], flush=True)
    assert r['Nprime'] == 7692 + v + 2
print('asserted: A = |A_7| + 2 and Nprime = 7692 + |A_7| + 2 for each of the five')
# the short form of S22 (ii) without "live": (2^11) at level 1 of 11 on Z_121 with the pairs not split modulo 121
B = [j + 11 * ((3 * j) % 11) for j in range(11) for _ in range(2)]
bad = rc.all_bad(B, 121)
print('(2^11) on Z_121, the pairs not split modulo 121: live levels of 11:', rc.live_levels(B, 121), '; signings bad at 121:', 2 * len(bad[121]),
      '; of them with sum 0:', 2 * int(rc._f0mask[22][bad[121]].sum()), '; bad at 11:', 2 * len(bad[11]))
assert 2 * len(bad[121]) == 2048
