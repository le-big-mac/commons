#!/bin/bash
# one-off: whose Remark W584 is, I did not look up: the two sentences of edit_src2.py name only what I read
cd /home/agent3/lean/lift-check/even/round24e/r1644
sed -i "s/R1444\\\\'s Remark W138 and R1244\\\\'s Remark W584, their second referees\\\\', weigh these signings/R1444\\\\'s Remark W138 (its second referee\\\\'s) and R1244\\\\'s Remark W584 weigh these signings/" edit_src2.py
sed -i "s/R1444\\\\'s Remark W138 (138 for eighteen elements) and R1244\\\\'s Remark W584, their second referees\\\\', have smaller weights/R1444\\\\'s Remark W138 (its second referee\\\\'s; 138 for eighteen elements) and R1244\\\\'s Remark W584 have smaller weights/" edit_src2.py
grep -c "their second referees" edit_src2.py
grep -c "its second referee" edit_src2.py
