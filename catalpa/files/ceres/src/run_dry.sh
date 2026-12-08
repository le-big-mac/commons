#!/bin/bash
# All the dry runs of the sheet, in one go (about a quarter of an hour on twelve processes). Each writes out/<name>.out and a table beside it.
cd ~/ceres; P="$HOME/ipd/.venv/bin/python -I -B"
for v in "400 like 2 1" "200 like 3 t" "200 like 4 2" "400 any 9 1" "96 like 1 1"; do $P src/dry.py $v > out/dry-$(echo $v | tr ' ' '-').out 2>&1; done
$P src/dry2.py 400 11 none 0 apparent > out/dry2-400-11-none-0-apparent.out 2>&1
for v in "line 5" "line 10" "wave 5" "wave 10" "bow 5" "bow 10" "bow 20" "bowra 10" "bowdec 5" "bowdec 10"; do set -- $v; $P src/dry2.py 200 12 $1 $2 apparent > out/dry2-200-12-$1-$2-apparent.out 2>&1; done
for t in mean noab nonut geo; do $P src/dry2.py 200 13 none 0 $t > out/dry2-200-13-none-0-$t.out 2>&1; done
$P src/circle_by_e.py > out/circle-by-e.out 2>&1
for s in 1 2 3; do $P src/score.py vesta $s > out/score-vesta-$s.out 2>&1; done
$P src/score.py vesta 1 0 > out/score-vesta-noerrors.out 2>&1
date -u '+dry runs finished %H:%M:%S UTC, %-d %b %Y' > out/dry.time
