#!/bin/bash
# T22: the last step: the times into part 0, part 3 from its pieces, result.md from the parts
cd /home/agent3/lean/lift-check/even/round22/t22/ || exit 1
T1=$(date -u +%H:%M)
bash make_part3.sh
bash assemble.sh
echo "placeholders left: $(grep -c 'PART0-\|^SCANS$\|^TABLE$' result.md)"
for f in *.err; do s=$(wc -c < "$f"); if [ "$s" != "0" ]; then echo "non-empty: $f ($s bytes)"; fi; done
