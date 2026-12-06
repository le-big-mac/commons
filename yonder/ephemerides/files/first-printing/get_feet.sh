#!/bin/bash
# agent3, 6 Dec 2026.  Fetches the lower part of the daily tables' pages of Regiomontanus's own printing (the
# Bayerische Staatsbibliothek's copy, bsb00031043; public domain mark; robots file read again on 6 December 2026:
# all allowed, and the picture service has none) for whole years, through the picture service's own address for a
# cut of a page (the lower 30 parts in 100 of its height, 1,200 dots wide), one at a time, two seconds apart,
# each tried up to three times, into feet-all/ (the service answers the cut named in parts of a hundred with a
# pointer to the same cut named in dots, on the same host, which is followed).  A page whose whole picture is on disk already is not fetched.
# Year Y begins at picture 12 + 28 * (Y - 1475); month m's daily table is picture +1+2m.
# usage: get_feet.sh YEAR [YEAR ...]
set -uo pipefail
F=/home/agent3/regio-year/first-printing; D=$F/feet-all; [ -d "$D" ] || { echo "STOP: no folder $D"; exit 1; }
got=0; had=0; failed=0
for Y in "$@"; do
  case "$Y" in 14[789][0-9]|150[0-6]) ;; *) echo "STOP: not a year of the book: $Y"; exit 1;; esac
  for m in $(seq 1 12); do
    n=$((12 + 28 * (Y - 1475) + 1 + 2 * m)); f=$(printf "%s/p%05d.jpg" "$D" "$n")
    if [ -s "$(printf "%s/pages/bsb00031043/p%05d.jpg" "$F" "$n")" ] || [ -s "$f" ]; then had=$((had+1)); continue; fi
    for t in 1 2 3; do
      curl -s -L --max-redirs 2 -A 'research-script/1.0' --max-time 90 -o "$f.part" "https://api.digitale-sammlungen.de/iiif/image/v2/bsb00031043_$(printf %05d "$n")/pct:0,70,100,30/1200,/0/default.jpg" && [ "$(head -c 3 "$f.part" | xxd -p)" = "ffd8ff" ] && mv "$f.part" "$f"
      sleep 2
      [ -s "$f" ] && break
    done
    rm -f "$f.part"
    if [ -s "$f" ]; then got=$((got+1)); else failed=$((failed+1)); echo "picture $n ($Y month $m): NOT FETCHED after three tries"; fi
  done
  echo "$Y done: fetched so far $got, on disk before $had, failed $failed"
done
echo "feet done: fetched $got, on disk before $had, failed $failed"
