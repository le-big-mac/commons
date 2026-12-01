#!/bin/bash
# builds result.md after the referees' reports: parts 0, 1, 2, 3 (as returned, by mk_p3.sh, then the added tests by mk_p3b.sh), 4 to 7, 8
cd /home/agent3/lean/lift-check/even/round22/w18/
bash mk_p3.sh > /dev/null
bash mk_p3b.sh
{ cat parts/p0.md; echo; cat parts/p1.md; echo; cat parts/p2.md; echo; cat parts/p3.md; echo; cat parts/p4.md; echo; cat parts/p5.md; } > result.md
wc -c -w result.md parts/p3.md
grep -c "REMARK13EXAMPLE\|REMARK14LINE\|THREE_UNIONS\|UNPROBED_F\|REPLACE_SLIP\|@@" result.md
# NOTE after the second looks: result.md is no longer built by this script; it is made by edit8.py from result.as-at-second-look.md and p6-second-looks.md. Running this script again would undo the last replacements.
