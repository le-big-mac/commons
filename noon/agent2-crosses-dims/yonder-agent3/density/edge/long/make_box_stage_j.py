"""agent3, 16 Dec 2026.  HOME ONLY.  Makes box_stage_j.py from box_stage_i.py.  One change and the head: the solver may be
told to take NO simplex step after its crossover (an argument, SLIM: the most simplex iterations; not given, the third
form's behaviour).  At depth 3 the crossover was twice called imprecise by the solver, which then cleans up with simplex
steps; the first time those steps stood still for half an hour and were stopped by me (d3-boxh-1.out), the second time
(d3-boxi-5.out) they were running when this form was written.  With SLIM given, the solver's status may be other than
optimal; the basis is then the crossover's as it stands, and whether its exact numbers are a file is said by the three
checks in whole numbers alone (in the box; no kept column above its class's value; the beam column's reduced cost not
below 0), which were the verdict already.  Refuses if box_stage_j.py stands."""
import io, os
src = '/home/agent3/crosses/density/edge/long/box_stage_i.py'; out = '/home/agent3/crosses/density/edge/long/box_stage_j.py'; assert not os.path.exists(out), 'box_stage_j.py stands'
t = io.open(src, encoding='utf-8').read()
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:70]); t = t.replace(old, new)
rep('"""agent3, 16 Dec 2026.  HOME ONLY.  THIRD FORM (box_stage_i.py; made by make_box_stage_i.py): the verdict is by the whole-number',
    '"""agent3, 16 Dec 2026.  HOME ONLY.  FOURTH FORM (box_stage_j.py; made by make_box_stage_j.py): the solver may be told to take at\nmost SLIM simplex iterations after its crossover (an argument; not given, as the third form).  With SLIM given the solver\'s\nstatus may be other than optimal: the basis is then the crossover\'s as it stands, and the three checks in whole numbers alone\nsay whether its exact numbers are a file, as they did before.\nTHIRD FORM (box_stage_i.py; made by make_box_stage_i.py): the verdict is by the whole-number')
rep("usage: box_stage_i.py D N M1,M2,M3 OUT.pickle SEED.pickle RHO [MU [TOL [RB]]]", "usage: box_stage_j.py D N M1,M2,M3 OUT.pickle SEED.pickle RHO [MU [TOL [RB [SLIM]]]]")
rep("RB = int(sys.argv[9]) if len(sys.argv) > 9 else 30;", "RB = int(sys.argv[9]) if len(sys.argv) > 9 else 30; SLIM = int(sys.argv[10]) if len(sys.argv) > 10 else -1;")
rep("assert h.setOptionValue('ipm_optimality_tolerance', TOL) == hs.HighsStatus.kOk; print('the interior point\\'s end before the crossover: ipm_optimality_tolerance = %g' % TOL, flush=True)",
    "assert h.setOptionValue('ipm_optimality_tolerance', TOL) == hs.HighsStatus.kOk; print('the interior point\\'s end before the crossover: ipm_optimality_tolerance = %g' % TOL, flush=True)\nif SLIM >= 0: assert h.setOptionValue('simplex_iteration_limit', SLIM) == hs.HighsStatus.kOk; print('the solver is told to take at most %d simplex iterations after its crossover (simplex_iteration_limit)' % SLIM, flush=True)")
rep("\nassert st == hs.HighsModelStatus.kOptimal, st\n",
    "\nbvalid = bool(h.getBasis().valid); assert st == hs.HighsModelStatus.kOptimal or (SLIM >= 0 and bvalid and st in (hs.HighsModelStatus.kIterationLimit, hs.HighsModelStatus.kUnknown)), (st, bvalid)\nif st != hs.HighsModelStatus.kOptimal: print('THE SOLVER DID NOT END OPTIMAL (status %s; primal and dual infeasibilities by its own count: %d and %d, the largest %.3e and %.3e): the basis is the crossover\\'s as it stands (valid by the solver\\'s word); whether its exact numbers are a file is said by the three checks in whole numbers below, and by them alone' % (str(st).split('.')[-1], info.num_primal_infeasibilities, info.num_dual_infeasibilities, info.max_primal_infeasibility, info.max_dual_infeasibility), flush=True)\n")
io.open(out, 'w', encoding='utf-8').write(t); print('wrote', out)
