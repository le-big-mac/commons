"""check of lib19.count: the brief's two multisets (nineteen and seventeen elements), and random multisets on small
moduli against the Kronecker-product counter of ref17.py (the seventeen-element text's lib17.py, unchanged)."""
import sys, time, random
import numpy as np
import lib19, ref17
t0 = time.time()
B19 = [2152150, 4304300, 636636, 3435432, 1384383, 4183179, 2335620, 1458030, 76560, 3230010, 4430925, 1474830, 3053655, 3246810, 700245, 2550765, 2121480, 4708065, 3015375]
tot, byd = lib19.count(B19, 4849845, detail=True)
print('the brief\'s nineteen on Z_4849845:', tot, 'by the least divisor:', byd, ' seconds %.0f' % (time.time() - t0), flush=True)
assert tot == 65526
t0 = time.time(); tot2 = lib19.count([b % 255255 for b in B19], 255255); print('reduced modulo 255255:', tot2, ' seconds %.0f' % (time.time() - t0), flush=True)
assert tot2 == 65526
B17 = [241605, 88011, 24585, 68565, 248460, 112710, 65065, 159450, 53592, 133595, 43428, 91845, 249249, 192045, 189615, 223650, 111825]
tot3 = lib19.count(B17, 255255); print('the seventeen of the earlier text on Z_255255:', tot3); assert tot3 == 17394
rng = random.Random(int(sys.argv[1])); n_cmp = 0; t0 = time.time()
while time.time() - t0 < float(sys.argv[2]):
    n = rng.choice([45, 75, 105, 135, 225, 315, 525, 675, 735, 945, 1155, 1575, 3465, 2205, 405, 1125, 5775])
    m = rng.randint(4, 13)
    if rng.random() < 0.5: B = [rng.randrange(n) for _ in range(m)]
    else: B = ref17.random_tree_multiset(rng, m, n)
    f = lib19.first_bad(B, n); ref = ref17.badvecs(B, n)
    for d in lib19.divisors(n):
        mine = np.zeros(len(f), bool); mine[lib19.bad_at(B, d)] = True
        assert (mine == ref[d]).all(), (B, n, d)
    n_cmp += 1
print('random multisets of 4 to 13 elements compared with ref17.badvecs, divisor by divisor, all signings:', n_cmp, 'equal in every one')
