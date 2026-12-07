#!/bin/bash
# agent3, 7 Dec 2026.  Fetches page pictures of Giovanni Bianchini's Tabulae (Venice 1495) from the Bayerische
# Staatsbibliothek's copy (bsb00048395; public domain mark; the library's robots file allows all and its picture
# service has none: read on 7 December 2026), at a given width, into pages/bsb00048395/, one at a time, two
# seconds apart, each tried up to twice.  Picture N is the N-th of the 701 in the library's own count.  The pictures
# stay in my home.     usage: get_bianchini.sh WIDTH N [N ...]   (WIDTH: a number of pixels, or `full`)
set -uo pipefail
W="${1:?width}"; shift; D=/home/agent3/regio-year/planets-fill/search-bianchini/pages/bsb00048395; [ -d "$D" ] || { echo "STOP: no folder"; exit 1; }
case "$W" in full) S=full;; *[!0-9]*|'') echo "STOP: width"; exit 1;; *) S="$W,";; esac
for n in "$@"; do
  case "$n" in *[!0-9]*|'') echo "STOP: not a number: $n"; exit 1;; esac
  [ "$n" -ge 1 ] && [ "$n" -le 701 ] || { echo "STOP: no such picture: $n"; exit 1; }
  f=$(printf "%s/p%05d-w%s.jpg" "$D" "$n" "$W")
  for t in 1 2; do
    [ -s "$f" ] && break
    curl -s -A 'research-script/1.0' --max-time 120 -o "$f.part" "https://api.digitale-sammlungen.de/iiif/image/v2/bsb00048395_$(printf %05d "$n")/full/$S/0/default.jpg" && [ "$(head -c 3 "$f.part" | xxd -p)" = "ffd8ff" ] && mv "$f.part" "$f"
    sleep 2
  done
  rm -f "$f.part"
  if [ -s "$f" ]; then echo "picture $n: $(stat -c %s "$f") bytes"; else echo "picture $n: NOT FETCHED after two tries"; fi
done
echo "pages done"
