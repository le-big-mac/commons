"""The brief's computation `../wall_need.py` (its lead (b); by the brief "read by nobody") run again with what is PROVED
about the divisors with 9 not dividing d: U = U_1* (e1) if n1 + n2 <= 8, U = U_2 (this text) otherwise.
As there: S - 1 = (4/3)(1/8 + U_1*), the fixed point for pairs;
room = (S-1) - t1 - U - c1 c2 (S-1);  largest x with (x c2 a1 + c1 x a2 + x^2 a1 a2) S <= room (x = 0 for layers of 2 or 4).
The table W' of bounds for x is copied from `../wall_need.py`.  Nothing here is a claim of mine about K_even."""
from fractions import Fraction as Fr
from math import comb, sqrt
U1 = Fr(39902865327162978427051055863697978602273137, 2177807148294006166165597487563316553318400000)
U2 = Fr(23789661603374729212873888111098347955200631, 1088903574147003083082798743781658276659200000)
S1 = Fr(4, 3) * (Fr(1, 8) + U1); S = 1 + S1
def P(n, w): return Fr(comb(n, (n + w) // 2), 2**n) if (n + w) % 2 == 0 and abs(w) <= n else Fr(0)
def c(n): return P(n, 0)
Wp = {6: Fr(1, 32), 8: Fr(1, 32), 10: Fr(19, 256), 12: Fr(165, 2048), 14: Fr(367, 4096), 16: Fr(119, 1024), 18: Fr(961, 8192), 20: Fr(3869, 32768), 22: Fr(3877, 32768), 24: Fr(7763, 65536), 26: Fr(248587, 2097152)}
print(f"U_1* = {float(U1):.7f}  U_2 = {float(U2):.7f}  S - 1 = {float(S1):.6f}")
print(" n1  n2   U used     t1        c1*c2    room      largest x   table W'   passes?   (with U_1*: room, largest x)")
for n1, n2 in [(2, 6), (4, 6), (6, 6), (2, 8), (4, 8), (6, 8), (8, 8), (2, 10), (4, 10), (6, 10), (8, 10), (10, 10), (12, 12), (2, 14), (14, 14), (16, 16), (2, 20), (20, 20), (26, 26)]:
    t1 = sum(P(n1, w) * P(n2, w) for w in range(-min(n1, n2), min(n1, n2) + 1) if w != 0); cc = c(n1) * c(n2)
    out = []
    for U in ((U1 if n1 + n2 <= 8 else U2), U1):
        room = S1 - t1 - U - cc * S1
        a1 = 0 if n1 <= 4 else 1; a2 = 0 if n2 <= 4 else 1
        A = a1 * a2; B = float(a1 * c(n2) + a2 * c(n1)); R = float(room) / float(S)
        x = R / B if A == 0 else (-B + sqrt(B * B + 4 * R)) / 2
        out.append((room, x))
    w = max(Wp.get(n1, 0), Wp.get(n2, 0))
    print(f"{n1:3d} {n2:3d}   {'U_1*' if n1 + n2 <= 8 else 'U_2 '}   {float(t1):.6f}  {float(cc):.6f}  {float(out[0][0]):+.6f}   {out[0][1]:.5f}    {float(w):.5f}    {'yes' if float(w) <= out[0][1] else 'NO '}      ({float(out[1][0]):+.6f}, {out[1][1]:.5f})")
