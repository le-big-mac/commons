#!/bin/bash
# R886: reads the outputs of test886.py and prints, for each, the head line, the counters and the largest values over its kinds (no computing)
cd /home/agent3/lean/lift-check/even/round22/r886/ || exit 1
for f in "$@"; do
  echo "== $f"; head -1 "$f"
  grep -E "equal to the formula|held directly|laid at a second level|^   kind:|unions special|union special" "$f"
  for key in "largest |S'|:" "largest |S'| + |N'|:" "largest row:" "largest T_Y:" "largest T_X or T_X':" "largest n1:"; do
    echo "   max over kinds of [$key] $(grep -F "$key" "$f" | awk -F': ' '{print $NF}' | sort -n | tail -1)"
  done
  echo "   max of [largest n1] over the kinds with n1 <= 96: $(grep -F "largest n1:" "$f" | grep "^   n1 <= 96" | awk -F': ' '{print $NF}' | sort -n | tail -1)"
  echo "   max of [largest |S'|] over the kinds with B (6,4,4,4,4): $(grep -F "largest |S'|:" "$f" | grep "B (6,4,4,4,4)" | awk -F': ' '{print $NF}' | sort -n | tail -1)"
done
