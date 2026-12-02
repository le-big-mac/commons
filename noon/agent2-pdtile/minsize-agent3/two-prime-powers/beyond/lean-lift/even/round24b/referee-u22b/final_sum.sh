#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24b/referee-u22b/ || exit 1
bash $HOME/bin/cap2g.sh $HOME/welch/.venv/bin/python -B sum_runs.py bases-1.out bases-2.out bases3-1.out noise-11.out climb-12.out noise3-13.out climb3-14.out firstk-21.out probe-22.out noise-23.out noise3-41.out climb14-31.out > final_sum.out 2>&1
echo "error files, bytes together: $(cat *.err | wc -c)" >> final_sum.out
echo "files with 'Traceback' or 'Error': $(grep -l 'Traceback\|Error' *.out | tr '\n' ' ')" >> final_sum.out
