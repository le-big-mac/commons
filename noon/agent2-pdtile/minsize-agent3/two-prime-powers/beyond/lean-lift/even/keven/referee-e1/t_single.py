# Referee: single decorations quoted in the text, through my evaluator and my checks of Theorem A.
from fractions import Fraction as Fr
import numpy as np
from ev import *
import t_ac
def show(name, D, L):
    st = {}
    t_ac.check_A(D, L, st)
    fails = [k for k in st if str(k).startswith('FAIL')]
    print(name, ": Z_%d, %d elements: K_same = %s, u_A = %s, failures of Lemma 1, 2, Theorem A (a), (b), (c): %s" % (L, len(D), K_same(D, L), st.get('max u_A', ('0',))[0], fails), flush=True)
show("third text's 16 elements on Z_405", [x for x in (6, 18, 27, 164, 244, 246, 297, 333) for _ in range(2)], 405)
tw = [35, 70, 21, 42, 63, 84] + [15*y for y in range(1, 7)]
show("pairs at 35, 70 over three times the twelve elements of Z_105 (third text, section 8)", [35, 35, 70, 70] + [3*x for x in tw], 315)
show("Proposition O, q = 5", [1, 1, 11, 11, 12, 12, 3, 3, 9, 9], 15)
D = [1, 1, 2, 2] + [3*x for x in (3, 5, 6, 9, 10, 12)]
show("pairs over three times {3,5,6,9,10,12}", D, 45)
vals = all_values(D, 45); r = len(D)
print("   P(v_45 new at 45, = r mod 2) =", frac(new_at(vals, 45) & ((vals[45][1] - r) % 2 == 0)), " other parity:", frac(new_at(vals, 45) & ((vals[45][1] - r) % 2 == 1)))
ax = [7*y for y in range(1, 5)] + [5*y for y in range(1, 7)]
vals = all_values(ax, 35); r = len(ax)
print("ten single elements on the axes of Z_35: P(v_35 new at 35, = r mod 2) =", frac(new_at(vals, 35) & ((vals[35][1] - r) % 2 == 0)), " K_same =", K_same(ax, 35))
T = [1, 4, 7, 1, 4, 7]; S = signs(6)
f = t_ac.flat_at(S, list(range(6)), T, 9)
print("T = {1,4,7,1,4,7} on Z_9: P(flat at 9) =", frac(f), " P(flat at 9, sum not 0) =", frac(f & (S.sum(axis=1) != 0)))
# an overlay for 5 and for 7 together with a chain of 5, to make u_A large: 16 elements on Z_525
