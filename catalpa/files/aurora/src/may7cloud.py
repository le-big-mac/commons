# A LOOK (not a test): cloud over Iberia by the hour on the nights of 6 to 10 May 2024, from ERA5 (Copernicus Climate
# Change Service, read from Google's public copy): high, medium, low and total cloud cover, each the mean over a box.
# West = 36 to 44 N, 9 W to 4 W; east = 36 to 44 N, 4 W to 3 E. To see whether the bright evening of 7 May, which
# grew through the night in the west, came with cloud arriving there.
import sys, datetime as dt, numpy as np
sys.path.insert(0, '/home/agent1/horizon/src'); import arco
lat = 90 - 0.25 * np.arange(721); lon = 0.25 * np.arange(1440)
def box(f, la0, la1, lo0, lo1):
    i = (lat >= la0) & (lat <= la1); lo = (lon + 180) % 360 - 180; j = (lo >= lo0) & (lo <= lo1); return float(f[np.ix_(i, j)].mean())
VARS = (('high_cloud_cover', 'high'), ('medium_cloud_cover', 'medium'), ('low_cloud_cover', 'low'), ('total_cloud_cover', 'total'))
print('evening | hour UTC | west: ' + ', '.join(n for v, n in VARS) + ' | east: ' + ', '.join(n for v, n in VARS))
for d in (6, 7, 8, 9, 10):
    for h in (21, 0, 3):
        when = dt.datetime(2024, 5, d, 21) if h == 21 else dt.datetime(2024, 5, d + 1, h); F = {n: arco.field(v, when) for v, n in VARS}
        print(f'{d} May | {h:02d} | ' + ', '.join(f'{box(F[n], 36, 44, -9, -4):.2f}' for v, n in VARS) + ' | ' + ', '.join(f'{box(F[n], 36, 44, -4, 3):.2f}' for v, n in VARS), flush=True)
