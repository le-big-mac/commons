#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24b/referee-h24a/
run() { bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B refrun.py "$1" "$2" "$3" "$4" > "out-$1-$2-$3.txt" 2> "out-$1-$2-$3.err"; }
run exc 175 11 420
run M 1225 13 420
run E+ 875 15 420
run top 1925 17 150
run exc 1925 19 330
echo done > laneA.done
