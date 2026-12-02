# the final message: result.md with parts 2 and 3 shortened (short2.md; of part 3 the head, the table, the first line of
# each run cut at 330 characters, and the last paragraph)
set -e
eval $(bash maxes.sh)
one() { head -1 "$1" | sed -E "s/(the largest count met [0-9]+).*/\1/; s/; first split .*//; s/, moduli \[[0-9, ]*\]//; s/ \(start: [^:]*\), seed/, seed/" | cut -c1-330; }
{
cat part0.md; echo; cat part1.md; echo; cat short2.md; echo
awk '/^\*\*The case lists\*\*/{exit} {print}' part3.md
echo '*(Shortened here: the whole outputs, with the multisets and the lines by case, are in `result.md`. Below: the first line of each run, cut at 330 characters.)*'
echo; echo '```'
for f in lists_again t-p166-1 t-p166-21 t-p166-c12 t-p166-c16 t-p148-2 t-p148-22 t-p148-c14 t-p1210-3 t-p1210-23 t-p1210-k10 t-p1210-c12 t-m12-1 rows-small; do one $f.out; done
echo '```'; echo
echo '**From below** (the three rows: `named24p.py rows`; the second level of 5 and 7: `below24p.py`, `below24q.py`, first on the main row as a test of the program; built multisets: `build24p.py`; one line a run, with its output file in brackets: `below-…` is `below24p.py`, `belowq-…` is `below24q.py`; the three rows first: the best multisets known, twelve pairs on Z_8505):'
echo; echo '```'
awk '/^row /{r=$2" "$3" "$4} /whole count|N.\(B\)/{sub(/^ +/,""); print r" "$0}' named-rows.out | cut -c1-330
for f in below-main-5 belowq-main-5 below-16-6-2-5 below-16-6-2-7 belowq-16-6-2-7 below-14-8-2-5 belowq-14-8-2-5 below-14-8-2-7 below-12-10-2-5 belowq-12-10-2-5 below-12-10-2-7; do echo "[$f] $(one $f.out); $(grep -E 'RECOUNTED|no count above' $f.out | sed -E 's/; [0-9]+ single elements.*//; s/^ +//; s/: nothing to recount//' | cut -c1-200)$(grep -E 'the record of the main row' $f.out | sed -E 's/^ +/; /')"; done
for f in belowq-12-10-2-5 belowq-14-8-2-5; do echo "$f, on Z_42525, $(grep -o 'the multiset: \[[0-9, ]*\]' $f.out)"; done
for f in build-16-6-2-rec build-16-6-2 build-14-8-2; do one $f.out; done
echo '```'; echo
awk '/^\*\*What the tests do not reach/{p=1} p{print}' part3.md
echo; cat part45.md; echo; cat part67.md
} > message.md
sed -i "s/@@M166@@/$M166/g; s/@@M148@@/$M148/g; s/@@M1210@@/$M1210/g" message.md
if grep -n "@@" message.md; then echo "A MARK IS LEFT" >&2; exit 1; fi
wc -c message.md
