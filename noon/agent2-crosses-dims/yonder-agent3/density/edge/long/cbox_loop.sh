#!/bin/bash
# agent3, 16 Dec 2026.  HOME ONLY.  Corner box steps (corner_box_step.py) one after another, each from the last one's numbers.
# usage: cbox_loop.sh D N SEED.pickle RHO FIRST LAST MAXCOLS PREFIX      (writes PREFIX-K.out, PREFIX-K.pickle for K = FIRST..LAST)
set -euo pipefail
cd /home/agent3/crosses/density/edge/long
D="$1"; N="$2"; SEED="$3"; RHO="$4"; FIRST="$5"; LAST="$6"; MAXC="$7"; PRE="$8"; PY="/home/agent3/welch/.venv/bin/python -I -B"
test -f "$SEED"
for n in $(seq "$FIRST" "$LAST"); do test ! -e "$PRE-$n.out"; test ! -e "$PRE-$n.pickle"; done
ulimit -v 12000000
for n in $(seq "$FIRST" "$LAST"); do
  echo "corner box step $n from $SEED with rho $RHO starts at $(date -u '+%H:%M:%S UTC')"
  nice -n 19 $PY corner_box_step.py "$D" "$N" "$PRE-$n" "$SEED" "$RHO" "$MAXC" > "$PRE-$n.out" 2>&1
  grep -E '^columns that are|^the box:|^solved in|^THE NEW NUMBERS' "$PRE-$n.out" | cut -c1-330
  test -f "$PRE-$n.pickle"
  SEED="$PRE-$n.pickle"
done
echo "corner box steps $FIRST to $LAST ended at $(date -u '+%H:%M:%S UTC')"
