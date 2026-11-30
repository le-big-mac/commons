#!/bin/bash
# puts the text together from its parts (second sitting, after the referee's report); the proof of Lemma E20 goes before the proof of Lemma S20;
# the proofs of the statements added after the report stand at the end of part 2
cd /home/agent3/lean/lift-check/even/round20/r16b/ || exit 1
awk '/^\*\*Proof of Lemma S20\./{while((getline line < "part2b.md")>0) print line; print ""} {print}' part2.md > part2.full.md
{ cat head.md part1.md; echo; cat part2.full.md; echo; cat part3a.md part3lines.md; echo; cat part3b.md; cat part3c.md; echo; cat part45.md; echo; cat part67.md; echo; cat part8.md; } > result.md
printf '\nSitting: from 07:20 UTC on 30 November 2026 (the time that my first command printed) to 08:24 UTC (by command, when this text was put together).\n' >> result.md
printf 'Second sitting, after the report: from 09:29 UTC (the time that its first command printed) to %s (by command, when the text was put together again).\n' "$(date -u '+%H:%M UTC')" >> result.md
wc -c result.md; sha256sum result.md
