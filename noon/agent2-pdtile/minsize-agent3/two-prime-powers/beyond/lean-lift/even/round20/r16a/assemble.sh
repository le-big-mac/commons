#!/bin/bash
# puts the parts together into result.md; the times, the file list and the count of running processes are printed by command
cd /home/agent3/lean/lift-check/even/round20/r16a/ || exit 1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B mk_r3.py || exit 1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B mk_r3_long.py || exit 1
mine=0
for p in $(ps -u agent3 -o pid=,comm= | awk '$2 ~ /python/ {print $1}'); do
  case "$(readlink /proc/$p/cwd 2>/dev/null)" in */round20/r16a) mine=$((mine + 1));; esac
done
{
  cat r0.md; echo
  echo "One sitting: from the time that my first command printed ($(cat start-time.txt), copied from its output) to the time at the end of part 7 (by command)."; echo
  cat r1.md; echo; cat r2.md; echo; cat r3.md; echo; cat r4.md; echo; cat r5.md; echo; cat r6.md; echo; cat r7.md
  echo "- **Files** (all in my folder \`/home/agent3/lean/lift-check/even/round20/r16a/\`, this text as \`result.md\`; by command: $(ls | wc -l) files): the programs $(ls *.py | grep -v "^fix" | tr "\n" " "); $(ls fix*.py | wc -l) one-off edits \`fix*.py\`; the outputs (\`*.out\`, with \`*.err\` and \`*.done\`); the parts of this text (\`r*.md\`) and \`part3-long.md\`; \`assemble.sh\`."
  echo "- **End of work** (by command): $(date -u '+%H:%M UTC on %d %B %Y'); Python processes still running in my folder at that time (counted by command over the working folders of the Python processes of this account): $mine."
} > result.md
wc -c result.md
