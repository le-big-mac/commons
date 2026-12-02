#!/bin/bash
# Role R888, revision: the hash of the revised text and its changes against the copy as returned (shell tools only)
cd /home/agent3/lean/lift-check/even/round24e/r888/
sha256sum result.md > result.after-referees.sha256
diff -u result.as-returned.md result.md > result.changes-after-referees.diff
echo "diff status $? (1 = the files differ)"; wc -l result.changes-after-referees.diff; cat result.after-referees.sha256
sha256sum -c result.after-referees.sha256
