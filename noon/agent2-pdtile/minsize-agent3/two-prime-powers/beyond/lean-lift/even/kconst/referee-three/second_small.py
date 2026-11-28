"""Referee, second look: small things of my first report, by command.
(1) the decoration that the author's climb on Z_135 printed (hillA-135-24-13.out), which the first look did not compute
    (it computed fam-a.out's "found135", a different decoration with the same value);
(2) the arithmetic of the head, section 5 and section 8 of the text, which the first look had done by hand."""
from fractions import Fraction as F
from math import sqrt, pi
from kk import K
D = [6] * 2 + [18] * 2 + [19] * 2 + [27] * 4 + [63] * 2 + [89] * 2 + [111] * 2
s, o, per = K(135, D)
print(f"(1) Z_135 6^2,18^2,19^2,27^4,63^2,89^2,111^2: K_same = {s} = {float(s):.6f} (the text: 38465/32768); " + "; ".join(f"{d}:{a}" for d, (a, b) in per.items()))
E = [6] * 2 + [18] * 2 + [27] * 4 + [29] * 2 + [63] * 2 + [109] * 2 + [111] * 2
us = [u for u in range(1, 135) if u % 3 and u % 5 and sorted((u * x) % 135 for x in D) == sorted(E)]
print(f"    units u with u * (that decoration) = found135 of fam-a.out: {us}")
se = F(591532, 10 ** 6)
print(f"(2) 83/384 = {float(F(83,384)):.6f}; 17/128 + 1/12 = {F(17,128) + F(1,12)}; 1 + 1/6 + 0.591532 - 83/384 = {float(1 + F(1,6) + se - F(83,384)):.6f}; times sqrt(2/pi) = {sqrt(2/pi) * float(1 + F(1,6) + se - F(83,384)):.6f}")
print(f"    0.591532 - 83/384 = {float(se - F(83,384)):.6f}; 83/384 - 1/6 = {F(83,384) - F(1,6)} = {float(F(83,384) - F(1,6)):.4f}")
print(f"    sqrt(2/pi) * 9876481/8388608 = {sqrt(2/pi) * 9876481 / 8388608:.6f}; sqrt(pi/2) = {sqrt(pi/2):.6f}; sqrt(pi/2) - 7/6 = {sqrt(pi/2) - 7/6:.6f}")
lim = 1 + F(1, 6) + F(1, 128) * (1 + F(3, 64) / (1 - F(1, 16))) + F(1, 512) + F(4097, 8388608) + F(1, 8192)
print(f"    limit of the family if the terms stay: {float(lim):.6f}; sqrt(pi/2) - it = {sqrt(pi/2) - float(lim):.4f}")
print(f"    49/2048 = {float(F(49,2048)):.4f} = 1/256 + 1/64 + 1/256 + 1/2048: {F(49,2048) == F(1,256) + F(1,64) + F(1,256) + F(1,2048)}; 1/16 + 1/64 + 1/256 = {float(F(1,16) + F(1,64) + F(1,256)):.4f}")
print(f"    1/128 + 3/8192 + 1/512 + 4097/8388608 + 1/8192 = {float(F(1,128) + F(3,8192) + F(1,512) + F(4097,8388608) + F(1,8192)):.5f}; 1365/8192 = {float(F(1365,8192)):.5f}")
for p in (5, 7):
    kap = F(2, 4 ** (p - 1)) / (1 - F(1, 2 ** (p - 1))); lemE = sum(F(4, 2 ** ((j + 1) * (p - 1))) for j in range(1, 60))
    print(f"    p = {p}: kappa_p = {kap}; the sum over the ranks j of 2^(-(N-2)) 2^(-(p-2)), N = j(p-1)+1: {float(lemE):.9f}; 2 kappa_p = {float(2 * kap):.9f}")
print(f"    room at (6,8): 1/6 - 1967/12288 = {float(F(1,6) - F(1967,12288)):.6f} with 1/32 at eight; 1/6 - 127955/786432 = {float(F(1,6) - F(127955,786432)):.6f} with 309/8192 at eight")
print(f"    85/65536 = {float(F(85,65536)):.6f}; 257*85/16777216 = {float(F(257*85,16777216)):.6f}; 1/768 = {float(F(1,768)):.6f}; 257/196608 = {float(F(257,196608)):.6f}; 1/512 = {float(F(1,512)):.6f}")
