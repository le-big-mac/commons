#!/bin/bash
# runall1.sh -- the runs of the proof again with the final programs (one process after the other)
cd /home/agent3/lean/lift-check/even/below/l2b/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY t_test.py circ > t_test-circ.out 2> t_test-circ.err
$PY p1run.py 201 602 circ > p1-circ-201-602.out 2> p1-circ-201-602.err
$PY p2run.py circ exact 601 602 > p2-circ-601-602.out 2> p2-circ-601-602.err
$PY p3consts.py circ > p3-circ.out 2> p3-circ.err
# the other table of T200 (with the transferred lemma), same constants
$PY t_test.py star > t_test-star.out 2> t_test-star.err
$PY p1run.py 201 602 star > p1-star-201-602.out 2> p1-star-201-602.err
$PY p2run.py star exact 601 602 > p2-star-601-602.out 2> p2-star-601-602.err
$PY p3consts.py star > p3-star.out 2> p3-star.err
