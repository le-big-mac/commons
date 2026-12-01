#!/bin/bash
# after the reports: one process at a time
cd /home/agent3/lean/lift-check/even/round22/r18a/ || exit 1
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY after1.py > after1.out 2> after1.err
$PY tool1b.py > tool1b.out 2> tool1b.err
$PY s666.py 1 45 > s666.out 2> s666.err
$PY v20b.py 1 40 > v20b.out 2> v20b.err
$PY nh22b.py 1 100000 60 1925 g2 > nh22b.out 2> nh22b.err
$PY z18e.py 41 100000 35 1044x p44442 p444222 > z18e-1.out 2> z18e-1.err
$PY z18e.py 42 100000 35 1422x p44442 p444222 > z18e-2.out 2> z18e-2.err
$PY z18e.py 43 100000 30 1422x p6444 p4422222 > z18e-3.out 2> z18e-3.err
$PY e4.py c666 40 > e4-c666.out 2> e4-c666.err
$PY e4.py c1422 40 > e4-c1422.out 2> e4-c1422.err
$PY e4.py c8468 40 > e4-c8468.out 2> e4-c8468.err
$PY e4.py c8330 40 > e4-c8330.out 2> e4-c8330.err
echo done > t8.done
