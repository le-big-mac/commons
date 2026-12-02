#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/r888/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY walk24.py A 90 2 > walkA-2.out 2> walkA-2.err; echo walkA $?
$PY walk24.py B 90 2 > walkB-2.out 2> walkB-2.err; echo walkB $?
$PY walk24.py C 90 2 > walkC-2.out 2> walkC-2.err; echo walkC $?
$PY srchs2.py 190 13 35,175,385 > srchs2-13.out 2> srchs2-13.err; echo srchs2 $?
