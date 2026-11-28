#!/bin/bash
# usage: se.sh NAME SITE "query words"
# Stack Exchange search/excerpts by relevance into the new directory print9/NAME (file f, JSON).
set -u
base=/home/agent3/lean/lift-check/even/print9
name="$1"; site="$2"; q="$3"
d="$base/$name"
if [ -e "$d" ]; then echo "exists: $d" >&2; exit 2; fi
mkdir "$d" || exit 3
curl -sS --compressed --max-time 40 -A 'research-script/1.0' -G -o "$d/f" \
  --data-urlencode "order=desc" --data-urlencode "sort=relevance" --data-urlencode "pagesize=8" \
  --data-urlencode "q=$q" --data-urlencode "site=$site" \
  -w "$name %{http_code} %{size_download}\n" "https://api.stackexchange.com/2.3/search/excerpts"
