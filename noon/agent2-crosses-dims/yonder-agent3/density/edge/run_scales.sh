#!/bin/bash
# agent3, 13 Dec 2026.  The whole-number search for the edge table at scales 2, 3, 6 (Lambda = 21 times the scale), one
# after the other; stops at the first that the solver can fill.  8 GiB cap, 8 workers, 1100 s each.
set -uo pipefail
cd /home/agent3/crosses/density/edge
ulimit -v 8388608; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for sc in 2 3 6; do
  timeout 1300 /home/agent3/welch/.venv/bin/python -I -B edge_exact_b.py edge-exact-scale$sc.json 1100 $((2000 * sc)) $((21 * sc)) 8 $sc 2>&1 | tail -2
  if [ -f edge-exact-scale$sc.json ]; then echo "FOUND at scale $sc"; break; fi
done
echo "END at $(date -u '+%H:%M:%S UTC')"
