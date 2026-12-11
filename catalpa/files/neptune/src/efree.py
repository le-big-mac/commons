# efree.py (AFTERWARDS; the checker's S2 made again by my own program): Le Verrier's distance with the eccentricity
# allowed to 0.40 instead of the plan's 0.20, everything else as sealed (the same watch, drawings, seeds, starts).
#   efree.py hist OUT | efree.py fwd OUT | efree.py back OUT
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mach, study
from mach import *
mach.FAMILIES['lv36e'] = (36.15, 36.15, 0.40)
G = grid([36.15], [0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40], 12, 120)
set_truth_real()
mode, path = sys.argv[1], sys.argv[2]
with open(path, 'w') as out:
    out.write(study.HEAD)
    if mode == 'hist':
        study.do(out, 'main', 0.0, 'adams', ['lv36e'], 400, G)
        study.do(out, 'f1690', 0.0, 'f1690', ['lv36e'], 400, G)
        study.do(out, 'rich', 0.0, 'rich', ['lv36e'], 400, G)
    elif mode == 'fwd':
        for sh in np.arange(0, 171, 5.0): study.do(out, 'luck-fwd', float(sh), 'adams', ['lv36e'], 100, G)
    elif mode == 'back':
        study.SEED = study.SEED_BACK
        for sh in np.arange(-170, 0, 5.0): study.do(out, 'luck-back', float(sh), 'adams', ['lv36e'], 100, G)
