#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/r888/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
for p in rev_text1 rev_text2 rev_text3 rev_text4 rev_asm o1b; do $PY $p.py > $p.out 2> $p.err; echo $p $?; done
$PY assemble.py > assemble.out 2> assemble.err; echo assemble $?
