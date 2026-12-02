# fills the two places left for the row (14,8,2) from the output of below24q.py (and fails if the output is not as worded)
set -e
l=$(grep 'RECOUNTED EXACTLY' belowq-14-8-2-5.out)
tot=$(echo "$l" | sed -E 's/.*the largest ([0-9]+) \(EQUAL to the fast count\): \+([0-9]+);.*/\1/')
gain=$(echo "$l" | sed -E 's/.*the largest ([0-9]+) \(EQUAL to the fast count\): \+([0-9]+);.*/\2/')
test "$gain" = 864; test $((tot - 3160508)) = 864
grep -q "the pairs dealt whole to all 5 digits" belowq-14-8-2-5.out
E="The row (14,8,2) gains $gain in the same way: with the five pairs of its class of ten modulo 5 dealt to the five classes modulo 25 (one full group (2,2,2,2,2)) a multiset on Z_42525 has $tot bad signings (exact; the best multiset known of the row has 3160508); $gain = 2·432, ten equal signs on that class and sum 0 on each of the four other classes modulo 5 [by hand; the count agrees]."
E0="one of the row (14,8,2) with $gain more ($tot), "
E="$E" perl -0pi -e 's/\@\@E\@\@/$ENV{E}/' part1.md
E0="$E0" perl -0pi -e 's/\@\@E0\@\@/$ENV{E0}/' part0.md
grep -c "The row (14,8,2) gains $gain in the same way" part1.md; grep -c "one of the row (14,8,2) with $gain more" part0.md
