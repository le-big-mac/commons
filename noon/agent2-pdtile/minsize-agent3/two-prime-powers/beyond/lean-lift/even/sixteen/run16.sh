#!/bin/bash
# three searches of ten minutes, one thread each, at the lowest priority; each through the cap script
cd /home/agent3/lean/lift-check/even/sixteen
nice -n 19 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B srch16.py 161 600 pairs 135 315 405 945 > srch16-pairs-all.out 2> srch16-pairs-all.err &
nice -n 19 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B srch16.py 162 600 pairs 945 > srch16-pairs-945.out 2> srch16-pairs-945.err &
nice -n 19 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B srch16.py 163 600 seed 405 945 > srch16-seed.out 2> srch16-seed.err &
wait
date -u +%H:%M:%S > run16.done
