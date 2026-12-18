#!/bin/bash
# run-ranks.sh ADJ-FILE P OUT [PROCESSES] : ranks.c on every graph of ADJ-FILE modulo the prime P, in PROCESSES parts side by side
# (default 8, each at low priority); the parts' lines are put together in the order of the graphs into OUT; stamps into OUT.times.
set -u
cd /home/agent2/cayley-census/cubic/suzuki || exit 1
ADJ="$1"; P="$2"; OUT="$3"; K="${4:-8}"
N=$(wc -l < "$ADJ"); date -u +%H:%M:%S > "$OUT.times"
for ((i = 0; i < K; i++)); do
  A=$(( N * i / K )); B=$(( N * (i + 1) / K ))
  nice -n 15 ./ranks "$ADJ" "$A" "$B" "$P" > "$OUT.part$i" 2> "$OUT.part$i.err" &
done
wait
cat "$OUT".part[0-9]* | sort -n > "$OUT"; date -u +%H:%M:%S >> "$OUT.times"
L=$(wc -l < "$OUT"); E=$(cat "$OUT".part*.err | wc -c)
echo "$ADJ: $N graphs, $L lines of ranks modulo $P, $E bytes of errors"
