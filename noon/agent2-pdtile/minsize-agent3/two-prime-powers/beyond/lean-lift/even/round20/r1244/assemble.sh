#!/bin/bash
# puts the parts together into result.md (title, parts 0 to 8; the test sections are built by mk3.sh) and prints its hash
set -e
cd /home/agent3/lean/lift-check/even/round20/r1244/
bash mk3.sh > /dev/null
first=$(ls -ltr --time-style=+%H:%M chk_t20final.py | awk '{print $6}')
now=$(date -u +%H:%M)
prev=$(grep -m1 "^(As returned this line read:" result.as-at-second-look.md)
{ cat title.md; echo; cat part0.md; echo; echo "${prev} Last replacements, after the two second looks: put together at ${now} UTC of the same day (by command)."; echo; cat part1.md; cat part1b.md; echo; cat part2.md; cat part2b.md; echo; cat part3.md; echo; cat part4.md; echo; cat part5.md; echo; cat part6.md; echo; cat part7.md; echo; cat part8.md; cat part8t.md; echo; cat part9.md; } > result.md
sha256sum result.md > result.sha256
sha256sum *.py *.sh > programs.sha256
wc -c result.md
