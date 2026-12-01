#!/bin/bash
# T22: part 3 from its pieces: the head (with the lines of the scans), the clause table, the runs, the tail
cd /home/agent3/lean/lift-check/even/round22/t22/ || exit 1
bash make_scans.sh nbhd-record.out nbhd-record-x5.out nbhd-record-x7.out nbhd-1444-x5.out > scans.md
bash make_p3.sh > /dev/null; bash make_p3b.sh > /dev/null; bash make_p3c.sh > /dev/null
{
  awk -v f=scans.md '{ if ($0 == "SCANS") { while ((getline line < f) > 0) print line } else print }' p3_head.md; echo
  cat p3_asserts.md; echo
  cat p3_runs.md; echo
  cat p3_rows.md; echo
  cat p3_after.md; echo
  cat p3_tail.md
} > part3.md
grep -c 'SCANS' part3.md; wc -c part3.md
