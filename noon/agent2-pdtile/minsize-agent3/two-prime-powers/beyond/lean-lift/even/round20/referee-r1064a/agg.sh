#!/bin/bash
# referee: over all my pair outputs, the largest numbers by case (P* = the set of the proof of Lemma A; exact = Z four equal elements)
grep -h "^C1 \|^C2a \|^C2b " tp-target-11.out tp-random-12.out ts-41-t0.out ts-42-t1.out tc-51.out t411-61.out todd-81.out 2>/dev/null | \
  sed 's/ | /|/g' | awk -F'|' '{
    split($1, a, "  +met"); c = a[1]; gsub(/ +$/, "", c);
    match($1, /met +[0-9]+/); n = substr($1, RSTART + 3, RLENGTH - 3) + 0;
    match($2, /max +[0-9]+/); p = substr($2, RSTART + 3, RLENGTH - 3) + 0;
    match($2, /there +[0-9]+|bound +[0-9]+/); b = substr($2, RSTART, RLENGTH); gsub(/[^0-9]/, "", b); b += 0;
    ex = $NF; match(ex, /[0-9]+/); e = substr(ex, RSTART, RLENGTH) + 0;
    N[c] += n; if (p > P[c]) { P[c] = p; B[c] = b } if (e > E[c]) E[c] = e
  } END { for (c in N) printf "%-18s pairs of classes %6d | largest P* %4d (its bound there %4d) | largest exact %4d\n", c, N[c], P[c], B[c], E[c] }' | sort
