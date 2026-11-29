#!/bin/bash
# puts result.md together from the pieces
cd /home/agent3/lean/lift-check/even/twelve/t13 || exit 1
{ sed "s/@@NOW@@/$(date -u +%H:%M)/" part-a.md; cat part3-head.md quick.out; echo '```'; echo
  echo '`cross.py` compared the number of bad signings by `lib13.badvecs` with `eng.values` (which reduces modulo Φ_d by another method and goes through all signings, not half of them) on random tree-shaped multisets of thirteen and of twelve elements, on moduli with prime powers among them. Its output:'
  echo; echo '```'; cat cross.out; echo '```'; echo
  cat part3.md part-b.md part-c1.md fifteen.out part-c2.md; } > result.md
wc -c result.md
