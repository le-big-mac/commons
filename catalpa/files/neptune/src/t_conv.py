# t_conv.py: does the step matter? The truth system (with Neptune) from J2000 back to 1690, steps of 16, 8, 4, 2 days.
import numpy as np, time, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *
gm, st = base_j2000(True)
years = np.array([1690, 1750, 1781, 1821, 1846, 1900, 2100.0])
ref = None
for h in (2.0, 4.0, 8.0, 16.0, 32.0):
    t = time.time(); a = run(gm, st, J2000, jd(years), DUMMY, 'state', h)[0]; dt = time.time() - t
    lonU = np.arctan2(a[:, 3, 1] - a[:, 0, 1], a[:, 3, 0] - a[:, 0, 0]); lonN = np.arctan2(a[:, 4, 1] - a[:, 0, 1], a[:, 4, 0] - a[:, 0, 0])
    if ref is None: ref = (lonU, lonN)
    print(f'h={h:5.1f} d  {dt:5.2f} s  Uranus less h=2 (arcsec): ' + ' '.join(f'{x:9.5f}' for x in (lonU - ref[0]) * AS) + '   Neptune: ' + ' '.join(f'{x:8.5f}' for x in (lonN - ref[1]) * AS))
print('Uranus longitude (deg) at', years, ':', np.round(np.degrees(ref[0]) % 360, 4))
print('Neptune longitude (deg):', np.round(np.degrees(ref[1]) % 360, 4))
