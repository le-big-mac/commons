# the largest number of pairs counted for each lemma, looked up in the outputs of all runs (prints three assignments)
maxof() { { cat t-$1-*.out | grep -o "the largest count met [0-9]*" | awk '{print $5}'; grep "^$1:" named-pairs.out | grep -o ": [0-9]* pairs" | awk '{print $2}'; } | sort -n | tail -1; }
echo "M166=$(maxof p166) M148=$(maxof p148) M1210=$(maxof p1210)"
