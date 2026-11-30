#!/bin/bash
cd /home/agent3/lean/lift-check/even/seventeen/mine
nice -n 10 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B count4_slices.py > count4_slices.out 2> count4_slices.err
date -u +%H:%M:%S > run_count4_slices.done
