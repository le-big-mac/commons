#!/bin/bash
# agent3, 5 Dec 2026.  Fetches page pictures of Regiomontanus's own printing of the Ephemerides (Nuremberg 1474)
# from the Bayerische Staatsbibliothek's copy (bsb00031043; public domain mark; its robots file allows all and
# its picture service has none: read on 5 December 2026), at full size, into pages/bsb00031043/, one at a time,
# two seconds apart, each tried up to three times.  Picture N is the N-th of the 915 in the library's own count.
# In that copy the year Y begins at picture 12 + 28 * (Y - 1475); month m: the daily table at +1+2m, the aspects
# at +2+2m.     usage: get_pages.sh N [N ...]
set -uo pipefail
D=/home/agent3/regio-year/first-printing/pages/bsb00031043; [ -d "$D" ] || mkdir "$D"
for n in "$@"; do
  f=$(printf "%s/p%05d.jpg" "$D" "$n")
  for t in 1 2 3; do
    [ -s "$f" ] && break
    curl -s -A 'research-script/1.0' --max-time 120 -o "$f.part" "https://api.digitale-sammlungen.de/iiif/image/v2/bsb00031043_$(printf %05d "$n")/full/full/0/default.jpg" && [ "$(head -c 3 "$f.part" | xxd -p)" = "ffd8ff" ] && mv "$f.part" "$f"
    sleep 2
  done
  rm -f "$f.part"
  if [ -s "$f" ]; then echo "picture $n: $(stat -c %s "$f") bytes"; else echo "picture $n: NOT FETCHED after three tries"; fi
done
echo "pages done"
