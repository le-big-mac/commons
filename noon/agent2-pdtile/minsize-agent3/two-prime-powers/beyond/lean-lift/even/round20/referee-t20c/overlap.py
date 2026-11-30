# Referee's second look: in the multiset of Remark III, how many signings lie in one, two, three of the four pieces
# E, S' (the rest of II outside F_0), III outside F_0, N' (exact, cnt20c)
import numpy as np
import cnt20c as C
B = [1647, 1647, 1656, 1656, 2133, 2133, 2988, 2988, 3654, 3654, 5580, 5580, 6300, 6300, 8172, 8172, 1, 1, 2, 2]; n = 8505
j0, classes = C.split(B, n)
F0 = C.badmask(B, 1); N = np.zeros_like(F0); II = np.zeros_like(F0); III = np.zeros_like(F0)
for d in C.divisors(n):
    v = C.v3(d); mk = C.badmask(B, d)
    if v < j0: N |= mk
    elif v == j0: II |= mk
    else: III |= mk
s = [C.classsum(B, c) for c in classes]
eq = (s[0] == s[1]) & (s[1] == s[2])
E = eq & (s[0] != 0) & II; Sp = II & ~F0 & ~eq; IIIo = III & ~F0; Np = N & ~F0
mult = E.astype(np.int8) + Sp + IIIo + Np
print('first split', tuple(len(c) for c in classes), 'at level', j0, '; E', int(E.sum()), 'S\'', int(Sp.sum()), 'III outside F_0', int(IIIo.sum()), 'N\'', int(Np.sum()),
      '; sum of the four', int(E.sum() + Sp.sum() + IIIo.sum() + Np.sum()), '; union', int((mult > 0).sum()))
print('signings in exactly 1, 2, 3, 4 pieces:', [int((mult == k).sum()) for k in (1, 2, 3, 4)])
print('in two pieces, by pair: E and III', int((E & IIIo).sum()), '; E and N\'', int((E & Np).sum()), '; S\' and III', int((Sp & IIIo).sum()), '; S\' and N\'', int((Sp & Np).sum()), '; III and N\'', int((IIIo & Np).sum()))
