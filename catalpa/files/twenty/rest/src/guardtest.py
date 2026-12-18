"""The guards of the sense tried on the five stars of the first study (their sums and fits are in hand): no line of the eighteen is read.
usage: guardtest.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rest as R
names = R.load_names(); t5, P5, r5 = R.S0.load_table()
his = {T: v for T, v in R.load_his(names).items() if T in t5}
order = [T for T in R.FIVE if T in t5]
ratio, ok, slope = R.guards(print, {T: t5[T] for T in order}, P5, r5, his, names, R.stars.load_bsc(), order, -1.0)
print('guard (i) holds for all:', ok); print('his aberration column over today\'s:', {T: round(v[0], 4) for T, v in slope.items()})
