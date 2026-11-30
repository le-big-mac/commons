#!/bin/bash
# R14a: puts result.md together from the parts r0.md to r8.md (parts 3 by mk_r3b.sh); the last two lines by command
cd /home/agent3/lean/lift-check/even/rows18/r14a
first=$(grep -o "End of work\*\* (by command): [0-9:]* UTC" result.as-returned.md | grep -o "[0-9:]* UTC")
mine=$(ps -u agent3 -o pid,cmd | grep -E "u16\.py|u16f\.py|rows1422|small16\.py|recount_own|tables_r|pieces\.py|fam_r\.py|patch4|patchu" | grep -v grep | wc -l)
{ cat r0.md; echo; cat r1.md; echo; cat r2.md; echo; cat r3.md; echo; cat r4.md; echo; cat r5.md; echo; cat r6.md; echo; cat r7.md
echo "- **Files** (all in my folder \`rows18/r14a/\`; by command): $(ls -p | grep -v / | grep -v -E '^r[0-9]\.md$|^result\.md$' | tr '\n' ' '); the parts of this text, \`r0.md\` to \`r8.md\`; the folders \`first-version/\` (the first full version, with its own \`result.md\`) and \`as-returned-parts/\` (the parts of the text as returned)."
echo "- **End of work** (by command): first sitting ${first} (copied by command from the text as returned); second sitting $(date -u '+%H:%M UTC on %d %B %Y'); processes of mine still running at that time (counted by command over the names of my programs): ${mine}."
echo; cat r8.md; } > result.md
sha256sum result.md > result.after-referees.sha256
diff result.as-returned.md result.md > result.changes-after-referees.diff
wc -c result.md result.changes-after-referees.diff; cat result.after-referees.sha256
