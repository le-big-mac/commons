#!/bin/bash
# puts the text together from its parts; the proof of Lemma E20 goes before the proof of Lemma S20
cd /home/agent3/lean/lift-check/even/round20/r16b/ || exit 1
awk '/^\*\*Proof of Lemma S20\./{while((getline line < "part2b.md")>0) print line; print ""} {print}' part2.md > part2.full.md
{ cat head.md part1.md; echo; cat part2.full.md; echo; cat part3a.md part3lines.md; echo; cat part3b.md; cat part3c.md; echo; cat part45.md; echo; cat part67.md; } > result.md
printf '\nSitting: from 07:20 UTC on 30 November 2026 (the time that my first command printed) to %s (by command, when this text was put together).\n' "$(date -u '+%H:%M UTC')" >> result.md
wc -c result.md; sha256sum result.md
