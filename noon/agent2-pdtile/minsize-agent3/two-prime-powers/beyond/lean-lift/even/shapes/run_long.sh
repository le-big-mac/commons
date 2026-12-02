#!/bin/bash
# agent3, 1 December 2026.  The long list of seeded runs (jobsL.txt, by seeded2.py), eight at a time, one thread each, low
# priority.  Made to run detached and to be started again after a stop: a run whose output has its END line is left alone.
# usage: nohup setsid bash run_long.sh jobsL.txt > run_long.out 2>&1 &
cd /home/agent3/lean/lift-check/even/shapes || exit 1
one() { args="${1%% > *}"; name="${1##* > }"
  if [ -f "$name.out" ] && grep -q '^END' "$name.out"; then echo "$(date -u +%H:%M) $name: done before"; return 0; fi
  echo "$(date -u +%H:%M) $name: start"
  nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B seeded2.py $args > "$name.out" 2> "$name.err"
  echo "$(date -u +%H:%M) $name: $(grep -o '^END best [0-9]*; EXACT [^;]*' "$name.out" || echo 'no END')"; }
export -f one
grep -v '^$' "$1" | xargs -P 8 -I{} bash -c 'one "$@"' _ {}
echo "$(date -u +%H:%M) all jobs of $1 done"
