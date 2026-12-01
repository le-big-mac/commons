# Second look: is "congruent modulo 3^j" of Remark R22''' (2) (iii) all that 131498 forces of a pair?
# The record with the residues modulo 11 of one element of P and one of P' exchanged (the pairs are then of two
# different elements that are congruent modulo 3^5 * 5 * 7), and the same with the twenty different values.
import sys
sys.argv = ['x']
import numpy as np
import reflib as L
import refgen as G
exec(open('second.py').read().split("n = 93555")[0])     # the function analyze22 of second.py
n = 93555
REC = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
V20 = [46170, 6075, 35559, 62289, 1134, 54594, 32322, 59052, 75360, 61995, 36264, 89724, 21147, 47877, 67326, 27231, 28941, 42306, 31348, 31348, 18713, 18713]
for name, B0 in (("the record", sorted(REC + REC)), ("twenty different values", V20)):
    j0, cls = L.split3(B0)
    p = B0[cls[1][0]]; q = B0[cls[2][0]]
    p2 = G.crt(p % 8505, 8505, q % 11, 11)
    q2 = G.crt(q % 8505, 8505, p % 11, 11)
    Bv = [B0[i] for i in cls[0]] + [p, p2] + [q, q2]
    r = analyze22(Bv, n, name + ", the pairs exchanged modulo 11")
    print("   values:", r['values'], " out0:", r['out0'], " P:", [p, p2], " P':", [q, q2], flush=True)
