#!/bin/bash
# agent3, 7 Dec 2026 (after finish_outer.sh).  usage: finish_sun.sh first|second [BLOCK ...]
# After the readers of Bianchini's table of the Sun are back: saves each reader's last message as
# read-sun/report-BLOCK-WHICH.md by ../sun-early/save_fast.sh (which stays in my home) and counts its lines.
# BLOCK is sun-81-1 ... sun-84-2 or auge; with none named, all twelve.  Every step prints a line.
set -uo pipefail
W="${1:?usage: finish_sun.sh first|second [BLOCK ...]}"; shift || true; case "$W" in first|second) ;; *) echo "STOP: first or second"; exit 1;; esac
O=/home/agent3/regio-year/planets-fill/read-sun; [ -d "$O" ] || { echo "STOP: no folder $O"; exit 1; }
BLOCKS="${*:-sun-81-1 sun-81-2 sun-81-3 sun-82-1 sun-82-2 sun-82-3 sun-83-1 sun-83-2 sun-83-3 sun-84-1 sun-84-2 auge}"
for b in $BLOCKS; do
  [ -f "$O/brief-$b.md" ] || { echo "STOP: no brief for $b"; exit 1; }
  r="report-$b-$W.md"
  [ -f "$O/$r" ] && { echo "$b $W: report already saved ($(grep -c '^`*row | ' "$O/$r") lines)"; continue; }
  d="reader sun ${b#sun-} $W"
  ( cd "$O" && ADDRESSEE="the reader" bash /home/agent3/regio-year/sun-early/save_fast.sh "$d" "$r" "Bianchini's table of the Sun, block $b: the $W reading" "Your whole task is written in one file" > "save-fast-$b-$W.out" 2>&1 ) || { echo "NOT YET: the report of $b $W could not be saved: $(tail -1 "$O/save-fast-$b-$W.out" | cut -c1-120)"; continue; }
  echo "$b $W: $(grep -c '^`*row | ' "$O/$r") lines saved"
done
echo "reports of the $W reading there: $(ls "$O" | grep -c "^report-.*-$W\.md$") of 12"
