# swap7.py -- the record with the residues modulo 7 of P' and of one other pair exchanged, so that P and P' lie in two
# different classes modulo 7 (each still inside a class of four, or P' in a class of two).  Remark R22' (3) says that
# 131498 needs each of P, P' inside a class of four of 7; the text leaves open whether two different classes will do.
from row22 import pieces, list5
from gen import crt

RECORD = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
n = 93555
r0 = pieces([p for p in RECORD for _ in range(2)], n)
pv, qv = r0['P'][0], r0['Pp'][0]
cls7 = {}
for p in RECORD:
    cls7.setdefault(p % 7, []).append(p)
print('classes modulo 7 (pairs):', {k: v for k, v in sorted(cls7.items())}, 'P', pv, 'P\'', qv)
for x in RECORD:
    if x in (pv, qv):
        continue
    new = []
    for p in RECORD:
        if p == qv:
            new.append(crt(p % (n // 7), n // 7, x % 7, 7))
        elif p == x:
            new.append(crt(p % (n // 7), n // 7, qv % 7, 7))
        else:
            new.append(p)
    B = [p for p in new for _ in range(2)]
    res = pieces(B, n)
    size_x = 2 * len(cls7[x % 7])
    print('P\' exchanged modulo 7 with the pair %d (whose class modulo 7 has %d elements): BAD %d = T %d + S %d + W %d + N\' %d; E(B) %d; list of 5 %s; classes modulo 7 %s' % (
        x, size_x, res['BAD'], res['T'], res['S'], res['W'], res['NP'], res['E'], list5(B, n),
        sorted([sum(1 for b in B if b % 7 == t) for t in range(7)], reverse=True)))
