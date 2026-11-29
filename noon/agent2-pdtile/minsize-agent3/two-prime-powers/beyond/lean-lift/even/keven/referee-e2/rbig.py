# Referee: larger decorations by hand (with multiplicities), exact, through rkm.analyse_m.
import sys
from fractions import Fraction as F
from rkm import analyse_m
from rtest import crt, SIG0, R1, K1, B7, SBAR, KBAR
C12 = [crt((1,0,0),(3,5,7)), crt((2,0,0),(3,5,7))] + [crt((0,a,0),(3,5,7)) for a in range(1,5)] + [crt((0,0,a),(3,5,7)) for a in range(1,7)]
in0 = [(3*x % 315, 1) for x in C12]
To7 = [(280, 5), (175, 1), (70, 1)]       # class 1 mod 3, residues (1^5, 4, 7) mod 9, all 0 mod 35
To7b = [(280, 3), (175, 3), (70, 1)]
To5 = [(280, 3), (175, 1), (70, 1)]
To3 = [(280, 1), (175, 1), (70, 1)]
Te2 = [(35, 2)]                           # class 2 mod 3, a pair, 0 mod 35
T2_7 = [(245, 5), (140, 1), (35, 1)]      # class 2 mod 3, residues (2^5, 5, 8) mod 9
T2_3 = [(245, 1), (140, 1), (35, 1)]
cases = [
 ("mixed, odd class 7 (5,1,1), pair, 3*C12 on Z_315", To7 + Te2 + in0, 315),
 ("mixed, odd class 7 (3,3,1), pair, 3*C12 on Z_315", To7b + Te2 + in0, 315),
 ("mixed, odd class 7, pair, {3,6}*35k inner, Z_315", To7 + Te2 + [(105, 1), (210, 1)], 315),
 ("mixed, odd class 7, pair, inner {3,6} on Z_9", [(1, 5), (4, 1), (7, 1), (2, 2), (3, 1), (6, 1)], 9),
 ("mixed, odd class 7, pair, inner 3*C12 with the pair off 35: (2,2)", To7 + [(2, 2)] + in0, 315),
 ("mixed, odd class 5, pair, 3*C12", To5 + Te2 + in0, 315),
 ("mixed, odd class 3, pair, 3*C12", To3 + Te2 + in0, 315),
 ("beta, n=7 (5,1,1), 3*C12", To7 + in0, 315),
 ("beta, n=5 (3,1,1), 3*C12", To5 + in0, 315),
 ("beta, n=3, 3*C12", To3 + in0, 315),
 ("OO (3,7), 3*C12", To3 + T2_7 + in0, 315),
 ("OO (7,7), 3*C12", To7 + T2_7 + in0, 315),
 ("OO (7,7), inner chain 3*{1,1,2,2} on Z_9", [(1, 5), (4, 1), (7, 1), (2, 5), (5, 1), (8, 1), (3, 2), (6, 2)], 9),
 ("OO (3,3), inner 3*fours on Z_9", [(1, 1), (4, 1), (7, 1), (2, 1), (5, 1), (8, 1), (3, 4), (6, 4)], 9),
 ("mixed 1 from C12: second element of class 2 doubled... (70, 35, 35) + rest on Z_105", [(70, 1), (35, 2)] + [(x, 1) for x in C12[2:]], 105),
 ("OO single: C12 on Z_105", [(x, 1) for x in C12], 105),
 ("OO single: C12 with pairs at 5-classes and 7-classes tripled? (each element of C12 thrice)", [(x, 3) for x in C12[:6]] + [(x, 1) for x in C12[6:]], 105),
]
for name, D, L in cases:
    a = analyse_m(D, L)
    n1 = sum(k for b, k in D if b % 3 == 1); n2 = sum(k for b, k in D if b % 3 == 2)
    print("%-70s r=%d (n1,n2)=(%d,%d)  K_same=%s=%.6f  K_M=%s  E N1=%s=%.5f  E N2=%s=%.5f  K_other=%s=%.6f" % (name, a["r"], n1, n2, a["Ksame"], float(a["Ksame"]), a["KM"], a["EN1"], float(a["EN1"]), a["EN2"], float(a["EN2"]), a["Kother"], float(a["Kother"])), flush=True)
print("bounds: sigma0 %.6f R1 %.6f  mixed>=7: N2 <= %.6f, K_same < %.6f" % (float(SIG0), float(R1), float(B7*K1/2), float(1+SIG0+R1+B7*K1/2)))
