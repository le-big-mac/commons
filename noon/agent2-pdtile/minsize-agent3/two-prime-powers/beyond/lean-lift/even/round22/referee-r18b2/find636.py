# find636.py SEED SECONDS -- the record's eleven pairs with their residues modulo 243, 7 and 11 kept and the classes
# modulo 5 laid anew so that P and P' lie in the class of six (with one pair of C) and the eight other pairs of C make
# the four classes of four: all 945 lays in a random order, as far as the time goes.  Theorem R22 (ii): at most 130636
# when C has 3-split (6,6,6) (it has, the residues modulo 243 are the record's); "which occurs".
import sys, time, random
from row22 import pieces
from gen import crt

SEED = int(sys.argv[1]); SECONDS = float(sys.argv[2])
rng = random.Random(SEED)
RECORD = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
n = 93555
r0 = pieces([p for p in RECORD for _ in range(2)], n)
pv, qv = r0['P'][0], r0['Pp'][0]
cp = [p for p in RECORD if p not in (pv, qv)]


def pairings(items):
    if not items:
        yield []
        return
    a = items[0]
    for i in range(1, len(items)):
        rest = items[1:i] + items[i + 1:]
        for pr in pairings(rest):
            yield [(a, items[i])] + pr


lays = []
for keep in range(9):
    others = [j for j in range(9) if j != keep]
    for pr in pairings(others):
        lays.append((keep, pr))
assert len(lays) == 945
rng.shuffle(lays)
t0 = time.time()
hist = {}
done = 0
first = None
for keep, pr in lays:
    if time.time() - t0 > SECONDS:
        break
    lab = {keep: 0}
    for t, (a, b) in enumerate(pr):
        lab[a] = t + 1
        lab[b] = t + 1
    newpairs = [crt(pv % 18711, 18711, 0, 5), crt(qv % 18711, 18711, 0, 5)]
    newpairs += [crt(cp[j] % 18711, 18711, lab[j], 5) for j in range(9)]
    B = [p for p in newpairs for _ in range(2)]
    res = pieces(B, n)
    done += 1
    key = (res['BAD'], res['S'], res['XW'], res['NP'])
    hist[key] = hist.get(key, 0) + 1
    if res['BAD'] > 130636:
        print('ABOVE 130636', res['BAD'], newpairs, flush=True)
    if res['BAD'] == 130636 and first is None:
        first = newpairs
        print('FIRST with 130636: pairs', newpairs, {k: v for k, v in res.items() if k in ('BAD', 'T', 'S', 'W', 'XW', 'NP', 'E', 'total')}, flush=True)
print('lays counted: %d of 945' % done)
for key in sorted(hist, reverse=True):
    print('(BAD, S, X_W, N\') =', key, ':', hist[key])
