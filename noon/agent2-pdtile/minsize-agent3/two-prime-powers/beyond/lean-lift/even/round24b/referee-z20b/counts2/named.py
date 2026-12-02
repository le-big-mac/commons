# named.py -- the counts copy of the second look of referee z20b.  Named multisets: the parts of Z(C) by two routines
# (zc20.analyze of the first look and y20.study of this one).
import sys
sys.path.insert(0, '../counts')
from zc20 import analyze
from y20 import study
CASES = [
 ("(8,8,4), said to attain 31216 (referee z20a's)", 14175, [10693, 5023, 7858, 1621, 13456, 7786, 9253, 5851, 12617, 12617, 11942, 5516, 9563, 2192, 3890, 3890, 4050, 11988, 2916, 4050]),
 ("Fact 8 (a), 31850", 14175, [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]),
 ("(12,6,2) with |Y_E| = 30 (referee z20a's)", 105, [7, 15, 15, 27, 28, 30, 33, 33, 35, 48, 51, 56, 66, 66, 70, 70, 91, 91, 102, 102]),
 ("(10,6,4) with |Y_E| = 8 (the author's)", 105, [6, 6, 7, 7, 8, 8, 22, 22, 30, 30, 45, 45, 60, 60, 91, 91, 96, 96, 98, 98]),
]
from collections import Counter
for name, n, C in CASES:
    a = analyze(n, C); r = study(n, C)
    c5 = sorted(Counter(b % 5 for b in C).values(), reverse=True)
    print(f"{name}, Z_{n}: split {a['split']}; classes modulo 5: {c5}; |Z| = {a['Z']} (study: {r['Z']}); E = {a.get('E')}; |Z_III| = {a['ZIII']}; "
          f"s_C = {a.get('sC')}; |Y| = {len(r['Y'])}, |Y_5| = {len(r['Y5'])}, |Y_E| = {len(r['YE'])}; |N'| = {a['Np']} (not of the kind E: {r['Np_not_kindE']}); "
          f"live levels of 7: {r['live7']}; Z in N': {a['Z_in_Np']}; E + Z_III + Y_5 + Y_E = {a.get('E') + a['ZIII'] + len(r['Y5']) + len(r['YE'])}")
