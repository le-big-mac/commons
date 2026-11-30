#!/bin/bash
# second sequence of runs, one process at a time
cd /home/agent3/lean/lift-check/even/seventeen/referee-t16c
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY p86x.py 15 > p86x-15.out 2> p86x-15.err
$PY rowtest2.py search 102 150 10,4,2 tot 2835,945,405,2835 > search-tot-10-4-2-102.out 2> search-tot-10-4-2-102.err
$PY rowtest2.py search 103 100 8,4,4 tot 2835,945,405,2835 > search-tot-8-4-4-103.out 2> search-tot-8-4-4-103.err
$PY rowtest2.py search 104 100 8,6,2 tot 2835,945,405,4725 > search-tot-8-6-2-104.out 2> search-tot-8-6-2-104.err
for row in 10,4,2 8,6,2 8,4,4; do
  $PY rowtest2.py search 105 50 $row IIx 945,315,105,1155,405 > search-IIx-${row//,/-}-105.out 2> search-IIx-${row//,/-}-105.err
done
date > slot1b.done
