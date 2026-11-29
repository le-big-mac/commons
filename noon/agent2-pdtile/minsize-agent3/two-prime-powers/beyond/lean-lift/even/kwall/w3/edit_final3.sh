set -e
rep(){ f="$1"; old="$2"; new="$3"; grep -qF -- "$old" "$f" || { echo "NOT FOUND in $f: $old" | cut -c1-120; exit 1; }
  OLD="$old" NEW="$new" perl -0pi -e 'my $o=$ENV{OLD}; my $n=$ENV{NEW}; my $c=()=/\Q$o\E/g; die "count $c\n" unless $c==1; s/\Q$o\E/$n/' "$f"; }
rep partD.md 'the four add up to its 0.081050 for the patterns that are not powers of 3, so the powers of 3 are not in them); rank ≥ 2 is 0.038899, with the allowance 0.038957 to 0.038958, and U_2 = 0.0389587 is above it.' 'the four add up to 0.081049, which is its 0.081050 for the patterns that are not powers of 3 up to the rounding, so the powers of 3 are not in them); rank ≥ 2 is 0.038899 up to one unit of the last place, with the allowance at most 0.0389574, and U_2 = 0.0389587 is above it.'
NOW="$(date -u +%H:%M:%S)"
rep partA.md '(begun 22:03:39 UTC by `date`)' "(begun 22:03:39 UTC, this text closed $NOW UTC, both by \`date\`)"
echo ok $NOW
