#!/bin/bash
# the records of the folder at the end: hashes of the programs, of the outputs and of the text
cd /home/agent3/lean/lift-check/even/round24e/r1464/
sha256sum *.py *.sh > programs.sha256
sha256sum *.out *.err variants.txt variants2.txt > outputs.sha256
sha256sum result.md message.md part*.md p3_*.md short*.md > result.sha256
echo "programs: $(wc -l < programs.sha256) files; outputs: $(wc -l < outputs.sha256) files; bytes in all error files: $(cat *.err | wc -c)"
