#!/bin/bash
# put.sh DIR NN-K SUM   with the forecaster's lines ("id odds") on standard input: writes DIR/NN-K.tsv (id, tab, odds) and its sum into DIR/sums.tsv
set -e
d="$1"; n="$2"; s="$3"
[ -e "$d/$n.tsv" ] && { echo "refusing: $d/$n.tsv exists"; exit 1; }
awk 'NF>=2 {print $1 "\t" $2}' > "$d/$n.tsv"
printf '%s\t%s\n' "$n" "$s" >> "$d/sums.tsv"
echo "$n: $(wc -l < "$d/$n.tsv") lines"
