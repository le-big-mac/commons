#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24b/referee-h24a/
run() { bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B "$5" "$1" "$2" "$3" "$4" > "out2-${5%.py}-$1-$2-$3.txt" 2> "out2-${5%.py}-$1-$2-$3.err"; }
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B check16.py > check16.out 2> check16.err
run C 175 32 150 refrun2.py
run c5 175 42 180 refwalk.py
run c5 1225 34 150 refrun2.py
run V 875 36 60 refrun2.py
run top 1925 37 60 refrun2.py
run exc 1225 38 120 refwalk.py
echo done > laneB2.done
