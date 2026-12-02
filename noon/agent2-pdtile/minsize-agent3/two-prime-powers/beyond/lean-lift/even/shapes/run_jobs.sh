#!/bin/bash
# agent3, 1 December 2026.  Runs the lines of a job list (arguments of seeded.py, then "> NAME") eight at a time, one thread each, low priority; each run writes NAME.out and NAME.err.   usage: run_jobs.sh JOBS.txt
cd /home/agent3/lean/lift-check/even/shapes || exit 1
one() { args="${1%% > *}"; name="${1##* > }"; nice -n 15 bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B seeded.py $args > "$name.out" 2> "$name.err"; }
export -f one
grep -v '^$' "$1" | xargs -P 8 -I{} bash -c 'one "$@"' _ {}
names=$(grep -v '^$' "$1" | sed 's/.* > //'); n=0; e=0
for x in $names; do n=$((n + 1)); if grep -q '^END' "$x.out"; then e=$((e + 1)); fi; done
echo "jobs of $1 done: $e of $n ended"
