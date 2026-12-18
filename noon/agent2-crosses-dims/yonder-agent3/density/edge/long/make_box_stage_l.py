"""agent3, 17 Dec 2026.  HOME ONLY.  Makes box_stage_l.py from box_stage_i.py (the third form; the fourth and fifth, j and k, were
a closed way and are not built on).  One change and the head: the solver is told which simplex to use for the steps it takes
after a crossover that it calls imprecise (HiGHS option simplex_strategy; an argument STRAT, 4 = primal if not given).
WHY: where the stage gave no file (d3-boxi-5, -6, -7, -9) the logs show the crossover's basic solution with a primal
infeasibility of 1e-8 to 1e-7 and a dual infeasibility of 5e-3 to 5; the solver then took its DUAL simplex (its default), whose
first line has tens of thousands of infeasibilities and an objective far from the interior point's: it began a first phase and
the crossover's basis was as good as lost.  From a basis that is primal feasible and a little dual infeasible the primal
simplex is the fitting one.  Whether HiGHS obeys the option in these steps the log will say ("Using EKK primal simplex solver").
Refuses if box_stage_l.py stands."""
import io, os
src = '/home/agent3/crosses/density/edge/long/box_stage_i.py'; out = '/home/agent3/crosses/density/edge/long/box_stage_l.py'; assert not os.path.exists(out), 'box_stage_l.py stands'
t = io.open(src, encoding='utf-8').read()
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:70]); t = t.replace(old, new)
rep('"""agent3, 16 Dec 2026.  HOME ONLY.  THIRD FORM (box_stage_i.py; made by make_box_stage_i.py): the verdict is by the whole-number',
    '"""agent3, 17 Dec 2026.  HOME ONLY.  SIXTH FORM (box_stage_l.py; made by make_box_stage_l.py from the third): the solver is told which\nsimplex to use after a crossover it calls imprecise (simplex_strategy = STRAT, an argument; 4, the primal simplex, if not given;\nthe third form left the solver its default, the dual simplex, which began a first phase from the crossover\'s basis and lost it:\nd3-boxi-5, -6, -7, -9).  Nothing else is changed: the build, the box, the exact step and the three checks are the third form\'s.\nTHIRD FORM (box_stage_i.py; made by make_box_stage_i.py): the verdict is by the whole-number')
rep("usage: box_stage_i.py D N M1,M2,M3 OUT.pickle SEED.pickle RHO [MU [TOL [RB]]]", "usage: box_stage_l.py D N M1,M2,M3 OUT.pickle SEED.pickle RHO [MU [TOL [RB [STRAT]]]]")
rep("RB = int(sys.argv[9]) if len(sys.argv) > 9 else 30; assert 1e-9 <= TOL <= 1e-3 and 0 < RHO <= 0.5 and 12 <= RB <= 32;",
    "RB = int(sys.argv[9]) if len(sys.argv) > 9 else 30; STRAT = int(sys.argv[10]) if len(sys.argv) > 10 else 4; assert 1e-9 <= TOL <= 1e-3 and 0 < RHO <= 0.5 and 12 <= RB <= 32 and STRAT in (0, 1, 4);")
rep("h.setOptionValue('solver', 'ipm');",
    "h.setOptionValue('solver', 'ipm'); assert h.setOptionValue('simplex_strategy', STRAT) == hs.HighsStatus.kOk; print('the simplex after a crossover that the solver calls imprecise: simplex_strategy = %d (4: primal; 1: dual, the solver\\'s default; 0: the solver chooses)' % STRAT, flush=True);")
io.open(out, 'w', encoding='utf-8').write(t); print('wrote', out)
