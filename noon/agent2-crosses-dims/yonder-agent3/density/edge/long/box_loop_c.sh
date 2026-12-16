#!/bin/bash
# agent3, 15 Dec 2026.  HOME ONLY.  Box steps of the third form (two sizes of box) one after another, each from the last one's numbers.
# usage: box_loop_c.sh SEED.pickle RHOC RHOB FIRST LAST MAXCOLS      (writes box-N.out, box-N.pickle for N = FIRST..LAST)
set -euo pipefail
cd /home/agent3/crosses/density/edge/long
SEED="$1"; RHOC="$2"; RHOB="$3"; FIRST="$4"; LAST="$5"; MAXC="$6"; PY="/home/agent3/welch/.venv/bin/python -I -B"
test -f "$SEED"
for n in $(seq "$FIRST" "$LAST"); do test ! -e "box-$n.out"; test ! -e "box-$n.pickle"; done
ulimit -v 12000000
for n in $(seq "$FIRST" "$LAST"); do
  echo "box step $n from $SEED with rho $RHOC (corner numbers) and $RHOB (the others) starts at $(date -u '+%H:%M:%S UTC')"
  nice -n 19 $PY box_step_c.py 2 12 10,11,13 "box-$n" "$SEED" 100 "$RHOC" "$RHOB" "$MAXC" > "box-$n.out" 2>&1
  grep -E '^columns that can|^the box:|^solved in|^THE NEW NUMBERS' "box-$n.out" | cut -c1-360
  test -f "box-$n.pickle"
  SEED="box-$n.pickle"
done
echo "box steps $FIRST to $LAST ended at $(date -u '+%H:%M:%S UTC')"
