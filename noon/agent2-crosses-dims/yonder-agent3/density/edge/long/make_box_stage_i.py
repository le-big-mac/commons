"""agent3, 16 Dec 2026.  HOME ONLY.  Makes box_stage_i.py from box_stage_h.py.  Two changes and the head:
(1) the verdict: the second form said NO whenever the beam column stood at MU in the solver's primal solution; at depth 3
(d3-boxh-2.out) it stood there with a reduced cost of exactly 0, the beam condition held, and the exact check found a file.
The verdict is now by the whole-number checks alone (in the box; no kept column above its class's value; the beam column's
reduced cost not below 0).  (2) the kept corner numbers are rounded to multiples of 2^-RB, RB an argument (30 if not given;
the second form's 2^-20 cost about 0.003 centres of the joint point's worth).  Refuses if box_stage_i.py stands."""
import io, os
src = '/home/agent3/crosses/density/edge/long/box_stage_h.py'; out = '/home/agent3/crosses/density/edge/long/box_stage_i.py'; assert not os.path.exists(out), 'box_stage_i.py stands'
t = io.open(src, encoding='utf-8').read()
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:60]); t = t.replace(old, new)
rep('"""agent3, 16 Dec 2026.  HOME ONLY.  SECOND FORM (box_stage_h.py; made by make_box_stage_h.py): one phrase of a print-out mended',
    '"""agent3, 16 Dec 2026.  HOME ONLY.  THIRD FORM (box_stage_i.py; made by make_box_stage_i.py): the verdict is by the whole-number\nchecks alone (the second form said NO when the beam column stood at MU in the solver\'s primal solution, though its reduced cost\nwas exactly 0 and the exact check found a file: d3-boxh-2.out), and the kept corner numbers are rounded to multiples of 2^-RB\n(an argument, 30 if not given; 2^-20 cost about 0.003 centres).\nSECOND FORM (box_stage_h.py; made by make_box_stage_h.py): one phrase of a print-out mended')
rep("usage: box_stage_h.py D N M1,M2,M3 OUT.pickle SEED.pickle RHO [MU [TOL]]", "usage: box_stage_i.py D N M1,M2,M3 OUT.pickle SEED.pickle RHO [MU [TOL [RB]]]")
rep("TOL = float(sys.argv[8]) if len(sys.argv) > 8 else 1e-8; assert 1e-9 <= TOL <= 1e-3 and 0 < RHO <= 0.5;", "TOL = float(sys.argv[8]) if len(sys.argv) > 8 else 1e-8; RB = int(sys.argv[9]) if len(sys.argv) > 9 else 30; assert 1e-9 <= TOL <= 1e-3 and 0 < RHO <= 0.5 and 12 <= RB <= 32;")
rep("RQ = 1 << 20; gq = ", "RQ = 1 << RB; gq = ")
rep("print('beam stage: the corner windows of %s are kept, rounded to multiples of 2^-20; their largest values add up to %.6f times 216; the costs are multiplied by %d to be whole' % (cornerp.split('/')[-1], float(Tfix) / 216, Lc), flush=True)",
    "print('beam stage: the corner windows of %s are kept, rounded to multiples of 2^-%d; their largest values add up to %.6f times 216; the costs are multiplied by %d to be whole' % (cornerp.split('/')[-1], RB, float(Tfix) / 216, Lc), flush=True)")
rep("if at_upper: print('THE BEAM COLUMN IS AT MU: the beam condition does not hold inside this box; the numbers below are NO file', flush=True)",
    "if at_upper: print('the beam column stands at MU in the solver\\'s solution: whether the beam condition holds is said below, by its reduced cost in whole numbers', flush=True)")
rep("ok_file = (hi == 0 and lo == 0 and neg == 0 and rc_last >= 0 and not at_upper);", "ok_file = (hi == 0 and lo == 0 and neg == 0 and rc_last >= 0);")
io.open(out, 'w', encoding='utf-8').write(t); print('wrote', out)
