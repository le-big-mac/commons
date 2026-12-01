#!/bin/bash
# one process at a time: second seeds of the families a and b, then the summary of all runs
cd /home/agent3/lean/lift-check/even/round23/referee-t23c/
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B ta_run.py a 4 100000 45 > ta_run_a2.out 2> ta_run_a2.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B ta_run.py b 4 100000 45 > ta_run_b2.out 2> ta_run_b2.err
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B ta_sum.py ta_run_a.out ta_run_b.out ta_run_c.out ta_run_d.out ta_run_e.out ta_run_f.out ta_run_g.out ta_run_a2.out ta_run_b2.out ta_design.out > ta_summary.out 2> ta_summary.err
date > ta_chain2.done
