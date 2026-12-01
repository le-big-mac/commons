#!/bin/bash
# R1264, after the reports: fills the numbers, puts result.md together, writes its hash, the diff and the hashes of programs and outputs.
cd /home/agent3/lean/lift-check/even/round22/r1264/ || exit 1
bash fill3f.sh; grep -q "@@" part3f.md part0.md && { echo "a placeholder is left"; exit 1; }
bash assemble2.sh || exit 1
sha256sum result.md > result.after-referees.sha256
diff -u result.as-returned.md result.md > result.changes-after-referees.diff
sha256sum *.py *.sh > programs.after-referees.sha256
sha256sum *.out > outputs.after-referees.sha256
wc -l result.changes-after-referees.diff programs.after-referees.sha256 outputs.after-referees.sha256
cat result.after-referees.sha256
sha256sum result.as-returned.md
