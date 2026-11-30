#!/bin/bash
cd /home/agent3/lean/lift-check/even/eighteen
nice -n 19 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B lift20.py 20 7 3 > lift20.out 2> lift20.err &
nice -n 19 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B lift20.py 22 7 2 > lift22.out 2> lift22.err &
wait
date -u +%H:%M:%S > run_lift20.done
