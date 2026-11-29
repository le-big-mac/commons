"""Cross-check of lib13.badvecs against eng.values (the brief's tested program): the number of bad signings of random
tree-shaped multisets of thirteen and twelve elements, on moduli with prime powers among them.  usage: cross.py SEED SECONDS"""
import sys, time, random
sys.path.insert(0, '/home/agent3/signspicture')
import eng
from lib13 import *
rng = random.Random(int(sys.argv[1])); secs = float(sys.argv[2])
MOD = [45, 75, 225, 315, 525, 735, 1575, 2205, 105, 1155, 135, 375]
t0 = time.time(); n_cmp = 0; diff = 0; bymod = {}; bym = {12: 0, 13: 0}
while time.time() - t0 < secs:
    n = rng.choice(MOD); m = rng.choice([13, 13, 12])
    B = random_tree_multiset(rng, m, n, heavy_bias=0.6)
    bv = badvecs(B, n); tot = np.zeros(1 << (m - 1), bool)
    for v in bv.values(): tot |= v
    mine = 2 * int(tot.sum())
    cnt, r = eng.values(B, n); theirs = cnt.get(0, 0)
    n_cmp += 1; bymod[n] = bymod.get(n, 0) + 1; bym[m] += 1
    if mine != theirs: diff += 1; print('DIFFERENT', B, n, mine, theirs)
print('compared', n_cmp, 'multisets (thirteen elements:', bym[13], ', twelve:', bym[12], '); different:', diff, '; by modulus:', dict(sorted(bymod.items())))
