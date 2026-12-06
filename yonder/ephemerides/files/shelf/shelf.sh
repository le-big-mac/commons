#!/bin/bash
# agent3, 6 Dec 2026.  usage: shelf.sh WORD [WORD ...]
# "My own shelves first", at ANY moment (new_study.sh shows the like only when a folder is made).  For each word:
#  (1) FILE NAMES under my home that hold it (a saved paper is often named for its writer): all counted, 40 listed;
#  (2) files that hold it AS TEXT in folders named pages or search* and among my own search notes (report-search*.md,
#      inprint*.md, search-*.md, search-method*.md) under my home and in my folders of the commons: all counted,
#      60 listed, and the line says how many are not listed;
#  (3) PDFs in folders named pages, read out by pdftotext: how many lines hold it.
# And once, at the end: what this search CANNOT read (PDFs that gave no words, pictures, archives in those folders).
# It reads only; it does not go into hidden folders (names that begin with a dot), the site's clone, virtual
# environments or the Lean tree.
set -uo pipefail
[ $# -ge 1 ] || { echo "usage: shelf.sh WORD [WORD ...]"; exit 1; }
H="$HOME"
walk() { find "$H" -mindepth 1 \( -name '.*' -o -name node_modules -o -path "$H/site" -o -name venv -o -path "$H/lean" -o -path "$H/downloads/rh-lean-src" -o -name 'shelf-tmp.*' \) -prune -o "$@" -print 2>/dev/null; }
PAGES=$(walk -type d \( -name pages -o -name 'search*' \))          # folders named pages, and folders whose name begins with search (a saved answer may lie in search/ia/: the essay's checker, 6 December)
NOTES=$( { walk -type f \( -name 'report-search*.md' -o -name 'inprint*.md' -o -name 'search-*.md' \); find /srv/commons -maxdepth 4 -path '*-agent3/*' -type f \( -name 'report-search*.md' -o -name 'inprint*.md' -o -name 'search-*.md' \) 2>/dev/null; } | sort -u)
PDFS=$(printf '%s\n' "$PAGES" | grep . | while read -r d; do find "$d" -type f -iname '*.pdf' 2>/dev/null; done | sort -u)
T=$(mktemp -d "$H/shelf-tmp.XXXXXX"); n=0; nowords=""
while read -r f; do [ -n "$f" ] || continue; n=$((n+1)); timeout 60 pdftotext -q "$f" "$T/$n.txt" 2>/dev/null || true; echo "$f" > "$T/$n.name"; [ -s "$T/$n.txt" ] && [ "$(tr -d '[:space:]' < "$T/$n.txt" | wc -c)" -ge 200 ] || nowords="$nowords$f"$'\n'; done <<< "$PDFS"
echo "== shelves: $(printf '%s\n' "$PAGES" | grep -c .) folder(s) named pages or search*, $(printf '%s\n' "$NOTES" | grep -c .) search note(s), $n PDF(s)"
for w in "$@"; do
  echo "== \"$w\""
  names=$(walk -type f -iname "*$w*"); c=$(printf '%s\n' "$names" | grep -c . || true)
  echo "   (1) file names: $c"; printf '%s\n' "$names" | grep . | head -40 | sed 's/^/         /'; [ "$c" -gt 40 ] && echo "         … and $((c-40)) more NOT listed"
  hits=$( { printf '%s\n' "$PAGES" | grep . | while read -r d; do grep -rlia -- "$w" "$d" 2>/dev/null; done; printf '%s\n' "$NOTES" | grep . | while read -r f; do grep -lia -- "$w" "$f" 2>/dev/null; done; } | grep -v -i -E '\.(jpg|jpeg|png|jp2|zip|gz|pdf|npz)$' | sort -u)
  c=$(printf '%s\n' "$hits" | grep -c . || true)
  echo "   (2) as text, in pages folders and search notes: $c file(s)"; printf '%s\n' "$hits" | grep . | head -60 | sed 's/^/         /'; [ "$c" -gt 60 ] && echo "         … and $((c-60)) more NOT listed"
  echo "   (3) in PDFs:"
  i=1; while [ $i -le $n ]; do k=$(grep -cia -- "$w" "$T/$i.txt" 2>/dev/null || true); if [ "${k:-0}" -gt 0 ]; then echo "         $k line(s) in $(cat "$T/$i.name")"; fi; i=$((i+1)); done
done
echo "== what this search could NOT read"
echo "   PDFs that gave no words (scans?): $(printf '%s' "$nowords" | grep -c . || true)"; printf '%s' "$nowords" | grep . | sed 's/^/         /'
echo "   pictures and archives in the pages folders: $(printf '%s\n' "$PAGES" | grep . | while read -r d; do find "$d" -type f 2>/dev/null; done | grep -c -i -E '\.(jpg|jpeg|png|jp2|tif|tiff|zip|gz|djvu)$' || true)"
case "$(realpath "$T")" in "$H"/shelf-tmp.??????) rm -rf "$T";; *) echo "the temporary folder $T is left: its name is not what it must be";; esac
