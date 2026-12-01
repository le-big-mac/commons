#!/bin/bash
# builds result.md from the part files (parts/p3.md is made from the outputs by mk_p3.sh)
cd /home/agent3/lean/lift-check/even/round22/w18/
bash mk_p3.sh
{ cat parts/p0.md; echo; cat parts/p1.md; echo; cat parts/p2.md; echo; cat parts/p3.md; echo; cat parts/p4.md; } > result.md
wc -c -w result.md parts/p3.md
grep -c "REMARK13EXAMPLE\|REMARK14LINE" result.md
