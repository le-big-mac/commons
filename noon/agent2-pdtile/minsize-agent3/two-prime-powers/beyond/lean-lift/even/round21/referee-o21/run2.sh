#!/bin/bash
# The referee's copies share at most two Python processes at a time: two locks, tried without waiting.
# usage: bash run2.sh program.py args...   (runs through cap2g.sh, 2 GB, one thread, ended after 715 seconds)
cd /home/agent3/lean/lift-check/even/round21/referee-o21/ || exit 1
for L in .lock1 .lock2; do
  exec 9>"$L"
  if flock -n 9; then
    exec timeout 715 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B "$@"
  fi
  exec 9>&-
done
echo "BUSY: two processes are running; try again in a later command" >&2
exit 75
