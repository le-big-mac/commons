#!/bin/bash
# U20: puts result.md together from the part files and the outputs of the runs.  No number is typed here: every number of the
# test section is copied from an output, either as whole lines or by num() (the number that follows a given label in a given file).
cd /home/agent3/lean/lift-check/even/round22/u20/ || exit 1
num() { awk -v L="$2" 'index($0, L) { s = substr($0, index($0, L) + length(L)); sub(/^: /, "", s); sub(/[^0-9].*/, "", s); print s; found = 1; exit } END { if (!found) print "0" }' "$1"; }
passed() { grep -q "all assertions passed" "$1" || { echo "NOT PASSED: $1" >&2; exit 1; }; }
blk() { echo; echo "$1"; echo; echo '```'; cat; echo '```'; }
line20() { f=$1.out; passed $f
  echo "- \`$1\`: all assertions passed; multisets: $(num $f '  multisets'); with Exc not empty: $(num $f 'multisets with Exc not empty'); largest |Exc|: $(num $f 'largest |Exc| met'); largest N′ + Exc outside H20: $(num $f 'outside H20'); signings of N′ (half count): $(num $f "signings of N' (half count)"), of them of the kinds 7, 11, 13 at divisors prime to 15: $(num $f 'signings of kind 7'), $(num $f 'signings of kind 11'), $(num $f 'signings of kind 13'); with two minimal divisors (half counts): $(grep -E '^    \(\(' $f | sed 's/^ *//' | paste -sd ';' - | sed 's/;/; /g; s/^$/none/')."; }
line22() { f=$1.out; passed $f
  echo "- \`$1\`: all assertions passed; multisets: $(num $f '  multisets'), heavy among them: $(num $f '  heavy'); not heavy with N5 > 3552: $(num $f '(i): not heavy with N5 > 3552'); with N7 > 2796: $(num $f '(ii): N7 > 2796'); with N5 > 2772 (Statement 10 (vii)): $(num $f 'not heavy with N5 > 2772'); largest N5 + N7: $(num $f 'largest N5 + N7 among the multisets that are not heavy'); largest N7: $(num $f 'largest N7 among the multisets that are not heavy'); largest |N′| that is not heavy: $(num $f 'met among the multisets that are not heavy')$(grep -q 'climbs started' $f && echo "; climbs: $(num $f 'climbs started'), largest |N′| and largest |N′| + min(N5, N7) at the end of a climb: $(num $f "end of a climb (|N'|)"), $(num $f 'min(N5, N7))')")."; }
{
cat part3a.md
echo
cut -c1-700 tab7.out | blk '**(1) The tables** (`tab7.py`, output `tab7.out`, whole; "all assertions hold" is its last line):'
echo
echo '**(2) Twenty elements** (`exc20.py`; "half count" = signings with first sign +). The run `named` whole (lines cut at 330 characters) and the run `h20-13` without its printed examples (lines cut at 125); of the other runs one line each, every number copied from the output by the script `mk.sh` ("0" where the output has no such line). The runs `plan-11` and `tmpl-12` asserted Statement 4 in the weaker form of part 7.'
cut -c1-330 exc20-named.out | blk '`exc20-named.out`:'
grep -v "^no least divisor" exc20-h20-13.out | cut -c1-125 | blk '`exc20-h20-13.out`:'
echo
for f in exc20-plan-11 exc20-tmpl-12 exc20-climb-14 exc20-two5-17 exc20-plan-15 exc20-blocks-16 exc20-climb-18; do line20 $f; done
echo
echo '**(3) Twenty-two elements** (`nh22.py`). The run `named`: the multisets written in the program with their counts (lines cut at 215 characters; without the lines by list), and the run `five2-24` with its lines on Statement 10 (v), (vi); of the other runs one line each, copied in the same way (N5, N7 stand for |N_5(B) \ F_0|, |N_7(B) \ F_0|; "0" where the output has no such line: the runs 21, 22, 23 have no line on Statement 10; the lines by list for (i′) and (iv) are in the files). The runs `five-21`, `seven-22`, `climb-23` asserted Statement 8 without Statement 10.'
grep -v -E "\(i.\): H|largest N. met for H|Statement 10 \(iv\)|largest N5 among" nh22-named.out | cut -c1-215 | blk '`nh22-named.out`:'
grep -E "^mode|^  multisets|^  heavy|\(i\): |Statement 10 \(v|largest N5 \+|largest N7|the largest" nh22-five2-24.out | cut -c1-125 | blk '`nh22-five2-24.out`:'
echo
for f in nh22-five-21 nh22-seven-22 nh22-climb-23 nh22-climb-25 nh22-five-26 nh22-seven-27 nh22-blocks-28 nh22-seven-29; do line22 $f; done
f=nh22-five-21.out
echo "- The five numbers of Statement 8 (i′) in the run \`nh22-five-21\` (the largest |N′| met for H ∪ {u, u′} under (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), in this order):$(for l in '(4, 4, 4, 4, 4)' '(6, 4, 4, 4, 2)' '(6, 6, 4, 2, 2)' '(8, 4, 4, 2, 2)' '(8, 6, 2, 2, 2)'; do printf ' %s' "$(num $f "largest N' met for H + two with $l")"; done)."
echo
cut -c1-700 o13-32.out | blk '**(4) Thirteen elements** (`o13.py`, output `o13-32.out`, whole; a first run, `o13-31`, stopped on an error of R16a'"'"'s builder for thirteen elements, a draw that the program now skips):'
echo
cut -c1-400 xcheck.out | blk '**(5) The two counters against each other** (`xcheck.py` on `xcheck.in`, output `xcheck.out`, whole): the multisets that the text names; twenty elements: |N′|, |Exc| and the table of the signings with two minimal divisors by `cnt22` and by `lib18`; twenty-two elements: |N′| by both.'
cat part3b.md; cat part3c.md
for f in exc20-named2 exc20-zq-21 exc20-plan-22 exc20-h20-23 exc20-two5-24; do passed $f.out; grep -E "referee|^mode|^  multisets|after:|largest .Exc. met" $f.out | cut -c1-330 | blk "\`$f.out\`:"; done
for f in nh22-named2 nh22-e22-31 nh22-seven-32 nh22-five2-33 nh22-climb-34; do passed $f.out; grep -E "second referee|^mode|^  multisets|^  heavy|after:|largest N5 .|largest N7|Statement 10 .vii.|largest value" $f.out | cut -c1-420 | blk "\`$f.out\`:"; done
cut -c1-400 xcheck2.out | blk "\`xcheck2.out\` (the three multisets named after the reports, by both counters):"
cat part3d.md
} > part3.md || exit 1
cat part0.md > result.md; echo >> result.md
cat part1.md part1b.md part1c.md >> result.md; echo >> result.md
cat part2.md part2b.md part2c.md >> result.md; echo >> result.md
cat part3.md >> result.md; echo >> result.md
cat part4.md >> result.md; echo >> result.md
cat part5.md >> result.md; echo >> result.md
cat part6.md >> result.md; echo >> result.md
cat part7.md part8.md >> result.md
wc -m part3.md result.md
sha256sum *.py mk.sh xcheck.in xcheck2.in > programs.after-referees.sha256
sha256sum result.md > result.after-referees.sha256
diff result.as-returned.md result.md > result.changes-after-referees.diff; echo "diff lines: $(wc -l < result.changes-after-referees.diff)"
