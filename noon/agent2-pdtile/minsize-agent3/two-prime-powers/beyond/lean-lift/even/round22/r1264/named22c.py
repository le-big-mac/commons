"""R1264: the planner's best multiset of the row (834012 on Z_8505) lifted to Z_93555 = Z_(8505 * 11) with its eleven pairs
in the eleven classes modulo 11 (the two signings with twenty-two equal signs are then bad at 11), and the same multiset
with all elements congruent modulo 11.  Counter: exactn.py through test_row22.check (all its assertions are made)."""
import test_row22 as tr
def crt(r, q, x, m): return (r * m * pow(m, -1, q) + x * q * pow(q, -1, m)) % (q * m)
P = [1107, 2244, 2826, 3129, 3335, 4550, 5256, 5868, 6115, 6520, 6925]
stats = {}
for name, r11 in (('the eleven pairs in the eleven classes modulo 11', list(range(11))), ('all elements in one class modulo 11', [0] * 11)):
    B = sorted(crt(p, 8505, a, 11) for p, a in zip(P, r11) for _ in (0, 1))
    tr.check(B, 93555, stats, name)
