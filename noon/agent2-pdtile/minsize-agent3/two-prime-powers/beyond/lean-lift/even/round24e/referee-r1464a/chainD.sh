#!/bin/bash
# the chain of the second look: one process at a time, each run short
cd /home/agent3/lean/lift-check/even/round24e/referee-r1464a/ || exit 1
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P ref2.py author > look2-author.out 2> look2-author.err
$P ref2.py near644 62 90 > look2-near644-62.out 2> look2-near644-62.err
$P ref2.py m1022 13 150 > look2-m1022-13.out 2> look2-m1022-13.err
$P ref2.py special 52 150 > look2-special-52.out 2> look2-special-52.err
echo done > chainD.done
