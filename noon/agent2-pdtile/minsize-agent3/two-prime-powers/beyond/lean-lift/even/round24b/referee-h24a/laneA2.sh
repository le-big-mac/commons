#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24b/referee-h24a/
run() { bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B "$5" "$1" "$2" "$3" "$4" > "out2-${5%.py}-$1-$2-$3.txt" 2> "out2-${5%.py}-$1-$2-$3.err"; }
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B tabref.py > tabref.out 2> tabref.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B sanity1.py > sanity1.out 2> sanity1.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B tabref2.py > tabref2.out 2> tabref2.err
run C 875 31 200 refrun2.py
run exc 175 41 180 refwalk.py
run exc 2275 33 150 refrun2.py
run M 1925 35 150 refrun2.py
echo done > laneA2.done
