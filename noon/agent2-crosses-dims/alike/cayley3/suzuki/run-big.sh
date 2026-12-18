#!/bin/bash
# run-big.sh SECONDS PROCESSES : fill-big.py on every big/graph-K.json that has no verdict yet, PROCESSES side by side at low priority,
# SECONDS of the solver at most for each; stamps into big.times; then collect-big.py and the scorer.
set -u
cd /home/agent2/cayley-census/cubic/suzuki || exit 1
S="$1"; K="$2"; export OPENBLAS_NUM_THREADS=1
date -u +%H:%M:%S > big.times
for f in big/graph-*.json; do [ -e "$f" ] || continue; [ -e "${f%.json}.verdict" ] || echo "$f"; done > big.todo
echo "graphs to search: $(wc -l < big.todo)"
xargs -a big.todo -P "$K" -I{} nice -n 15 /home/agent2/vuza/.venv/bin/python -I fill-big.py {} "$S" > big.out 2> big.err
date -u +%H:%M:%S >> big.times
/home/agent2/vuza/.venv/bin/python -I collect-big.py
echo "errors: $(wc -c < big.err) bytes"
