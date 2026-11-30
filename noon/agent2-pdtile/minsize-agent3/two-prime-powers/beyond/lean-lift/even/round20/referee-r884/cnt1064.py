# by-product for the row (10,6,4): the brief's multiset on Z_2835, lifted to Z_14175 = Z_(81*25*7) so that its class of ten modulo 5
# is five pairs in five classes modulo 25 (the other classes of 5 stay in one class modulo 25 each)
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r884')
from reflib import *
B0 = [571, 656, 777, 822, 1061, 1111, 1651, 1833, 2109, 2430]
t0 = time.time()
r = pieces(sorted(B0 + B0), 2835)
print('the brief\'s multiset on Z_2835:', {k: v for k, v in r.items() if k in ('split', 'total', 'out', 'Np', 'III', 'E', 'S', 'SuN', 'bydiv', 'cover')}, round(time.time() - t0, 1), flush=True)
cls5 = {}
for b in B0: cls5.setdefault(b % 5, []).append(b)
print('classes modulo 5:', {k: len(v) * 2 for k, v in cls5.items()})
big = [v for v in cls5.values() if len(v) == 5][0]
def lift(b, want25):
    for t in range(5):
        x = b + 2835 * t
        if x % 25 == want25: return x
B1 = []
for b in B0:
    if b in big: want = b % 5 + 5 * big.index(b)
    else: want = b % 5
    B1.append(lift(b, want))
B = sorted(B1 + B1)
print('lifted multiset on Z_14175:', B, 'classes modulo 25:', sorted([sum(1 for b in B if b % 25 == c) for c in set(x % 25 for x in B)], reverse=True))
t0 = time.time()
r = pieces(B, 14175)
print('Z_14175:', {k: v for k, v in r.items() if k in ('split', 'j0', 'total', 'out', 'Np', 'III', 'E', 'S', 'SuN', 'bydiv', 'cover')}, round(time.time() - t0, 1))
