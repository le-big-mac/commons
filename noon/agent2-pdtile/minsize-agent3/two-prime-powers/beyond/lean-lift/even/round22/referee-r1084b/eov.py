# A multiset of the row on Z_105 with a signing that lies in E and in N'(B) (three equal class sums 4, bad at 35):
# so "a count at level 1 is 705432 + 100800 + |S' u N'|" is not true of every multiset of the row.
# Built by the referee: modulo 7 one class T of sixteen and six single elements; the single elements in one class a
# modulo 5; T has four elements in a and three in each other class modulo 5.
import numpy as np
import rf_lib as L

def el(c3, c5, c7):
    for x in range(105):
        if x % 3 == c3 and x % 5 == c5 and x % 7 == c7:
            return x

X = [el(0, 1, 0)] * 3 + [el(0, 2, 0)] * 3 + [el(0, 3, 0)] * 3 + [el(0, 0, 0)]
Y = [el(1, 0, 0)] * 3 + [el(1, 4, 0)] * 3 + [el(1, 0, 5), el(1, 0, 6)]
Z = [el(2, 0, 1), el(2, 0, 2), el(2, 0, 3), el(2, 0, 4)]
B = sorted(X + Y + Z)
P = L.pieces22(B, 105)
assert P['sizes'] == (10, 8, 4)
EN = P['E'] & P['Np']
tot = int(P['bad'].sum())
SN = int((P['Sp'] | P['Np']).sum())
print(f'Z_105 {B}: split {P["sizes"]}; bad {tot}; E {int(P["E"].sum())}, S\' {int(P["Sp"].sum())}, N\' {int(P["Np"].sum())}, '
      f'|S\' u N\'| {SN}; signings in E and in N\': {int(EN.sum())}; 705432 + 100800 + |S\' u N\'| = {705432 + 100800 + SN}, '
      f'which is {"EQUAL to" if 705432 + 100800 + SN == tot else "NOT"} the count {tot}; first bad at {P["first"]}')
if EN.any():
    i = int(np.nonzero(EN)[0][0])
    eps = [1 if (i >> t) & 1 else -1 for t in range(22)]
    print('   one such signing (elements with +):', [B[t] for t in range(22) if eps[t] > 0], '(elements with -):', [B[t] for t in range(22) if eps[t] < 0],
          '; class sums', int(P['sx'][i]), int(P['sy'][i]), int(P['sz'][i]),
          '; bad at', [d for d in L.divisors(105) if L.bad_at(B, d)[i]])
