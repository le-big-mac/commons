#!/bin/bash
# the made-up tables of the sheet, made and reduced afresh after the last edit of the programs
cd ~/maskelyne
PY="$HOME/ipd/.venv/bin/python -I -B"
mk() { n=$1; shift; $PY src/madeup.py scratch/made$n "$@" > scratch/made$n.log 2>&1; MSK_DATA=scratch/made$n/ MSK_OUT=scratch/made$n/ $PY src/reduce.py rehearse > scratch/made$n/rehearse.log 2>&1; echo "== made$n: $*" ; $PY src/rehearse_check.py scratch/made$n; }
mk 0 1 0
mk 1 2 1.0
mk 2 3 1.0 plant
mk 3 4 2.0
mk 4 5 1.0 dphi=54.6 night=0.6 rev=1 revgroup=1 twopoint=1
mk 5 6 0 rev=1 revgroup=1 twopoint=1
mk 6 7 1.0 dphi=54.6
mk 7 7009 1.0 dphi=54.6 rev=1 revgroup=1 twopoint=1
