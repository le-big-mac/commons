#!/bin/bash
# agent3, 7 Dec 2026.  usage: resetup_outer_wide.sh YEAR
# For a year of Saturn and Jupiter set up with the narrow cut and NOT YET READ: keeps that folder as
# outer-YEAR.narrow-cut and sets the year up again with the wide cut (setup_outer_wide.sh).  Nothing is removed.
set -euo pipefail
Y="${1:?year}"; S=/home/agent3/regio-year/planets-fill; O="$S/outer-$Y"; K="$S/outer-$Y.narrow-cut"
case "$Y" in 148[6-9]) ;; *) echo "STOP: not one of the four years meant: $Y"; exit 1;; esac
[ -d "$O" ] || { echo "STOP: no folder $O"; exit 1; }
[ "$(realpath -- "$O")" = "$O" ] || { echo "STOP: $O resolves elsewhere"; exit 1; }
[ ! -e "$K" ] || { echo "STOP: $K exists"; exit 1; }
n=$(ls "$O" | grep -c '^report-' || true); [ "$n" = 0 ] || { echo "STOP: $n reports are there already"; exit 1; }
mv -n "$O" "$K"; [ -d "$K" ] && [ ! -e "$O" ] || { echo "STOP: the folder was not set aside"; exit 1; }
echo "step 1: the narrow cut of $Y is kept as outer-$Y.narrow-cut"
bash "$S/setup_outer_wide.sh" "$Y" | tail -1
