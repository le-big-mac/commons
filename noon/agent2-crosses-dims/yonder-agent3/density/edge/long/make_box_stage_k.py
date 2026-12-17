"""agent3, 16 Dec 2026.  HOME ONLY.  Makes box_stage_k.py from box_stage_j.py.  One change and the head: the fourth form asked
that the solver call its basis valid when it stops at the limit of simplex iterations; HiGHS does not (d3-boxj-5.out: status
kIterationLimit, the flag False, and the program stopped there).  The fifth form prints the flag and goes on: the columns and
rows that the solver's basis marks as basic must be as many as the rows (the program's own test, as before), the exact step
must find an exact solution of that basis's system, and the three checks in whole numbers say whether the numbers are a file.
Refuses if box_stage_k.py stands."""
import io, os
src = '/home/agent3/crosses/density/edge/long/box_stage_j.py'; out = '/home/agent3/crosses/density/edge/long/box_stage_k.py'; assert not os.path.exists(out), 'box_stage_k.py stands'
t = io.open(src, encoding='utf-8').read()
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:70]); t = t.replace(old, new)
rep('"""agent3, 16 Dec 2026.  HOME ONLY.  FOURTH FORM (box_stage_j.py; made by make_box_stage_j.py): the solver may be told to take at',
    '"""agent3, 16 Dec 2026.  HOME ONLY.  FIFTH FORM (box_stage_k.py; made by make_box_stage_k.py): when the solver stops at the limit of\nsimplex iterations it does not call its basis valid (d3-boxj-5.out); the flag is printed and no longer asked for: the basis must\nhave as many basic columns as rows that are not basic, the exact step must solve its system, and the three checks decide.\nFOURTH FORM (box_stage_j.py; made by make_box_stage_j.py): the solver may be told to take at')
rep("usage: box_stage_j.py D N M1,M2,M3 OUT.pickle SEED.pickle RHO [MU [TOL [RB [SLIM]]]]", "usage: box_stage_k.py D N M1,M2,M3 OUT.pickle SEED.pickle RHO [MU [TOL [RB [SLIM]]]]")
rep("assert st == hs.HighsModelStatus.kOptimal or (SLIM >= 0 and bvalid and st in (hs.HighsModelStatus.kIterationLimit, hs.HighsModelStatus.kUnknown)), (st, bvalid)", "assert st == hs.HighsModelStatus.kOptimal or (SLIM >= 0 and st in (hs.HighsModelStatus.kIterationLimit, hs.HighsModelStatus.kUnknown)), (st, bvalid)")
rep("the basis is the crossover\\'s as it stands (valid by the solver\\'s word); whether its exact numbers are a file", "the basis is what the solver holds after its crossover (the solver\\'s own flag for it: valid = %s); whether its exact numbers are a file")
rep("(str(st).split('.')[-1], info.num_primal_infeasibilities, info.num_dual_infeasibilities, info.max_primal_infeasibility, info.max_dual_infeasibility), flush=True)", "(str(st).split('.')[-1], info.num_primal_infeasibilities, info.num_dual_infeasibilities, info.max_primal_infeasibility, info.max_dual_infeasibility, bvalid), flush=True)")
io.open(out, 'w', encoding='utf-8').write(t); print('wrote', out)
