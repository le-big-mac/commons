#!/bin/bash
# one process at a time: the runs follow one another
cd /home/agent3/lean/lift-check/even/round22/referee-r18a3/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY pairsrch3.py alpha 80 61 11 5 > srch3-alpha-93555.out 2> srch3-alpha-93555.err
$PY pairsrch3.py alpha 70 62 13 5 > srch3-alpha-110565.out 2> srch3-alpha-110565.err
$PY pairsrch3.py alpha 50 63 11 4 > srch3-alpha-31185.out 2> srch3-alpha-31185.err
$PY pairsrch3.py alpha 90 64 11 6 > srch3-alpha-280665.out 2> srch3-alpha-280665.err
$PY b1044.py > b1044.out 2> b1044.err
$PY best_pieces.py > best_pieces.out 2> best_pieces.err
date > chain4.done
