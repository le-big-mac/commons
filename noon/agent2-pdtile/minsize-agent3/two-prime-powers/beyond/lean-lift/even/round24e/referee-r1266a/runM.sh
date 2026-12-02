#!/bin/bash
# chain of single runs, one process at a time: the referee's exact count on multisets of twelve pairs
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266a/ || exit 1
W="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$W tab12.py > tab12.out 2> tab12.err
$W mm24.py 467775 6075 26004 66358 140753 161352 178125 295003 319551 348248 360129 416018 424288 > mm-467775.out 2> mm-467775.err
$W mm24.py 42525 6075 8025 8048 13178 19929 21876 23833 26004 33293 33777 39853 41563 > mm-42525.out 2> mm-42525.err
$W mm24.py 1215 972 732 249 978 15 996 730 1000 55 245 1055 650 > mm-x822.out 2> mm-x822.err
$W mm24.py rand 8505 120 51 > mm-rand8505.out 2> mm-rand8505.err
$W mm24.py rand 1215 200 52 > mm-rand1215.out 2> mm-rand1215.err
$W mm24.py rand 729 200 53 > mm-rand729.out 2> mm-rand729.err
date +%H:%M > runM.done
