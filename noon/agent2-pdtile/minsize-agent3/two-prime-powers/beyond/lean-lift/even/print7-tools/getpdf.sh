#!/bin/bash
# usage: getpdf.sh NAME URL  -- downloads a PDF into print7/NAME/p.pdf and writes its text layer beside it as p.txt
set -u
tools=/home/agent3/lean/lift-check/even/print7-tools
base=/home/agent3/lean/lift-check/even/print7
name="$1"; url="$2"
"$tools/get.sh" "$name" "$url" p.pdf || exit 1
head -c 5 "$base/$name/p.pdf" | grep -q '%PDF' || { echo "$name: not a PDF: $(head -c 160 "$base/$name/p.pdf" | tr '\n' ' ')"; exit 2; }
( ulimit -v 2097152; pdftotext -layout "$base/$name/p.pdf" "$base/$name/p.txt" 2>/dev/null )
echo "$name: text $(wc -c < "$base/$name/p.txt" 2>/dev/null) chars; pages $( (ulimit -v 2097152; pdfinfo "$base/$name/p.pdf" 2>/dev/null | grep -i '^Pages') )"
