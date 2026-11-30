#!/bin/bash
# starts the next jobs of queue.txt while fewer than two of my recorded processes are alive; prints what is running and what is left
cd /home/agent3/lean/lift-check/even/round20/r866/
alive=0
for f in u-*.pid v-*.pid; do [ -e "$f" ] || continue; p=$(cat $f); if [ -d /proc/$p ]; then alive=$((alive+1)); fi; done
while [ "$alive" -lt 2 ]; do
  line=$(head -1 queue.txt); [ -z "$line" ] && break
  tail -n +2 queue.txt > queue.tmp; mv queue.tmp queue.txt
  set -- $line; name=$1; shift
  bash run_test.sh $name "$@"; alive=$((alive+1)); echo "started $name"
done
echo "alive $alive, left in queue $(grep -c . queue.txt), $(date -u +%H:%M:%S)"
