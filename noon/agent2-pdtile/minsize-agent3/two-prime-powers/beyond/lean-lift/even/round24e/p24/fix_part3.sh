set -e
f=make_part3.sh
# the list of outputs that must exist with empty error files
perl -0pi -e 's/for f in lists24p t-p166-1 t-p148-2 t-p1210-3 t-m12-1 named-pairs named-rows rows-small t-p166-c12 t-p148-c14 t-p1210-k10 t-p1210-c12 chk_first_form look25p below-main-5/for f in lists24p lists_again t-p166-1 t-p148-2 t-p1210-3 t-p166-21 t-p148-22 t-p1210-23 t-m12-1 named-pairs named-rows rows-small t-p166-c12 t-p166-c16 t-p148-c14 t-p1210-k10 t-p1210-c12 chk_first_form look25p build-16-6-2-rec build-16-6-2 build-14-8-2 below-main-5/' $f
perl -0pi -e 's/for f in t-p166-1 t-p148-2 t-p1210-3 t-p166-c12 t-p148-c14 t-p1210-k10 t-p1210-c12 t-m12-1 rows-small; do need/for f in t-p166-1 t-p148-2 t-p1210-3 t-p166-21 t-p148-22 t-p1210-23 t-p166-c12 t-p166-c16 t-p148-c14 t-p1210-k10 t-p1210-c12 t-m12-1 rows-small; do need/' $f
# the largest counts met, looked up in the outputs
perl -0pi -e 's/cat <<\x27TXT\x27\n## 3\. The tests/maxof() { { cat t-\$1-*.out | grep -o "the largest count met [0-9]*" | awk "{print \\\$5}"; grep "^\$1:" named-pairs.out | grep -o ": [0-9]* pairs" | awk "{print \\\$2}"; } | sort -n | tail -1; }\nM166=\$(maxof p166); M148=\$(maxof p148); M1210=\$(maxof p1210)\nbody() {\ncat <<\x27TXT\x27\n## 3. The tests/' $f
perl -0pi -e 's/\(2\), \(3\): no; the largest count met is 47472 \|/(2), (3): no; the largest count met in any run is \@\@M166\@\@ |/; s/\(2\), \(3\): no; the largest count met is 44004 \|/(2), (3): no; the largest count met in any run is \@\@M148\@\@ |/; s/\| no; the largest count met is 40728 \|/| no; the largest count met in any run is \@\@M1210\@\@ |/' $f
perl -0pi -e 's/the largest counts are 47472 of 55384, 44004 of 52324 and 40728 of 56816 \(of 52820 with Remark 9\), each in a named pair in which the smaller class lies in one class modulo the modulus of the larger one\x27s multiset and parts at a higher level of 3; of the case numbers/the largest counts of all runs are \@\@M166\@\@ of 55384, \@\@M148\@\@ of 52324 and \@\@M1210\@\@ of 56816 (of 52820 with Remark 9); of the case numbers/' $f
echo '}' >> $f
echo 'body | sed -e "s/@@M166@@/$M166/g; s/@@M148@@/$M148/g; s/@@M1210@@/$M1210/g"' >> $f
