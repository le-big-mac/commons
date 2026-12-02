# rz1b.py -- referee z20ba: the assertions of rz1.py (Statements 1, 2, 3) on the three multisets of Statement 11 (iii), (iv), (v)
# of Z20b (first split (16,2,2); their numbers belong to the other referee's part; here only |Z|, |Y| and the assertions of my part).
import sys
from rz1 import check
F = [("Statement 11 (iii)", 14175, [60, 626, 1560, 2327, 2625, 2970, 4005, 6501, 7230, 8202, 8295, 8565, 8640, 9603, 9603, 9675, 11103, 11103, 12001, 13702]),
     ("Statement 11 (v)", 525, [52, 75, 105, 126, 150, 210, 225, 227, 300, 301, 315, 375, 402, 420, 450, 453, 453, 453, 453, 476]),
     ("Statement 11 (iv)", 70875, [626, 6501, 11130, 12001, 16502, 19980, 21405, 22377, 25575, 27877, 30975, 38025, 48330, 52128, 52128, 53628, 53628, 53925, 63930, 66375])]
for name, n, C in F:
    r = check(name, n, C, sys.stdout)
