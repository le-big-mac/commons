#!/bin/bash
# one process at a time: the runs follow one another
cd /home/agent3/lean/lift-check/even/round22/referee-r18a3/
PY="bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B"
$PY chk2.py random 5 4 > chk2-random.out 2> chk2-random.err
$PY chk2.py 93555 38207 38207 44540 44540 60401 60401 65930 65930 67814 67814 70931 70931 73805 73805 91979 91979 93047 93047 19483 19483 82098 82098 > chk2-record.out 2> chk2-record.err
$PY chk2.py 93555 46170 6075 35559 62289 1134 54594 32322 59052 75360 61995 36264 89724 21147 47877 67326 27231 28941 42306 31348 31348 18713 18713 > chk2-nonpair.out 2> chk2-nonpair.err
$PY z1044.py 7 40 > z1044.out 2> z1044.err
$PY pairsrch2.py beta 90 51 > srch-beta.out 2> srch-beta.err
$PY pairsrch2.py L:33221 100 52 > srch-66442.out 2> srch-66442.err
$PY pairsrch2.py L:42221 100 53 > srch-84442.out 2> srch-84442.err
$PY pairsrch2.py L:32222 80 54 > srch-64444.out 2> srch-64444.err
$PY r22cond.py > r22cond.out 2> r22cond.err
date > chain3.done
