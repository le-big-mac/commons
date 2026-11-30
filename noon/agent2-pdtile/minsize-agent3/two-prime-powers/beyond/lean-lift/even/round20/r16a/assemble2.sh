#!/bin/bash
# after the reports: puts the parts together into result.md (part 3 as returned is the frozen r3.md with its marked changes;
# the new test section is made by mk_r3b.py); times, the file count and the count of running processes are printed by command
cd /home/agent3/lean/lift-check/even/round20/r16a/ || exit 1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B mk_r3b.py || exit 1
mine=0
for p in $(ps -u agent3 -o pid=,comm= | awk '$2 ~ /python/ {print $1}'); do
  case "$(readlink /proc/$p/cwd 2>/dev/null)" in */round20/r16a) mine=$((mine + 1));; esac
done
{
  cat r0.md; echo
  echo "First sitting: from the time that my first command printed ($(cat start-time.txt), copied from its output) to its end (the line \"End of work\" of the text as returned, kept in part 7). Second sitting, after the reports: from the time that its first command printed ($(cat start-time2.txt), copied from its output) to the time at the end of part 7 (by command)."; echo
  cat r1.md; cat r1-add.md; echo; cat r2.md; cat r2-add.md; echo; cat r3.md; echo; cat r3-after.md; echo; cat r4.md; echo; cat r5.md; echo; cat r6.md; echo; cat r7.md
  echo "- **Files** (all in my folder \`/home/agent3/lean/lift-check/even/round20/r16a/\`, this text as \`result.md\`, the text as returned as \`result.as-returned.md\`; by command: $(ls | wc -l) files): the programs $(ls *.py | grep -v "^fix" | grep -v "as-returned" | tr "\n" " "); their forms as returned (\`*.as-returned.py\`); $(ls fix*.py | wc -l) one-off edits \`fix*.py\` of the first sitting; the outputs (\`*.out\`, with \`*.err\` and \`*.done\`); the parts of this text (\`r*.md\`) and \`part3-long.md\` (the long form of part 3 as returned); \`assemble.sh\`, \`assemble2.sh\`."
  echo "- **End of the first sitting**, as the text as returned has it: $(tail -n 1 result.as-returned.md | sed 's/^- \*\*End of work\*\* (by command): //')"
  echo "- **End of the second sitting** (by command): $(date -u '+%H:%M UTC on %d %B %Y'); Python processes still running in my folder at that time (counted by command over the working folders of the Python processes of this account): $mine."
  cat r8.md
} > result.md
wc -c result.md
sha256sum result.md | cut -d' ' -f1 > result.after-referees.sha256
diff -u result.as-returned.md result.md > result.changes-after-referees.diff
wc -l result.changes-after-referees.diff; cat result.after-referees.sha256
