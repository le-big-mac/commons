#!/bin/bash
# runall3.sh -- after the refined estimate of (f')2b: (P1) at the new end values of room.py, the estimates of
# (P3) with the other constants, and the test of the cases of (f') again (one process after the other)
cd /home/agent3/lean/lift-check/even/below/l2b/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY p1run.py 201 602 circ nu=26791/1000000 > d-p1-circ-nu026791.out 2> d-p1-circ-nu026791.err
$PY p1run.py 201 602 circ U=2392/10000 > d-p1-circ-U2392.out 2> d-p1-circ-U2392.err
$PY p3consts.py star nu=11654/1000000 > d-p3-star-nu011654.out 2> d-p3-star-nu011654.err
$PY p3consts.py circ nu=3281/100000 U=2531/10000 > d-p3-circ-nu03281-U2531.out 2> d-p3-circ-nu03281-U2531.err
$PY fprime_test.py circ 602 1002 2022 2402 3800 > fprime-test.out 2> fprime-test.err
$PY fprime_test.py circ 10000low > fprime-test-10000.out 2> fprime-test-10000.err
