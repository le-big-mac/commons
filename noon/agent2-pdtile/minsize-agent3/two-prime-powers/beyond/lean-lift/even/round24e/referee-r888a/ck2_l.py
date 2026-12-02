# Second look: the clause added to Remark L against counts of my own: three classes (4,2,2) with signings in O on two exponents and on one.
import sys
import numpy as np
_src = open('ck_trip.py').read().split('# ---------- A.')[0]
sys.argv = [sys.argv[0], '0', '1']
exec(compile(_src, 'ck_trip.py (head)', 'exec'))
r = analyse24(27, [0,0,0,0,3,3,6,6, 1,1,1,1,10,10,19,19, 2,2,2,2,11,11,20,20], 'three classes (4,2,2) at the split levels 2, 3, 3 on Z_27')
assert r['trip'] == 49952 and r['F'] == 49952
r2 = analyse24(9, [0,0,0,0,3,3,6,6, 1,1,1,1,4,4,7,7, 2,2,2,2,5,5,8,8], 'three classes (4,2,2) at the split level 2 on Z_9')
assert r2['trip'] == 18944 and r2['F'] == 18944
print('ck2_l: 49952 and 18944 are met as numbers of triples; |III \\ F_0| is', r['III'], 'and', r2['III'])
