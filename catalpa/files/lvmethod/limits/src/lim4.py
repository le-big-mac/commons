# lim4.py: looked at AFTER the sheet was scored. Why does his 335 (with the eccentricity to 1/8) not come back? One reading tried:
# condition (25), which he excepts ("5 to 6 seconds whatever the hypotheses"), held to 6 seconds instead of left out. Nothing mended.
# Run: nice -n 15 ~/ipd/.venv/bin/python -I -B lim4.py > ../out/lim4.out
import os, sys
import numpy as np
H = os.path.expanduser
sys.path.insert(0, H('~/limits/src'))
import mends, lim3
from lim2 import A_U
F, Hc, Lc = mends.formulas()
for tol25 in (6.0, 6.5, 7.0):
    mends.TOL[24] = tol25; lim3.ORDER = [0, 1, 32, 3, 6, 2, 4, 5, 24] + [i for i in range(33) if i not in (0, 1, 32, 3, 6, 2, 4, 5, 24)]
    E = lim3.enclosure(F, Hc, Lc); print(f'condition (25) held to {tol25} seconds:'); lim3.tell('his figures as printed', E, print)
    for g in sorted(E):
        R = E[g]
        if R is None or abs(g * 8 - round(g * 8)) > 1e-9: continue
        s8 = R['e'] <= 1 / 8; print(f"    gamma {g:+.3f} ratio {0.51 + 0.02 * g:.4f} | {R['v'].min():7.2f} {R['v'].max():7.2f} | with 1/8: " + (f"{R['v'][s8].max():7.2f}" if s8.any() else '   none'))
