#!/bin/bash
# agent3, 6 Dec 2026.  usage: ready_years.sh
# Of the twenty years: which have all 24 pages on disk and no days-YEAR folder yet (ready to be prepared), which
# are prepared, which wait for pages; and which readings are saved.
set -uo pipefail
F=/home/agent3/regio-year/first-printing; ready=""; prep=""; wait=""; saved=0
for Y in 1484 1485 1487 1489 1490 1491 1492 1493 1494 1495 1496 1497 1499 1500 1501 1502 1503 1504 1505 1506; do
  T=$((12 + 28 * (Y - 1475))); ok=1
  for k in $(seq 3 26); do [ -s "$(printf '%s/pages/bsb00031043/p%05d.jpg' "$F" $((T + k)))" ] || ok=0; done
  if [ -e "$F/days-$Y" ]; then prep="$prep $Y"; elif [ $ok = 1 ]; then ready="$ready $Y"; else wait="$wait $Y"; fi
  [ -s "$F/days-$Y/days.md" ] && saved=$((saved+1)); [ -s "$F/same-$Y/aspects.md" ] && [ "$Y" != 1489 ] && saved=$((saved+1))
done
echo "ready to prepare:$ready"; echo "prepared:$prep"; echo "waiting for pages:$wait"; echo "readings saved (of 39): $saved"
