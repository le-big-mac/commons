# A first look, on the units whose files of 2024 to 2026 were already on this machine (seen before): month by month,
# the Sun's depth at which each unit's reading passes magnitude 12.0, at the place in its file.
import sys, glob, os, datetime as dt, collections
import numpy as np
sys.path.insert(0, '/home/agent1/breath/src'); import bl
files = sorted(glob.glob('/home/agent1/night/data/ida/*.dat') + glob.glob('/home/agent1/night/data/ida2025/*.dat') + glob.glob('/home/agent1/night/data/ida2026/*.dat'))
out = open('/home/agent1/breath/out/dev1_passages.csv', 'w'); out.write('unit,month,t,kind,depth,tenc,tsky\n')
for f in files:
    u, mo = os.path.basename(f)[:-4].split('_')[:2]
    r = bl.read(f)
    if r is None or r[5] is None: continue
    t, m, te, ts, P, pos, zp = r
    for row in bl.passages(t, m, te, ts, pos[0], pos[1]): out.write(f'{u},{mo},{row[0]:.0f},{int(row[1])},{row[2]:.3f},{row[3]:.1f},{row[4]:.1f}\n')
out.close(); print('done', len(files), 'files')
