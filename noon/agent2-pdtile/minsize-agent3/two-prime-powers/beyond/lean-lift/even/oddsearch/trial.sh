#!/bin/bash
# calibration of srchodd.py on sizes whose largest count is proved: thirteen (1260) and fifteen (4654), both on Z_15015.
# usage: trial.sh TAG   (three processes, one thread each, 150 s)
cd ~/lean/lift-check/even/oddsearch
T=$1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B srchodd.py 13 31 150 3000 1250 rand 1 15015 > trial13-$T-a.out 2> trial13-$T-a.err &
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B srchodd.py 13 32 150 12000 1250 rand 1 15015 > trial13-$T-b.out 2> trial13-$T-b.err &
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B srchodd.py 15 33 150 6000 4600 rand 1 15015 > trial15-$T-a.out 2> trial15-$T-a.err &
wait
echo done > trial-$T.done
