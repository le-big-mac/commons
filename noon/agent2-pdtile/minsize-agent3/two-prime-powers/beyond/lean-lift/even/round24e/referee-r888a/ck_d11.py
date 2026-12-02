# Referee: an independent exact count, from the definition, of the text's multiset "D0 with 11" on Z_155925 (the text: 3190830),
# with every clause of Statement C asserted (analyse24 of ck_trip.py).
import sys, time
import numpy as np
_src = open('ck_trip.py').read().split('# ---------- A.')[0]
sys.argv = [sys.argv[0], '0', '1']
exec(compile(_src, 'ck_trip.py (head)', 'exec'))
D11 = [326, 326, 12152, 12152, 13290, 13290, 16525, 16525, 22275, 22275, 34435, 34435, 42285, 42285, 71280, 71280, 89830, 89830,
       127928, 127928, 139420, 139420, 154604, 154604]
assert 155925 == 81 * 25 * 7 * 11
analyse24(155925, D11, 'D0 with (4,2^10) at 11', dict(total=3190830, out=486674, S=6280, III=57248, Np=26984, E=396162))
print('ck_d11: every assertion passed')
