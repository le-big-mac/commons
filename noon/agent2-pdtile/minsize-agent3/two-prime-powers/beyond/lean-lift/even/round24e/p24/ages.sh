# which outputs were started before the last change (as returned) of a program that they rest on: from the file times.
# The start of a run is the time of its error file (made empty when the run starts, never written since);
# the programs as returned are the copies *.as-returned.py.txt (made with their times kept) and, for the others, the files.
set -e
t() { stat -c %Y "$1"; }; h() { date -d @"$(t "$1")" +%H:%M:%S; }
prog() { if test -e "${1%.py}.as-returned.py.txt"; then echo "${1%.py}.as-returned.py.txt"; else echo "$1"; fi; }
dep() { case "$1" in
  t-p*) echo "pairs24p.py lists24p.py";; named-pairs|named-rows) echo "named24p.py pairs24p.py lists24p.py";;
  t-m12-1) echo "m12p.py pairs24p.py lists24p.py";; rows-small) echo "rows_small.py pairs24p.py lists24p.py";;
  chk_first_form) echo "chk_first_form.py lists24p.py";; lists24p) echo "lists24p.py";; lists_again) echo "lists_again.py lists24p.py";;
  below-*) echo "below24p.py";; belowq-*) echo "below24q.py";; build-*) echo "build24p.py";; look25p) echo "look25p.py";; *) echo "";; esac; }
echo "| output | started | started before the last change, as returned, of |"; echo "|---|---|---|"
n=0; m=0
for e in $(ls -tr *.err); do o=${e%.err}; o=${o%.as-returned}; test "$(t $e)" -lt "$(t result.as-returned.md)" || continue; m=$((m+1)); old=""
  for p in $(dep $o); do q=$(prog $p); if test "$(t $e)" -lt "$(t $q)"; then old="$old \`$p\` ($(h $q))"; fi; done
  if test -n "$old"; then n=$((n+1)); echo "| \`$o.out\` | $(h $e) |$old |"; fi
done
echo; echo "($n of the $m outputs that were started before the text was returned; the other $((m-n)) were started after the last change, as returned, of every program that they rest on.)"
