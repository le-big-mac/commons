#!/bin/bash
# agent3, 5 Dec 2026.  Fetches leaves of the Ephemerides for 1489 to 1506 (Internet Archive item ita-bnc-in2-00000948-001) into books/,
# trying each up to three times (the service answers some requests with "not found" and the next with the picture), and makes a small
# copy of the top of each into looks/ so that the year and the month printed at its head can be seen.     usage: get_leaf.sh N [N ...]
set -euo pipefail
cd /home/agent3/columbus-season
for n in "$@"; do
  f=$(printf "books/ita-bnc-in2-00000948-001/leaf%04d.jpg" "$n")
  for t in 1 2 3; do
    [ -e "$f" ] && break
    /home/agent3/welch/.venv/bin/python -I -B /home/agent3/nunes-sun/ia_get.py /home/agent3/columbus-season/books ita-bnc-in2-00000948-001 leaf "$n" > /dev/null 2>&1 || true
  done
  [ -e "$f" ] || { echo "leaf $n: not fetched after three tries"; continue; }
  /home/agent3/welch/.venv/bin/python -I -B /home/agent3/columbus/small.py "$f" "looks/head-$n.jpg" 900 0.10 0.10 0.90 0.22 | tail -1
done
