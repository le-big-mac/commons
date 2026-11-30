# t_named.py -- referee: the brief's multiset and its reductions, counted exactly from the definition.
import time
import rt19 as R
import chk19

B0 = [2152150, 4304300, 636636, 3435432, 1384383, 4183179, 2335620, 1458030, 76560, 3230010, 4430925, 1474830,
      3053655, 3246810, 700245, 2550765, 2121480, 4708065, 3015375]
N0 = 4849845
EXPECT = {4849845: 65526, 255255: 65526, 285285: 65520, 373065: 65452, 440895: 65258, 15015: 65520}

t0 = time.time()
for n in (4849845, 255255, 4849845 // 17, 4849845 // 13, 4849845 // 11, 15015, 4849845 // 7, 4849845 // 5,
          105, 3 * 5 * 7 * 11, 3 * 5 * 7 * 13, 3 * 5 * 7 * 17, 3 * 5 * 7 * 19, 3 * 5 * 7 * 11 * 17, 3 * 5 * 7 * 13 * 17,
          3 * 5 * 7 * 11 * 19, 3 * 5 * 7 * 13 * 19, 3 * 5 * 7 * 11 * 13 * 19, 3 * 5 * 7 * 17 * 19):
    assert N0 % n == 0
    B = [b % n for b in B0]
    rec = chk19.check(B, n)
    if n in EXPECT:
        assert rec['count'] == EXPECT[n], (n, rec['count'])
    print('modulus %d = %s: %d bad signings; setting M: %s; |Z_q| = %s; union of the Z_q: %s; conditions: %s'
          % (n, '*'.join('%d' % p for p in sorted(R.factor(n))), rec['count'], rec['M'], rec.get('Z'), rec.get('u4'),
             {k: v for k, v in rec.get('cond', {}).items()}))
    print('    by the least divisor:', dict(sorted(rec['least'].items())))
st = R.read(B0, N0)
print('read from the multiset: S_3 = %s, S_5 = %s, S_7 = %s' % tuple(sorted(st['S'][p]) for p in (3, 5, 7)))
for q in (11, 13, 17, 19):
    a, sg, Tp, Up = st['Q'][q]
    print('  level of %d: %d; single elements: %d; T-pieces: %s; U-pieces: %s' % (q, a, len(sg), [sorted(t) for t in Tp], [sorted(u) for u in Up]))
print('seconds: %d' % (time.time() - t0))
