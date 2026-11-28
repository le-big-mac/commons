"""Referee: the exact values that the text claims in its section 6 and in Propositions C and O, recomputed with kk.py."""
import sys, time
from fractions import Fraction as F
from kk import K
def pairs(xs): return [x for x in xs for _ in range(2)]
def mult(spec):
    D = []
    for t in spec.split(','):
        b, _, k = t.partition('^'); D += [int(b)] * (int(k) if k else 1)
    return D
cases = [
 ("Z_405 row 1", 405, pairs([6, 18, 27, 164, 244, 246, 297, 333]), F(38529, 32768)),
 ("Z_3645 c1-6", 3645, mult("6^2,18^2,27^2,738^2,810^2,1215^2,1459^2,1461^2,1512^2,1620^2,2189^2,2430^2"), F(38549, 32768)),
 ("Z_25515", 25515, pairs([738, 810, 3672, 5104, 6075, 7296, 9479, 14598, 19686, 19737, 23085, 23490]), F(9873665, 8388608)),
 ("Z_76545 w7-7", 76545, mult("19686^2,19737^2,25515^2,26253^2,26325^2,30619^2,32811^2,34994^2,48600^2,51030^2,54702^2,57105^2,65628^2,74520^2"), F(9873921, 8388608)),
 ("Z_127575", 127575, pairs([5104, 6075, 9479, 17502, 24840, 26253, 45201, 48600, 102870, 110835, 111555, 125550]), F(9876481, 8388608)),
 ("brief record Z_2835", 2835, [406, 2107, 2513, 1379, 651, 2352, 168, 1869, 171, 1467, 2448, 909, 351, 1647, 108, 1404, 1755, 1350, 540, 135], F(615799, 524288)),
 ("found135", 135, mult("6^2,18^2,27^4,29^2,63^2,109^2,111^2"), F(38465, 32768)),
 ("prod-4", 405, mult("81^4,90^2,135^2,162^4,165^2,180^2,243^4,245^2,270^2,324^4,325^2,330^2"), F(19715925, 16777216)),
 ("ee-over-oo Z_315", 315, mult("35^2,45,63,70^2,90,105,126,135,180,189,210,225,252,270"), F(2353, 2048)),
 ("v25-5 Z_42525", 42525, mult("2676^2,5104^2,9479^2,17502^2,17820^2,24840^2,25785^2,26253^2,26505^2,40500^2"), F(9639, 8192)),
]
only = sys.argv[1:]
for name, L, D, claim in cases:
    if only and not any(o in name for o in only): continue
    t = time.time(); s, o, per = K(L, D)
    print(f"{name}: Z_{L} r={len(D)}: K_same = {s} = {float(s):.8f}  K_other = {o}  claimed {claim}  {'AGREES' if s == claim else 'DIFFERS'}  ({time.time()-t:.1f}s)")
    print("    " + "; ".join(f"{d}:{a}" + (f" (other {b})" if b else "") for d, (a, b) in per.items()), flush=True)
