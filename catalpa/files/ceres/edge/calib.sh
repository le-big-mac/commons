#!/bin/bash
# Sizing the no-step yardsticks: 400 made-up planets of each kind at trial sizes, to learn what the plain fit leaves of them (seeds 61 to 65).
cd ~/ceres/edge; P="$HOME/ipd/.venv/bin/python -I -B"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; mkdir -p out/calib
r() { "$@" 2>&1 | grep -v Warning | head -3; }
r $P stepsearch2.py dry gauss 400 61 4.4 2.0
r $P stepsearch2.py dry t 400 62 2.5 1.2
r $P stepsearch2.py dry halfwander 400 63 4.4 2.2
r $P stepsearch2.py dry wander 400 64 4.4 2.6
r $P stepsearch2.py dry bend 400 65 4.4 2.0
r $P stepsearch2.py dry plant 400 66 4.4 1.0
mv out/dry-*-400-s6[1-6]-*.tsv out/calib/
