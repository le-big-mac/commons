import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r884')
from reflib import *
t = time.time()
B = [135, 135, 650, 650, 1351, 1351, 1627, 1627, 1678, 1678, 1729, 1729, 2655, 2655, 3350, 3350, 3690, 3690, 4320, 4320]
r = pieces(B, 4725); print('Z_4725', r, round(time.time() - t, 1))
B2 = [82, 82, 219, 219, 769, 769, 1083, 1083, 1093, 1093, 1190, 1190, 1830, 1830, 1946, 1946, 2131, 2131, 2307, 2307]
t = time.time()
r = pieces(B2, 2835); print('Z_2835', r, round(time.time() - t, 1))
