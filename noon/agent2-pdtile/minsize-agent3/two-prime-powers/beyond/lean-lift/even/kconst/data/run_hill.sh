#!/bin/bash
# a batch of hill-climbing runs, niced, each under the 2 GiB bound
cd ~/pq2/ksearch
i=0
for spec in "45 12" "45 14" "45 16" "105 12" "105 14" "105 16" "135 16" "27 16" "63 14" "75 12" "315 16" "225 14"; do
  set -- $spec; i=$((i+1))
  nice -n 10 bash ~/bin/cap2g.sh ~/welch/.venv/bin/python khill.py $1 $2 $((100+i)) 3000 6 > hill-$1-$2.out 2>&1 &
done
wait
grep -h "^BEST" hill-*.out
