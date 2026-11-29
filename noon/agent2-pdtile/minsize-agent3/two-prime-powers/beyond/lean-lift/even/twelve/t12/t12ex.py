"""the two multisets of the brief, recounted; and a first short trial of every generator"""
import sys, random
from collections import Counter
import t12test as T
from t12lib import *
for B, n in (([5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38], 45), ([48, 132, 172, 180, 180, 186, 219, 225, 230, 234, 266, 298], 315)):
    tot = T.analyse(B, n, deep=True); cnt, r = values(B, n)
    print(B, 'on Z_%d:' % n, 'bad signings', tot, 'of 4096; eng.values gives', cnt.get(0, 0), '; 3-split', split3(B, n), '; structure at 5:', [(i, [sorted(len(s) for s in g) for g in full]) for i, full, _ in live_levels(B, n, 5)])
T.report('the two multisets of the brief')
