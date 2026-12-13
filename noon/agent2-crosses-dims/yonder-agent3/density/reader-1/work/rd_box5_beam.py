# Reader, second look: the proof of Theorem 5 tried on the crowded boxes 6 x 6 x 52q cut from the beam arrangement.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rd_box5 import study
d = json.load(open('beam66-period52.json')); C0 = [tuple(c) for c in d['centres']]; L = d['period']
ok = True
for q in (1, 3, 7):
    C = [(x + 1, y + 1, z + 1 + L * k) for (x, y, z) in C0 for k in range(q)]
    ok &= study('beam cut, q=%d' % q, C, 6, 6, L * q, do_tables=True)
    # the same box turned, so that the long side lies along x
    ok &= study('the same, turned', [(z, x, y) for (x, y, z) in C], L * q, 6, 6, do_tables=(q <= 3))
print('every line holds in every one:', ok)
