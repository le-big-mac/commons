#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/r888/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY rev_patch1.py > rev_patch1.out 2> rev_patch1.err; echo rev_patch1 $?
$PY rev16.py > rev16.out 2> rev16.err; echo rev16 $?
$PY o1.py > o1.out 2> o1.err; echo o1 $?
$PY built888.py > built888.out 2> built888.err; echo built888 $?
$PY s888g.py > s888g.out 2> s888g.err; echo s888g $?
$PY g888.py > g888.out 2> g888.err; echo g888 $?
$PY d11.py > d11.out 2> d11.err; echo d11 $?
$PY ident888.py > ident888.out 2> ident888.err; echo ident888 $?
$PY u16test.py 100 6 > u16test-6.out 2> u16test-6.err; echo u16test $?
$PY battery.py 200 5 > battery-5.out 2> battery-5.err; echo battery $?
