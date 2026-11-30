#!/bin/bash
# puts result.md together from the pieces and from the outputs of the runs (shell tools only)
cd /home/agent3/lean/lift-check/even/seventeen/t17 || exit 1
head -q -n 1 run-family-11.out run-near-12.out run-tree-13.out run-rows-21.out run-c16-22.out run-y2-31.out run-n7-32.out run-family-33.out run-deep-34.out run-a11-23.out run-c5-51.out run-near-52.out run-rows-53.out > lines-run.txt
head -q -n 1 srch-15015-41.out srch-255255-42.out srch-45045-43.out | cut -c1-200 > lines-srch.txt
# largest met, merged over the runs: key = everything before the last field
cat run-*.out | grep "largest met:" | grep -v "'level'\|'pure5'\|(11, (\|'total', (\|'II outside N'\|'III', \|total with (i)" | sed 's/^  largest met: //' | awk '{v=$NF; k=$0; sub(/ [0-9]+$/,"",k); if(!(k in m) || v+0>m[k]) m[k]=v+0} END{for(k in m) print k": "m[k]}' | sort > lines-max.txt
# by 3-split: largest total met, largest II outside N, largest III, beside the row
cat run-*.out | grep "largest met: ('total', (\|largest met: ('II outside N', (\|largest met: ('III', (" | sed 's/^  largest met: //' | awk '{v=$NF; k=$0; sub(/ [0-9]+$/,"",k); if(!(k in m) || v+0>m[k]) m[k]=v+0} END{for(k in m) print k" "m[k]}' | sed "s/, /,/g; s/,)/)/g; s/^('total',/total /; s/^('II outside N',/II /; s/^('III',/III /; s/)) /) /" | sort > lines-split-raw.txt
awk 'NR==FNR{if($1=="total") t[$2]=$3; if($1=="II") i2[$2]=$3; if($1=="III") i3[$2]=$3; next} /^\| \(/{s=$2; if(s=="(15,1,1)"){printf "%s: largest count met %s (row 17394)\n", s, t[s]; next} printf "%s: largest count met %s (row %s); II outside N: met %s (column %s); III: met %s (column %s)\n", s, t[s], $10, ((s in i2) ? i2[s] : "-"), $6, ((s in i3) ? i3[s] : "-"), $8}' lines-split-raw.txt tables17.out > lines-split.txt
( for f in run-family-11.out run-family-33.out run-deep-34.out; do echo "$f:"; grep "main split" $f | sed 's/^  main split, structures (5,7,11,13,17), (vii,viii,ix): (True, (True, True, True, True, True), /  (vii), (viii), (ix) = /; s/)  multisets:/  multisets:/'; done ) > lines-fam.txt
cut -c1-420 named17.out > lines-named.txt
( tail -n 1 cross17-small.out; cut -c1-400 cross17-big.out ) > lines-cross.txt
awk -v RUN=lines-run.txt -v MAX=lines-max.txt -v SPL=lines-split.txt -v FAM=lines-fam.txt -v NAM=lines-named.txt -v CRO=lines-cross.txt '
function put(f,  l){while((getline l < f) > 0) print l; close(f)}
$0=="RUNLINES"{put(RUN); next} $0=="SRCHLINES"{put("lines-srch.txt"); next} $0=="MAXLINES"{put(MAX); print ""; put(SPL); next} $0=="FAMLINES"{put(FAM); next} $0=="NAMEDLINES"{put(NAM); next} $0=="CROSSLINES"{put(CRO); next} {print}' text-3a.md > text-3.md
NOW="$(date -u "+%H:%M UTC")"
sed "s/put together at ENDTIME./put together at $NOW./" text-7.md > text-7.final.md
( cat text-0.md text-1.md; echo; cat text-2.md; echo; cat text-3.md; echo; cat text-456.md; echo; cat text-7.final.md ) | awk '{ isl = ($0 ~ /^- /); if (isl && prev != "" && !prevl) print ""; print; prev = $0; prevl = isl }' | cat -s > result.md
sha256sum result.md > result.sha256
wc -c result.md; date -u
