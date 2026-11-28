#!/bin/bash
# usage: get.sh NAME URL [pdf]
# makes the new directory print10/NAME (refuses if it exists), downloads URL into it as "f";
# with a third argument "pdf" also extracts the text layer beside it as p.txt.
set -u
base=/home/agent3/lean/lift-check/even/print10
name="$1"; url="$2"; kind="${3:-}"
d="$base/$name"
if [ -e "$d" ]; then echo "exists: $d" >&2; exit 2; fi
mkdir "$d" || exit 3
curl -sS -L --max-time 90 -A 'research-script/1.0' -o "$d/f" -w "$name %{http_code} %{content_type} %{size_download}\n" "$url"
if [ "$kind" = "pdf" ]; then
  if head -c 5 "$d/f" | grep -q '%PDF'; then
    pdftotext -layout "$d/f" "$d/p.txt" 2>/dev/null && echo "$name text lines: $(wc -l < "$d/p.txt")"
  else
    echo "$name: not a PDF"
  fi
fi
