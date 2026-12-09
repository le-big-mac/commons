#!/bin/bash
# The dry runs of the edge sheet, all on made-up planets (about five minutes on twelve processes).
cd ~/ceres/edge; P="$HOME/ipd/.venv/bin/python -I -B"
$P stepsearch.py null 2000 41 2>&1 | grep -v Warning > out/null-2000-s41-gauss.out
$P stepsearch.py null 1000 42 t 2>&1 | grep -v Warning > out/null-1000-s42-t.out
THR=22.1,30.3 $P stepsearch.py plant 400 43 1.0 2>&1 | grep -v Warning > out/plant-400-s43-1.0.out
THR=22.1,30.3 $P stepsearch.py plant 400 44 1.5 2>&1 | grep -v Warning > out/plant-400-s44-1.5.out
date -u '+dry runs finished %H:%M:%S UTC, %-d %b %Y' > out/dry.time
