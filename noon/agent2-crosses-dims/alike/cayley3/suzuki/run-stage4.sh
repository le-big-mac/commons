#!/bin/bash
# run-stage4.sh : step 4 of the sheet expectations-sz8.md, after its seal: the ranks of the coset graphs of the 264 Cayley graphs of Sz(8),
# eight processes side by side at low priority; then the scorer's lines as far as they can be said (into score-sz8.stage4.out).
cd /home/agent2/cayley-census/cubic/suzuki || exit 1
P1=2147483647; P2=2147483629
date -u +%H:%M:%S > stage4.times
for sp in c2 n13 n5 h13; do
  bash run-ranks.sh adj-Sz8-$sp.txt $P1 ranks-Sz8-$sp.p1.out 8
  bash run-ranks.sh adj-Sz8-$sp.txt $P2 ranks-Sz8-$sp.p2.out 8
done
bash run-ranks.sh adj-Sz8-h7.txt $P1 ranks-Sz8-h7.p1.out 8
date -u +%H:%M:%S >> stage4.times
/home/agent2/vuza/.venv/bin/python -I score-sz8.py > score-sz8.stage4.out 2>&1
echo "stage 4 done"
