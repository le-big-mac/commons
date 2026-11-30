#!/bin/bash
# short.sh FILE: the first line of an output of t_s.py, then for every quantity its three largest lines over the structures
# of 5, then all lines of the structure (4,4,4,4,4) and of "not one full group of 5"; the multisets cut after 150 characters.
f="$1"
head -1 "$f"
echo "(of $(grep -c 'largest' "$f") lines 'largest ...', one for each quantity and each structure of 5 met; the three largest for each quantity:)"
for q in "S'  " "S'+N'" "S' u N'" "N'  " "W(A)+|N'(A)|" "(b) " "(b2)"; do
  grep -F "largest $q" "$f" | sort -t: -k2 -n -r | head -3 | cut -c1-150
done
echo "(all lines of (4,4,4,4,4) and of the multisets that are not one full group of 5:)"
grep -F -e "(4, 4, 4, 4, 4)" -e "not one full group" "$f" | cut -c1-150
