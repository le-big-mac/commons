#!/bin/bash
cd /home/agent3/lean/lift-check/even/round24e/referee-r1266b/
echo "== eighteen elements (n18ref.py):"
for f in n18-1925 n18-25025 n18-875 n18-1225 n18-9625; do head -1 $f.out | sed 's/: ASSERTED//g' | cut -c1-200; sed -n '2p' $f.out | cut -c1-70; done
grep -h -o '[0-9]* multisets: [0-9]* large' n18-1925.out n18-25025.out n18-875.out n18-1225.out n18-9625.out | awk '{a+=$1; b+=$3} END {print "   in all:", a, "multisets,", b, "large,", a-b, "not large"}'
echo "== climbs (hc18.py, hc18b.py):"; cat hc18-175.out hc18b-1225.out hc18b-1925.out hc18b-875.out 2>/dev/null | cut -c1-200
echo "== own argument (top5.py):"; cat top5-25.out top5-125.out | cut -c1-330
echo "== the row (s24ref.py, s24one.py):"
for f in s24-1575 s24-525 s24-4725 s24-17325 s24-675 s24-3465 s24one-1575 s24one-525 s24one-4725; do test -e $f.out && { grep -h 'referee.s test' $f.out | cut -c1-200; grep -h "^      (" $f.out; grep -h "largest |N'| of a union" $f.out; grep -h 'both large: most' $f.out; grep -h "largest |S'| [0-9]" $f.out; }; done
cat s24-1575.out s24-525.out s24-4725.out s24-17325.out s24-675.out s24-3465.out s24one-*.out 2>/dev/null | grep "^      (" | tr -d "[],()'" | awk '{k=$1" "$2; n[k]+=$3; if ($4>s[k]) s[k]=$4; if ($5>t[k]) t[k]=$5; if ($6>u[k]) u[k]=$6; h[k]+=$7; all+=$3} END {for (k in n) print "   in all,", k, "large unions:", n[k], "multisets (heavy", h[k] "), largest S'\''", s[k], ", S'\''+N'\''", t[k], ", outside F_0", u[k]; print "   multisets of the row in all:", all}' | sort
echo "== error files, bytes: $(cat *.err | wc -c)"
