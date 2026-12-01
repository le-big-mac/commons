# Referee, second look: the author's multiset on Z_8505 of Remark E2 (one level below, Y laid out by 7), counted whole by my counter
from rowlib import *
def crt(mods, res):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        mm = n // q
        x = (x + r * mm * pow(mm, -1, q)) % n
    return x
n = 2835
X = [crt([81, 5, 7], [a, t, 0]) for a, t in zip([0, 9, 18, 3, 6], range(5)) for _ in (0, 1)]
Y = [crt([81, 5, 7], [t, 0, sec]) for t in range(3) for sec in (0, 1)]
Z = [crt([81, 5, 7], [a, 0, 0]) for a in (0, 27, 54) for _ in (0, 1)]
B = [(3 * b) % (3 * n) for b in X] + [(3 * b + 1) % (3 * n) for b in Y] + [(3 * b + 2) % (3 * n) for b in Z]
o = pieces(B, 3 * n, check=False)
print("Remark E2's multiset on Z_%d: %s: III outside F_0 %d, III° %d, N' %d, bad %d" % (3 * n, sorted(B), o['III'], o['IIIo'], o['Np'], o['bad']))
