#!/bin/bash
# compares the table of the author's s-all5-heavy.out with the two halves of all5ref.py, row by row
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266b/
grep -E '^\s+\([0-9, ]+\)\s+(True|False)' ../r1266/s-all5-heavy.out | sed 's/, /,/g' | awk '{print $1, $2, $3, $4, $5, $6}' | sort > cmp5-author.txt
cat all5ref-0.out all5ref-1.out | grep -E '^\s+\([0-9, ]+\)\s+(True|False)' | sed 's/, /,/g' | awk '{k=$1" "$2; n[k]+=$3; if ($4>a[k]) a[k]=$4; if ($5>b[k]) b[k]=$5; if ($6>c[k]) c[k]=$6} END {for (k in n) print k, n[k], a[k]+0, b[k]+0, c[k]+0}' | sort > cmp5-mine.txt
echo "rows: author $(wc -l < cmp5-author.txt), mine $(wc -l < cmp5-mine.txt); rows that differ:"
diff cmp5-author.txt cmp5-mine.txt && echo "none: the two tables are equal row by row (list, both large, multisets, largest S', largest S'+N', largest N')"
grep -h 'all5 on Z_15' all5ref-0.out all5ref-1.out
