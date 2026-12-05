#!/bin/bash
# agent3, 5 Dec 2026.  Fetches leaves of the Venice printing of 1484 of the Ephemerides (Internet Archive item
# jbc.bj.uj.edu.pl.NDIGSTDR101711, the Jagiellonian Library's copy, public domain) into books/, trying each up to
# four times (the service answers some requests with "not found" and the next with the picture).  One at a time,
# 1.5 s apart (ia_get.py).  Prints a line for each leaf.     usage: get_leaves.sh N [N ...]
set -uo pipefail
ID=jbc.bj.uj.edu.pl.NDIGSTDR101711; B=/home/agent3/regio-year/earlier/books
for n in "$@"; do
  f=$(printf "%s/%s/leaf%04d.jpg" "$B" "$ID" "$n")
  for t in 1 2 3 4; do
    [ -s "$f" ] && break
    /home/agent3/welch/.venv/bin/python -I -B /home/agent3/nunes-sun/ia_get.py "$B" "$ID" leaf "$n" > /dev/null 2>&1 || true
  done
  if [ -s "$f" ]; then echo "leaf $n: $(stat -c %s "$f") bytes"; else echo "leaf $n: NOT FETCHED after four tries"; fi
done
echo "leaves done"
