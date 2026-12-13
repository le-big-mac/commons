# Reader: an exact search on one block of P by Q columns with h layers (the arrangement repeats with periods P, Q),
# by the CP-SAT solver with ONE worker.  Maximises the sum of w_z over the centres.
# usage: rd_torus.py h P Q w1,..,wh SECONDS [show]
#   w = 'T1' (1 a centre), 'T2' (cells of the cross in the slab), 'T3' (cells of the cross in layers 1 to 3), or a list.
# Every solution is recounted from the definition (distances with wrapping, cells covered by the crosses).
import sys, time
from fractions import Fraction
from ortools.sat.python import cp_model

def cross(c, P, Q, h):
    x, y, z = c
    out = [(x, y, z), ((x + 1) % P, y, z), ((x - 1) % P, y, z), (x, (y + 1) % Q, z), (x, (y - 1) % Q, z)]
    if z - 1 >= 1: out.append((x, y, z - 1))
    if z + 1 <= h: out.append((x, y, z + 1))
    return out

def td(p, q, P, Q):
    dx = abs(p[0] - q[0]); dx = min(dx, P - dx)
    dy = abs(p[1] - q[1]); dy = min(dy, Q - dy)
    return dx + dy + abs(p[2] - q[2])

def main():
    h, P, Q = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    assert P >= 3 and Q >= 3
    which = sys.argv[4]
    secs = float(sys.argv[5])
    show = len(sys.argv) > 6
    cells = [(x, y, z) for x in range(P) for y in range(Q) for z in range(1, h + 1)]
    if which == 'T1':
        wt = {c: 1 for c in cells}
    elif which == 'T2':
        wt = {c: len(set(cross(c, P, Q, h))) for c in cells}
    elif which == 'T3':
        wt = {c: sum(1 for d in set(cross(c, P, Q, h)) if d[2] <= 3) for c in cells}
    else:
        w = [int(t) for t in which.split(',')]
        assert len(w) == h
        wt = {c: w[c[2] - 1] for c in cells}
    wz = [wt[(0, 0, z)] for z in range(1, h + 1)]
    m = cp_model.CpModel()
    v = {c: m.NewBoolVar('') for c in cells}
    # the definition, pair by pair
    npairs = 0
    for i, c in enumerate(cells):
        for d in cells[:i]:
            if td(c, d, P, Q) <= 2:
                m.AddBoolOr([v[c].Not(), v[d].Not()]); npairs += 1
    # the same said by cells: a cell lies in at most one cross (implied; helps the solver)
    for c in cells:
        m.Add(sum(v[d] for d in set(cross(c, P, Q, h))) <= 1)
    m.Maximize(sum(wt[c] * v[c] for c in cells))
    s = cp_model.CpSolver()
    s.parameters.num_search_workers = 1
    s.parameters.max_time_in_seconds = secs
    s.parameters.random_seed = 1
    t0 = time.time()
    st = s.Solve(m)
    name = s.StatusName(st)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print('h', h, 'block', P, Q, 'weights', wz, 'status', name); return
    C = sorted(c for c in cells if s.Value(v[c]))
    # recount from the definition
    close = sum(1 for i in range(len(C)) for j in range(i) if td(C[i], C[j], P, Q) < 3)
    val = sum(wt[c] for c in C)
    cov = set()
    for c in C: cov.update(cross(c, P, Q, h))
    unc = P * Q * h - len(cov)
    unc13 = sum(1 for c in cells if c[2] <= 3 and c not in cov)
    bl = [sum(1 for c in C if c[2] == z) for z in range(1, h + 1)]
    lim = Fraction(P * Q * sum(wz), 7)
    print('h', h, 'block', P, Q, 'weights', wz, 'status', name, 'value', val, 'solver bound', s.BestObjectiveBound(),
          '| PQ*sum(w)/7 =', lim, ('ABOVE IT' if val > lim else 'equal' if val == lim else 'below'),
          '| centres', len(C), 'by layer', bl, 'pairs too close', close, 'uncovered', unc, 'in layers 1-3', unc13,
          '| sec %.1f' % (time.time() - t0), flush=True)
    if show:
        print('   rows from the top (y = %d first), a column as the layers of its centres:' % (Q - 1))
        for y in range(Q - 1, -1, -1):
            print('    ' + ' '.join((''.join(str(z) for z in range(1, h + 1) if (x, y, z) in C) or '.') for x in range(P)))

main()
