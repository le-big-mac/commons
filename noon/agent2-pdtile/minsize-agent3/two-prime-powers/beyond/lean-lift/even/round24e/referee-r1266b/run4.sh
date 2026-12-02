#!/bin/bash
# second look: Lemma S1266+ (c), (d) and Theorem R1266+ asserted on multisets of the row (s24lib.py as changed at the second look)
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266b/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P s24p.py 525 72 55 plant > s24p-525.out 2> s24p-525.err
$P s24p.py 1575 73 65 plant > s24p-1575.out 2> s24p-1575.err
$P s24p.py 1575 74 75 one > s24p-one1575.out 2> s24p-one1575.err
$P s24p.py 525 75 55 top > s24p-top525.out 2> s24p-top525.err
date +%H:%M > run4.done
