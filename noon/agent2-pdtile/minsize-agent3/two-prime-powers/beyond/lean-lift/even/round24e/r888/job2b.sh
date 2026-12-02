#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/r888/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY srch3.py 100 4 81,243,405,2835 templ > srch3-4-templ.out 2> srch3-4-templ.err; echo srch3-templ $?
$PY u16test.py 110 6 > u16test-6.out 2> u16test-6.err; echo u16test $?
$PY walk24.py D 100 2 > walkD-2.out 2> walkD-2.err; echo walkD $?
$PY walk24.py E 90 2 > walkE-2.out 2> walkE-2.err; echo walkE $?
