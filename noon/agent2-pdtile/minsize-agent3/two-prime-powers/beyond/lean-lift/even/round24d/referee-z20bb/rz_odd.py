"""Referee's built multisets with classes of ODD sizes at the split level under (H10): signings of
Y(C) = S'(C) and Z_II(C) none of whose pairs of classes is of the kind E, with |D| = 8 (the hypothesis of Z2)
and with the sizes (10,4,4,2) (no class of three).  They break no bound (odd rows have at most 30688), but
they show that the short sentences on the new kind need "three classes of even sizes"."""
from rz_lib import analyse


def crt(r3, r25):
    for x in range(75):
        if x % 3 == r3 and x % 25 == r25:
            return x


O1 = [crt(0, 0), crt(0, 5), crt(0, 10), crt(0, 15), crt(0, 20), crt(0, 0), crt(1, 0), crt(2, 0)] \
    + [crt(1, 1)] * 4 + [crt(2, 2)] * 4 + [crt(0, 3)] * 4
O3 = [crt(0, 0), crt(0, 5), crt(0, 10), crt(0, 15), crt(0, 20), crt(0, 0), crt(1, 0), crt(2, 0), crt(0, 5), crt(0, 5)] \
    + [crt(1, 1)] * 4 + [crt(2, 2)] * 4 + [crt(0, 3)] * 2
# met by rz_search.py (seed 2): D five and five in two classes of C, sizes (10,4,3,3), 3-split (9,7,4)
for name, n, B in (('O1: |D| = 8, sizes (8,4,4,4), built by hand', 75, O1), ('O3: sizes (10,4,4,2), built by hand', 75, O3)):
    r = analyse(B, n, 1)
    ws = sorted(set(e for (_, _, w, _) in r['info'] for e in w))
    print(name, sorted(B), 'on Z_%d' % n, ': 3-split', r['split'], 'sizes modulo 5', r['sizes5'], '|Z| =', r['Z'], 'E =', r['E'],
          '|Z_III| =', r['ZIII'], '|Y| =', r['Y'], 'of them with a pair of the kind E:', r['YE'], 'with none:', r['Ynew'],
          'witness e:', ws, 'violations:', r['viol'])

# N: an even row with the sizes (10,4,4,2): signings of N'(C) that are bad at 25 and not of the kind E
# (so Z20's Proposition N has no like under (H10) in the form "every signing of N'(C) is of the kind E")
import numpy as np
from rz_lib import Counter


def crt75(r3, r25):
    for x in range(75):
        if x % 3 == r3 and x % 25 == r25:
            return x


NB = [crt75(t % 3, r) for t, r in enumerate([0, 0, 5, 5, 10, 10, 15, 15, 20, 20])] + [crt75(0, 1)] * 4 + [crt75(1, 2)] * 4 + [crt75(2, 3)] * 2
ct = Counter(NB, 75)
notf0 = ~ct.has(1)
n5 = (ct.has(5) | ct.has(25)) & notf0
print('N: sizes (10,4,4,2), D = (2,2,2,2,2) modulo 25:', sorted(NB), 'on Z_75: signings outside sum 0 that are bad at 5 or 25:',
      int(n5.sum()), '; of them bad at 25:', int((ct.has(25) & notf0).sum()), '(no divisor of 75 above 1 is prime to 15: none is of the kind E)')

# planted controls: Z20's Fact 8 (a) and (c), which satisfy Z20's (H) and not (H10): the checks must fire
CTRL = [('control: Z20 Fact 8 (a)', 14175, [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]),
        ('control: Z20 Fact 8 (c)', 14175, [261, 978, 978, 1677, 1677, 2115, 2430, 3027, 3027, 4375, 5931, 6076, 8346, 8750, 9078, 9078, 10451, 10620, 10935, 14016])]
for name, n, B in CTRL:
    r = analyse(B, n, 1, relax=True)
    print(name, 'split', r['split'], 'sizes modulo 5', r['sizes5'], '|Z| =', r['Z'], 'E =', r['E'], '|Z_III| =', r['ZIII'], '|Y_E| =', r['YE'],
          'not of the kind E:', r['Ynew'], 'violations listed:', sorted(set(r['viol'])))
