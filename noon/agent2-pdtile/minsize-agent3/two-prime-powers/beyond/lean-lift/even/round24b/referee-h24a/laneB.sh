#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24b/referee-h24a/
run() { bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B refrun.py "$1" "$2" "$3" "$4" > "out-$1-$2-$3.txt" 2> "out-$1-$2-$3.err"; }
run c5 875 12 420
run c5 1925 14 330
run V 175 16 210
run E+ 1925 18 420
run M 875 20 360
echo done > laneB.done
