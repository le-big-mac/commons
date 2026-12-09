#!/bin/bash
# The dry runs of the mended edge sheet, all on made-up planets (about fifty minutes on twelve processes). No run here reads Piazzi's figures
# beyond his instants and the three gross figures of his path that "like" uses. The sizes of the errors come from calib.sh (out/calib.out):
# each no-step kind is sized so that its plain fit leaves, in the middle, about what the real fit leaves (4.09 sec in RA, 1.80 in Dec).
cd ~/ceres/edge; P="$HOME/ipd/.venv/bin/python -I -B"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
r() { n=$1; shift; $P stepsearch2.py dry "$@" 2>&1 | grep -v Warning > out/$n.out; }
r dry-gauss-10000-s71-4.55-2.0 gauss 10000 71 4.55 2.0
r dry-t-4000-s72-3.1-1.4 t 4000 72 3.1 1.4
r dry-halfwander-4000-s73-4.55-2.3 halfwander 4000 73 4.55 2.3
r dry-wander-4000-s74-4.55-2.8 wander 4000 74 4.55 2.8
r dry-bend-4000-s75-4.55-2.0 bend 4000 75 4.55 2.0
r dry-gauss-4000-s76-4.4-1.5 gauss 4000 76 4.4 1.5
r dry-plant-1000-s77-4.55-1.0 plant 1000 77 4.55 1.0
r dry-plant-400-s78-4.55-1.5 plant 400 78 4.55 1.5
r dry-plantany-1000-s79-4.55-1.0 plantany 1000 79 4.55 1.0
date -u '+dry runs finished %H:%M:%S UTC, %-d %b %Y' > out/dry2.time
