# Referee: a decoration with equality in Lemma 3 (ii) at m = 25 with TWO cells (the author reports equality for three and four cells)
from fractions import Fraction as Fr
from ev import *
import t_l3
D = [55, 10, 5, 35, 15, 45, 51, 6, 36, 66, 21]; L = 75
vals = all_values(D, L); r = len(D)
print("D =", D, "on Z_75: classes mod 3:", sorted(b % 3 for b in D), " cells of 75 (classes of B mod 5):", cells(D, 75))
print("P(v_75 new at 75, = r mod 2) =", frac(new_at(vals, 75) & ((vals[75][1] - r) % 2 == 0)), " bound (ii) with k = 2: 2^-1 4^-4 =", Fr(1, 512))
st = {}; t_l3.check(D, L, 'one', st); print({str(k): (v if not isinstance(v, tuple) else tuple(str(x) for x in v)) for k, v in st.items()})
