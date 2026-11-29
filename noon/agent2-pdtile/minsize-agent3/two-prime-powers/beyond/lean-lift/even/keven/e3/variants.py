"""Two of the estimates by hand of section 7, each on one member, by the evaluator (all signings).
(c) fours in the classes R^5 of the first layer of the G-structure of depth 2 over {5} (Z_225);
(a) the two pairs of layer 2 of 3 put into the class a_5 as well (Z_45: chain of 3 of depth 2, one layer of 5)."""
from fractions import Fraction as Fr
from kev import analyse, crt, show
from fam import build

# (c)
L, sl = build(2, {5: 2}, 'G')
base = analyse(L, sl)[0]
sl4 = [(b, 4) if (b % 9 == 0 and b % 5 != 0) else (b, m) for b, m in sl]     # R^5_(1,c): = 0 mod 9, not 0 mod 5
ks, ko, per = show("(c) G depth 2 over {5} with fours in the R^5 of the first layer", L, sl4)
print(f"   with pairs: {base} = {float(base):.10f};  difference fours - pairs = {ks - base} = {float(ks - base):+.3e}")
pred = Fr(2, 16 ** 4) - Fr(37, 64) * Fr(1, 8) * (Fr(1, 4) * Fr(5, 512) + Fr(1, 8) * Fr(1, 128))
print(f"   by hand: gain 2/16^4, loss (37/64)(1/8)[(1/4)(5/512) + (1/8)(1/128)]: {pred} = {float(pred):+.3e}   {'EQUAL' if pred == ks - base else 'DIFFERENT'}")

# (a)
m3, m5 = 9, 5
sl = [(crt({m3: 1, m5: 1})[1], 2), (crt({m3: 2, m5: 1})[1], 2), (crt({m3: 3, m5: 1})[1], 2), (crt({m3: 6, m5: 1})[1], 2)]
sl += [(crt({m3: 0, m5: c})[1], 2) for c in (2, 3, 4)]
ks, ko, per = show("(a) layers 1 and 2 of 3 both in the class a_5 (Z_45)", 45, sl)
predK = 1 + Fr(1, 8) + Fr(1, 32) + Fr(7, 8) * Fr(1, 128) + Fr(11, 16) * Fr(1, 512)
ref = analyse(*build(2, {5: 1}, 'F'))[0]
print(f"   by hand: 1 + 1/8 + 1/32 + (7/8)/128 + (11/16)/512 = {predK}   {'EQUAL' if predK == ks else 'DIFFERENT'};  F(2; 5) has {ref}; difference {float(ks - ref):+.3e}")
