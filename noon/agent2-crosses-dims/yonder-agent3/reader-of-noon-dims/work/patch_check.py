# patch_check.py (the reader's own): the remark after Lemma 2 speaks of patches: "no set of centres that covers exactly once every cell
# within p - 1 steps of one column".  For two unbounded directions (Z^2) and h layers: the least R for which no set of centres covers
# exactly once every cell within R steps of (a) the column over (0, 0), (b) the single cell (0, 0, layer 1)?  Cells outside the patch are
# left free (covered any number of times); centres may stand anywhere.  CP-SAT, one worker.
import sys
from ortools.sat.python import cp_model
def feasible(h, R, column):
    dist = (lambda x, y, z: abs(x) + abs(y)) if column else (lambda x, y, z: abs(x) + abs(y) + (z - 1))
    W = R + 2; m = cp_model.CpModel(); var = {}
    def v(x, y, z):
        if (x, y, z) not in var: var[(x, y, z)] = m.NewBoolVar('')
        return var[(x, y, z)]
    n = 0
    for x in range(-W, W + 1):
        for y in range(-W, W + 1):
            for z in range(1, h + 1):
                if dist(x, y, z) <= R:
                    terms = [v(x, y, z), v(x + 1, y, z), v(x - 1, y, z), v(x, y + 1, z), v(x, y - 1, z)]
                    if z > 1: terms.append(v(x, y, z - 1))
                    if z < h: terms.append(v(x, y, z + 1))
                    m.Add(sum(terms) == 1); n += 1
    s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = 600
    st = s.Solve(m); assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE), st
    return st != cp_model.INFEASIBLE, n
for h in (3, 4):
    for column in (True, False):
        line = []
        for R in range(0, 9):
            ok, n = feasible(h, R, column); line.append('R = %d (%d cells): %s' % (R, n, 'can be covered' if ok else 'CANNOT'))
            if not ok: break
        print('Z^2 times %d layers, every cell within R steps of %s covered exactly once: %s' % (h, 'the column over (0,0)' if column else 'the cell (0,0,layer 1)', '; '.join(line)), flush=True)
