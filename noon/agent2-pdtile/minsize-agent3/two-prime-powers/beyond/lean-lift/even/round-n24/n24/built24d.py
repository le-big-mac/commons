"""N24: two more built multisets, each expectation ASSERTED: (1) the level of 7 with ((18,1^6); 0) and the nineteen elements of
its class of eighteen with one single element as (15,1,1,1,1) modulo 5: |N_7| = 12870 (the second number of Lemma C24 (7));
(2) the structure of Lemma O24, two full groups (1^5) and (15,1^4) at the second level of 5, with the record's lists at 7 and 11."""
import random
import cnt24
from build24 import from_sizes, two_level, build, show
rng = random.Random(2413)
c7 = rng.sample(range(7), 7); l7 = [c7[0]] * 18 + c7[1:]
c5 = rng.sample(range(5), 5); l5 = [c5[0]] * 14 + c5[1:] + [c5[0]] * 6
B, n = build([l5, l7], [5, 7]); r = show('C7-18', B, n); assert r['N7'] == 12870 and r['Nprime'] == 12870 and r['pure5'] == 0 and r['pure7'] == 0
for k in range(2):
    B, n = build([two_level((19, 5), {0: (15, 1, 1, 1, 1), 1: (1, 1, 1, 1, 1)}, 5, rng), from_sizes((4, 4, 4, 4, 4, 2, 2), 7, rng), from_sizes((4,) + (2,) * 10, 11, rng)], [25, 7, 11])
    r = show('O24-%d' % k, B, n); assert r['pure5'] == 12870 and r['a'] == 2056 and 12870 + 2056 <= r['Nprime'] <= 14946
print('all asserted')
