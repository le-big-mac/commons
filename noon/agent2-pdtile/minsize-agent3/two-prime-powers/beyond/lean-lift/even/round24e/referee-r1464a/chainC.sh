#!/bin/bash
# the third chain of the referee's runs, one process at a time, each run short
cd /home/agent3/lean/lift-check/even/round24e/referee-r1464a/ || exit 1
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$P refpairs.py named > named-third-form.out 2> named-third-form.err
$P refgen2.py named > named2-third-form.out 2> named2-third-form.err
$P refnamed3.py > named3.out 2> named3.err
$P refauthor.py > author.out 2> author.err
$P refgen.py m1022 12 150 > m1022-12.out 2> m1022-12.err
$P refgen.py c1 41 80 > c1-41.out 2> c1-41.err
$P refroad.py 71 80 > road-71.out 2> road-71.err
echo done > chainC.done
