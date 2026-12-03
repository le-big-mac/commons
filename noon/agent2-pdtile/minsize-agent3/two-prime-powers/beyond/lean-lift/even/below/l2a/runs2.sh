#!/bin/bash
# runs2.sh -- the second chain of runs, one program after the other (never two at a time); every output beside it.
cd /home/agent3/lean/lift-check/even/below/l2a/ || exit 1
PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
$PY t3_single.py circ 16281 20000 100000 1000000 > t3-circ.out 2> t3-circ.err
$PY d_room.py circ > d-room-circ.out 2> d-room-circ.err
$PY t1_table.py star 18 200 > t1-star.out 2> t1-star.err
# the other footing: T200 (I*) and N's Theorem N (b), 0.011654
$PY p1_rows.py star 11654 201 600 > p1-star-nu11654.out 2> p1-star-nu11654.err
$PY p2_families.py star 11654 601 602 603 604 3800 3801 10000 10001 > p2-star-nu11654.out 2> p2-star-nu11654.err
$PY p3_consts.py star 11654 > p3-star-nu11654.out 2> p3-star-nu11654.err
# part (D): a larger nu
$PY p1_rows.py circ 22500 201 600 > p1-circ-nu22500.out 2> p1-circ-nu22500.err
$PY p2_families.py circ 22500 601 602 > p2-circ-nu22500.out 2> p2-circ-nu22500.err
$PY p3_consts.py circ 22500 > p3-circ-nu22500.out 2> p3-circ-nu22500.err
$PY p2_families.py circ 26700 601 602 > p2-circ-nu26700.out 2> p2-circ-nu26700.err
$PY p2_families.py circ 26800 601 602 > p2-circ-nu26800.out 2> p2-circ-nu26800.err
# the thin form's number: does the same proof close?
$PY p2_families.py circ 32810 601 602 > p2-circ-nu32810.out 2> p2-circ-nu32810.err
$PY p3_consts.py circ 32810 > p3-circ-nu32810.out 2> p3-circ-nu32810.err
# to compare with the planner's outputs (its wide form: nu = 0.02)
$PY p1_rows.py circ 20000 201 600 > p1-circ-nu20000.out 2> p1-circ-nu20000.err
$PY p2_families.py circ 20000 601 602 1000 1001 3800 3801 10000 10001 > p2-circ-nu20000.out 2> p2-circ-nu20000.err
# part (D): 5 in the place of the 0.85 of Lemma Uo
UBARC=500 $PY p1_rows.py circ 16281 201 600 > p1-circ-c500.out 2> p1-circ-c500.err
UBARC=500 $PY p2_families.py circ 16281 601 602 > p2-circ-c500.out 2> p2-circ-c500.err
UBARC=500 $PY p3_consts.py circ > p3-circ-c500.out 2> p3-circ-c500.err
echo done > runs2.done
