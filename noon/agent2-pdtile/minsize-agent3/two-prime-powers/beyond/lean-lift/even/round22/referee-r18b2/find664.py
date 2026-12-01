# find664.py SEED SECONDS -- second look: the record's eleven pairs with their residues modulo 243, 7 and 11 kept and
# the classes modulo 5 laid anew at random as (6,6,4,4,2) (three, three, two, two pairs and one pair), P and P' where
# the lay puts them.  Lemma H22 (b+): at most 130886 under this list.
import sys, time, random
from row22 import pieces, list5
from gen import crt

SEED = int(sys.argv[1]); SECONDS = float(sys.argv[2])
rng = random.Random(SEED)
RECORD = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
n = 93555
t0 = time.time()
hist = {}
done = 0
slots = [0] * 3 + [1] * 3 + [2] * 2 + [3] * 2 + [4]
while time.time() - t0 < SECONDS:
    sl = slots[:]
    rng.shuffle(sl)
    pairs = [crt(p % 18711, 18711, l, 5) for p, l in zip(RECORD, sl)]
    B = [p for p in pairs for _ in range(2)]
    res = pieces(B, n)
    assert list5(B, n)[1] == (6, 6, 4, 4, 2)
    done += 1
    p5 = res['P'][0] % 5; q5 = res['Pp'][0] % 5
    size = {l: 2 * sl.count(l) for l in range(5)}
    case = ('P and P\' one class of %d' % size[p5]) if p5 == q5 else 'P, P\' in classes of %d and %d' % tuple(sorted((size[p5], size[q5])))
    key = (case, res['BAD'])
    hist[key] = hist.get(key, 0) + 1
    if res['BAD'] > 130886:
        print('ABOVE 130886', res['BAD'], pairs, flush=True)
print('lays counted: %d' % done)
best = {}
for (case, bad), k in hist.items():
    if case not in best or bad > best[case][0]:
        best[case] = (bad, k)
for case in sorted(best):
    print(case, ': largest', best[case][0], '(', best[case][1], 'lays ); lays of this case:', sum(k for (c, b), k in hist.items() if c == case))
