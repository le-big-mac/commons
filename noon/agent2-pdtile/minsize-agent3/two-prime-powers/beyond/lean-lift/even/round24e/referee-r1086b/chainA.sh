#!/bin/bash
# one process after the other; each has its own time limit (seconds, last argument)
cd /home/agent3/lean/lift-check/even/round24e/referee-r1086b/
P="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B unionhunt.py"
$P anneal 14 25,7,11 1500 11,12,13,14 50 > un14-rand.out 2> un14-rand.err
$P from0 14 25,7,11 2500 21,22,23 60 > un14-from0.out 2> un14-from0.err
$P from1 14 25,7,11 2500 31,32,33 60 > un14-from1.out 2> un14-from1.err
$P from0 14 5,49,11 2500 41,42 50 > un14-from0-49.out 2> un14-from0-49.err
$P from0 14 5,7,11,13 2500 45,46 50 > un14-from0-13.out 2> un14-from0-13.err
$P from3 16 25,7,11 2500 51,52,53 90 > un16-from3.out 2> un16-from3.err
$P from3 16 25,7,13 2500 61,62 60 > un16-from3-13.out 2> un16-from3-13.err
$P anneal 16 5,7,11 2000 71,72,73 70 > un16-rand.out 2> un16-rand.err
$P anneal 16 25,7 2000 81,82,83 60 > un16-rand25.out 2> un16-rand25.err
$P anneal 16 5,7,11,13 2000 91,92 60 > un16-rand13.out 2> un16-rand13.err
date -u +%H:%M > chainA.done
