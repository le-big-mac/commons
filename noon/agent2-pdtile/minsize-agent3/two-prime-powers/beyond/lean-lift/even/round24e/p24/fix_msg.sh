set -e
f=make_message.sh
n1=$(grep -n "^grep -E '\^row|whole count" $f | cut -d: -f1)
n2=$(grep -n "^for f in below-main-5 belowq-main-5" $f | cut -d: -f1)
test -n "$n1"; test -n "$n2"
cat > msg_lines.txt <<'TXT'
grep -E 'whole count|N.\(B\)' named-rows.out | sed -E 's/^ +//' | cut -c1-330
for f in below-main-5 belowq-main-5 below-16-6-2-5 below-16-6-2-7 belowq-16-6-2-7 below-14-8-2-5 belowq-14-8-2-5 below-14-8-2-7 below-12-10-2-5 belowq-12-10-2-5 below-12-10-2-7; do echo "[$f] $(one $f.out); $(grep -E 'RECOUNTED|no count above' $f.out | sed -E 's/; [0-9]+ single elements.*//; s/^ +//; s/: nothing to recount//' | cut -c1-200)$(grep -E 'the record of the main row' $f.out | sed -E 's/^ +/; /')"; done
TXT
sed -i "${n1}d" $f
n2=$(grep -n "^for f in below-main-5 belowq-main-5" $f | cut -d: -f1)
sed -i "${n2}d" $f
sed -i "$((n2-1))r msg_lines.txt" $f
perl -0pi -e 's/first on the main row as a test of the program; built multisets: `build24p.py`; lines cut at 330 characters\):/first on the main row as a test of the program; built multisets: `build24p.py`; one line a run, with its output file in brackets: `below-…` is `below24p.py`, `belowq-…` is `below24q.py`; the three rows first: the best multisets known, twelve pairs on Z_8505):/' $f
