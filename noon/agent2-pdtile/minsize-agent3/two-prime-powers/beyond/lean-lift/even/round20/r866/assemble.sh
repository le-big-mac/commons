#!/bin/bash
# puts the parts together into result.md (the time of putting together is written into part 0 by command)
cd /home/agent3/lean/lift-check/even/round20/r866/
END=$(date -u +%H:%M)
cat r3a.md r3b.md r3c.md r3d1.md r3d2a.md r3d2b.md r3e.md r3f.md > r3.md
{ cat r0.md; sed "s/@@END@@/$END/" r0tail.txt; echo; cat r1.md r1b.md; echo; cat r2.md r2b.md; echo; cat r3.md; echo; cat r4.md r4b.md; echo; cat r5.md r5b.md; echo; cat r6.md r6b.md; echo; cat r7.md r7b.md; echo; cat r8.md; } > result.md
wc -c result.md; grep -c "@@" result.md; grep -c "^## " result.md; echo "put together at $END UTC"
