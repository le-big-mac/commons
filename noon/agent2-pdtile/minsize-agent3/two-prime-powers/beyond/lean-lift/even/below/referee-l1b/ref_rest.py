# What Statement 7 (a), (b) need at 103 <= r <= 199 beyond my plain listing (kappa <= 100):
# the patterns with kappa+ > 100 add at most 7.7*2^(-100/3)*(1/2)/c_r to U(r)/M(r) (Statement 5 (c); their factor is (1/2)/c_r).
import json
from fractions import Fraction as Fr
from math import comb
def M(r): return comb(r, r // 2)
def cst(i): return Fr(M(i), 2 ** i) if i >= 1 else Fr(1, 2)
J = json.load(open('list-100.json'))
tal = {}
for k, c in J['tally'].items():
    kk, need = (int(x) for x in k.split(','))
    if kk <= 100: tal[(kk, need)] = c
tail100 = Fr(77, 10) * Fr(7937006, 10 ** 7) / 2 ** 33      # 7.7 * 2^(-100/3), rounded up
U = {}
for line in open('u-own-10001.tsv'):
    a = line.split('\t'); U[int(a[0])] = int(a[1])
C0 = Fr(190110, 10 ** 6)
worst = None; fails = []; maxgap = 0
for r in range(103, 200, 2):
    cr = cst(r)
    near = sum(c * Fr(1, 2 ** (k - 1)) * cst(r - 2 * k + 2) for (k, need), c in tal.items() if need <= r) / cr
    upper = near + tail100 / (2 * cr)
    exact = Fr(U[r], M(r))
    assert near <= exact <= upper
    maxgap = max(maxgap, upper - near)
    cb = Fr(8494, 10 ** 4) if r < 151 else Fr(8292, 10 ** 4)
    for name, bound in (("1.2143", C0 + Fr(12143, 10 ** 4) / r), ("0.80, 10.4", C0 + Fr(8, 10) / r + Fr(104, 10) / (r * r)), ("(b)", C0 + cb / r)):
        room = bound - upper
        if room < 0: fails.append((r, name))
        if worst is None or room < worst[0]: worst = (room, r, name)
print(f"odd r = 103..199: listing (kappa+ <= 100) <= exact U/M (my count) <= listing + allowance at every r; largest allowance {float(maxgap):.3e}")
print(f"Statement 7 (a) both bounds and (b) (0.8494 below 151, 0.8292 from 151) against listing + allowance: fails {fails if fails else 'none'}; least room {float(worst[0]):.3e} at r = {worst[1]} ({worst[2]})")
