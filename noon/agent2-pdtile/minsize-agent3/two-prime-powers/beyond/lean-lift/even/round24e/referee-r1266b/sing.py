# Referee's recount of the author's six variants of single24.py (the multisets are built as that program says; counted by s24lib)
from s24lib import *
BEST = [489, 2919, 4866, 8025, 6075, 8262, 5833, 6823, 7543, 4673, 7778, 8048]      # X (six pairs), Y, Z on Z_8505
N = 42525
def lift(x, d2, r7=None):
    # the element of Z_42525 that is x modulo 1701 = 3^5 * 7, x mod 5 + 5 d2 modulo 25; r7 replaces the residue modulo 7
    m7 = x % 7 if r7 is None else r7
    return crt([x % 243, (x % 5) + 5 * d2, m7], [243, 25, 7])
P = lambda a, b: (a, b)
YZ = [P(0, 0), P(1, 1), P(2, 2), P(0, 0), P(3, 3), P(4, 4)]
VAR = {
 'pairs25': ([P(0, 0)] * 6 + YZ, None),
 'single25a': ([P(0, 0)] * 6 + [P(0, 1), P(1, 2), P(2, 3), P(3, 4), P(4, 0), P(0, 0)], None),
 'single25b': ([P(0, 0)] * 6 + [P(0, 1), P(0, 1), P(2, 2), P(0, 0), P(3, 3), P(4, 4)], None),
 'single25c': ([P(0, 1)] + [P(0, 0)] * 5 + YZ, None),
 'single7a': ([P(0, 0)] * 6 + YZ, [None, P(0, 3), None, P(3, 0), None, None, None, None, None, None, None, None]),
 'single7b': ([P(0, 0)] * 6 + YZ, [None] * 6 + [P(2, 1), None, None, None, P(1, 2), None]),
}
for name, (t25, r7) in VAR.items():
    B = []
    for i, x in enumerate(BEST):
        for w in (0, 1):
            B.append(lift(x, t25[i][w], None if (r7 is None or r7[i] is None) else r7[i][w]))
    j0, cl = split3(B, N)
    X, Y, Z = sorted(cl.values(), key=lambda v: -len(v))
    o = analyse(X, Y, Z, N)
    npairs = sum(1 for b in set(B) if B.count(b) == 2)
    print("%s: outside F_0 %d (in all %d): E %d, S' %d, III deg %d, N' %d; elements that stand twice: %d of 12; classes modulo 25: %s; every clause ASSERTED" % (
        name, o['tot'], o['all'], o['E'], o['S'], o['IIIo'], o['Np'], npairs, sorted([sum(1 for b in B if b % 25 == r) for r in set(b % 25 for b in B)], reverse=True)))
