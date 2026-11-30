"""R1244: the totals of five multisets by two counters: fast20.count (T20's fast counter) and lib20.count (T18's library,
from the definition); ASSERTED equal, and equal to 184756 + the number 'out' that p20.py, t_row.py, built146.py, t_884.py printed."""
import fast20, lib20
L = [('the brief\'s best of the row (12,4,4)', 2835, [591, 591, 643, 643, 684, 684, 1176, 1176, 1227, 1227, 1275, 1275, 1467, 1467, 1973, 1973, 1973, 1973, 2533, 2533], 33966),
     ('(12,4,4) with |S\'| = 584 (t_row.py)', 2835, [591, 591, 643, 643, 684, 684, 1068, 1068, 1176, 1176, 1227, 1227, 1275, 1275, 1973, 1973, 1973, 1973, 2533, 2533], 33606),
     ('(12,4,4) with |N\'| = 2178 (t_row.py)', 945, [93, 93, 135, 135, 199, 199, 222, 222, 315, 315, 329, 329, 543, 543, 631, 631, 846, 846, 932, 932], 33344),
     ('(12,4,4) with 5256 in III (built146.py)', 945, [55, 55, 55, 55, 420, 420, 486, 486, 618, 618, 627, 627, 650, 650, 650, 650, 789, 789, 876, 876], 33678),
     ('the best known of the row (8,8,4)', 2835, [82, 82, 219, 219, 769, 769, 1083, 1083, 1093, 1093, 1190, 1190, 1830, 1830, 1946, 1946, 2131, 2131, 2307, 2307], 33418)]
for name, n, B, out in L:
    a = fast20.count(B, n); b = lib20.count(B, n); assert a == b == 184756 + out, (name, a, b, out)
    print('%s on Z_%d: %d by fast20, %d by lib20 = 184756 + %d (asserted)' % (name, n, a, b, out), flush=True)
