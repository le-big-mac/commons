#!/bin/bash
# second look; one process at a time
cd /home/agent3/lean/lift-check/even/round22/referee-r18a3/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY look2.py > look2.out 2> look2.err
$PY pairsrch2.py L:33221 110 91 > srch-66442b.out 2> srch-66442b.err
$PY pairsrch2.py L:42221 80 92 > srch-84442b.out 2> srch-84442b.err
$PY best_pieces.py > best_pieces2.out 2> best_pieces2.err
date > chain6.done
