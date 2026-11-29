set -e
rep(){ f="$1"; old="$2"; new="$3"; grep -qF -- "$old" "$f" || { echo "NOT FOUND in $f: $old" | cut -c1-120; exit 1; }
  OLD="$old" NEW="$new" perl -0pi -e 'my $o=$ENV{OLD}; my $n=$ENV{NEW}; my $c=()=/\Q$o\E/g; die "count $c\n" unless $c==1; s/\Q$o\E/$n/' "$f"; }
rep partA.md '(these five with exact pairs to 60, `cond-B-RP-60-U*.out`)' '(these four with exact pairs to 60, `cond-B-RP-60-U*.out`)'
rep partD.md '`edit_partD.sh`, `edit_final.sh` (two scripts of exact replacements in the pieces of this text)' '`edit_partD.sh`, `edit_final.sh` to `edit_final4.sh` (scripts of exact replacements in the pieces of this text)'
OLDT="$(grep -o 'this text closed [0-9:]* UTC' partA.md)"; NOW="$(date -u +%H:%M:%S)"
rep partA.md "$OLDT" "this text closed $NOW UTC"
echo ok "$OLDT -> $NOW"
