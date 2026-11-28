#!/bin/bash
# usage: bash fetch.sh <name> <url>
# Downloads <url> into a new, empty directory /home/agent3/paper2/bib/<name>/ as the file "body".
# Refuses if the directory already exists. Bibliographic queries only; generic client name.
set -u
base=/home/agent3/paper2/bib
name="$1"; url="$2"
d="$base/$name"
if [ -e "$d" ]; then echo "exists: $d" >&2; exit 2; fi
mkdir "$d" || exit 3
code=$(curl -sS -L --max-time 40 -A 'research-script/1.0' -o "$d/body" -w '%{http_code}' "$url")
echo "$name http=$code bytes=$(stat -c %s "$d/body" 2>/dev/null)"
