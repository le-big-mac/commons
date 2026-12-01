# big25.py SEED SECONDS -- a built family OUTSIDE the six lists, to probe (H): B one full group (10,4,4,2,2) or
# (10,6,2,2,2) at level 1 of 5 whose class of ten is one full group (2,2,2,2,2) at level 2 (five pairs with five
# different residues modulo 25), on Z_(243*25*7*11); residues modulo 243, 7, 11 are the record's, the classes modulo 5
# are laid at random with P, P' a class of four, inside the class of ten, or anywhere.
import sys, time, random
from row22 import pieces, list5
from rlib import Count
from gen import crt

SEED = int(sys.argv[1]); SECONDS = float(sys.argv[2])
rng = random.Random(SEED)
RECORD = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
NU = {(10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134}
n0 = 93555
r0 = pieces([p for p in RECORD for _ in range(2)], n0)
pv, qv = r0['P'][0], r0['Pp'][0]
cp = [p for p in RECORD if p not in (pv, qv)]
n = 243 * 25 * 7 * 11
stats = {}
count = 0
fails = 0


def mx(key, val, info=None):
    if key not in stats or val > stats[key][0]:
        stats[key] = (val, info)


t0 = time.time()
while time.time() - t0 < SECONDS:
    s = rng.choice([(10, 4, 4, 2, 2), (10, 4, 4, 2, 2), (10, 6, 2, 2, 2)])
    # classes in pairs: ten = 5 pairs (label 0), then the others
    if s == (10, 4, 4, 2, 2):
        slots = [0] * 5 + [1] * 2 + [2] * 2 + [3] + [4]
    else:
        slots = [0] * 5 + [1] * 3 + [2] + [3] + [4]
    mode = rng.choice(['four', 'four', 'ten', 'any'])
    order = list(range(9))
    rng.shuffle(order)
    if mode == 'four' and s == (10, 4, 4, 2, 2):
        lab = {'P': 1, 'Q': 1}
        rest = [0] * 5 + [2] * 2 + [3] + [4]
    elif mode == 'ten':
        lab = {'P': 0, 'Q': 0}
        rest = slots[2:]
    else:
        sl = slots[:]
        rng.shuffle(sl)
        lab = {'P': sl[0], 'Q': sl[1]}
        rest = sl[2:]
    rng.shuffle(rest)
    labs = [lab['P'], lab['Q']] + rest
    vals = [pv, qv] + cp
    # second digits: the pairs of the class 0 get different digits (as far as they go)
    digs = list(range(5))
    rng.shuffle(digs)
    k0 = 0
    pairs = []
    perm7 = list(range(11))
    if rng.random() < 0.3:
        sub = perm7[2:]
        rng.shuffle(sub)
        perm7 = perm7[:2] + sub
    for j, (v, l) in enumerate(zip(vals, labs)):
        if l == 0:
            d = digs[k0 % 5]
            k0 += 1
        else:
            d = rng.randrange(5) if rng.random() < 0.3 else 0
        x = crt(v % 243, 243, l + 5 * d, 25)
        x = crt(x, 243 * 25, vals[perm7[j]] % 7, 7)
        x = crt(x, 243 * 25 * 7, v % 11, 11)
        pairs.append(x)
    B = [p for p in pairs for _ in range(2)]
    try:
        res = pieces(B, n)
    except AssertionError:
        continue
    count += 1
    i, s5 = list5(B, n)
    XW = res['XW']
    xC = max(0, XW - 8432)
    h = res['S'] + 4 * xC + res['NP']
    key = '%s P,P\' %s' % (s5, mode)
    mx('(H) S + 4 x_C + N\' ' + key, h, (res['S'], XW, res['NP'], res['BAD'], pairs))
    mx('BAD ' + key, res['BAD'], pairs)
    mx('N\' ' + key, res['NP'])
    mx('S ' + key, res['S'])
    if h > 10254:
        print('HYPFAIL', h, s5, pairs, flush=True)
    if res['BAD'] > 131498:
        print('RECORD', res['BAD'], pairs, flush=True)
    if s5 in NU and res['NP'] > NU[s5]:
        fails += 1
        print('FAIL N22 (b)', res['NP'], s5, pairs, flush=True)
    if res['S'] > 3812 or xC > 172 or res['BAD'] > 121244 + h:
        fails += 1
        print('FAIL R22 (i) or (iv+)', res['S'], XW, s5, pairs, flush=True)
    # the referee's (E2): a pair inside the class of ten of (10,4,4,2,2) or (10,6,2,2,2): |S| <= 1920 resp. 1808
    if mode == 'ten' and s5 in NU:
        cap = 1920 if s5 == (10, 4, 4, 2, 2) else 1808
        if res['S'] > cap:
            fails += 1
            print('FAIL MINE (E2)', res['S'], s5, pairs, flush=True)
print('SUMMARY big25 seed %d seconds %d: multisets %d, failures %d' % (SEED, SECONDS, count, fails))
for key in sorted(stats):
    print(key, stats[key][0], '' if stats[key][1] is None else stats[key][1])
