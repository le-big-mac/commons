#!/bin/bash
# runall2.sh -- part (D): (P1), (P2), (P3) with other constants (one process after the other)
cd /home/agent3/lean/lift-check/even/below/l2b/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
# the end values of room.py, one at a time
$PY p1run.py 201 602 circ nu=22145/1000000 > d-p1-circ-nu022145.out 2> d-p1-circ-nu022145.err
$PY p1run.py 201 602 circ uB=695/100 > d-p1-circ-uB695.out 2> d-p1-circ-uB695.err
$PY p1run.py 201 602 circ U=2442/10000 > d-p1-circ-U2442.out 2> d-p1-circ-U2442.err
# N's number with the transferred lemma, with the table that has it
$PY p1run.py 201 602 star nu=11654/1000000 > d-p1-star-nu011654.out 2> d-p1-star-nu011654.err
$PY p2run.py star exact 601 602 nu=11654/1000000 > d-p2-star-nu011654.out 2> d-p2-star-nu011654.err
$PY p3consts.py star nu=11654/1000000 > d-p3-star-nu011654.out 2> d-p3-star-nu011654.err
# the other lemma text's 0.03281 (the planner's thin form): the heavy families at 602 and the hand estimates
$PY p2run.py circ exact 601 602 nu=3281/100000 > d-p2-circ-nu03281-U25.out 2> d-p2-circ-nu03281-U25.err
$PY p2run.py circ exact 601 602 nu=3281/100000 U=2531/10000 > d-p2-circ-nu03281-U2531.out 2> d-p2-circ-nu03281-U2531.err
$PY p3consts.py circ nu=3281/100000 U=2531/10000 > d-p3-circ-nu03281-U2531.out 2> d-p3-circ-nu03281-U2531.err
$PY p2run.py circ up 3800 10000 nu=3281/100000 U=2531/10000 > d-p2-circ-nu03281-U2531-far.out 2> d-p2-circ-nu03281-U2531-far.err
