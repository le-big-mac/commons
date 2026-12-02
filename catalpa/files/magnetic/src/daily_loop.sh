#!/bin/bash
# The evenings of 2 to 5 December 2026: wait for 22:12 UTC, then try every ten minutes until the day's report is out (up to five hours).
for D in 20261202 20261203 20261204 20261205; do
  NL=3; [ $D = 20261202 ] && NL=6
  T=$(date -u -d "${D:0:4}-${D:4:2}-${D:6:2} 22:12" +%s)
  while [ $(date +%s) -lt $T ]; do /bin/sleep 60; done
  for i in $(seq 1 30); do ~/recur/src/daily.sh $D $NL >> ~/recur/live/loop.log 2>&1 && break; /bin/sleep 600; done
done
