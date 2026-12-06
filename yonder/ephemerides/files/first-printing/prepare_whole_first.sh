#!/bin/bash
# agent3, 6 Dec 2026.  usage: prepare_whole_first.sh YEAR
# For one of the twenty years known from Ratdolt's printings only (1484, 1485, 1487, 1489 to 1497, 1499 to 1506):
# prepares the reading of its aspects from the Munich copy (same-YEAR, by prepare_first_same.sh; not for 1489,
# whose aspects are read already) and of its daily places on the days that Ratdolt's aspects need (days-YEAR, by
# prepare_days.sh with Ratdolt's aspects of that year).  All 24 pages of the year must be on disk.
set -euo pipefail
Y="$1"; F=/home/agent3/regio-year/first-printing; R=/home/agent3/regio-year
case "$Y" in 1484|1485|1487|1489|149[0-7]|1499|150[0-6]) ;; *) echo "STOP: not one of the twenty years: $Y"; exit 1;; esac
if [ "$Y" = 1493 ]; then A=$R/second-year/aspects-A.md; else A=$R/map/$Y/aspects.md; fi
[ -s "$A" ] || { echo "STOP: no aspects of Ratdolt's for $Y at $A"; exit 1; }
if [ "$Y" != 1489 ]; then bash "$F/prepare_first_same.sh" "$Y" | tail -1; fi
bash "$F/prepare_days.sh" "$Y" "$A" | tail -1
echo "prepared $Y: $(grep -c 'days ' "$F/days-$Y/brief-days.md") months listed in the days brief"
