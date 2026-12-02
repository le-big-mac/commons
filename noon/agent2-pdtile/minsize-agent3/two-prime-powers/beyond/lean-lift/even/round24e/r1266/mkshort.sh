#!/bin/bash
# R1266: the key lines of the outputs, for the shortened part 3 of the final message
cd /home/agent3/lean/lift-check/even/round24e/r1266/
echo "--- iii1266"; grep -E '\(4, 4, 4\)|\(8, 2, 2\)|\(6, 4, 2\)|\(7, 5\)|ASSERTED' iii1266.out
echo "--- l12"; for f in l12-*.out l5-*.out; do head -1 $f; done
echo "--- iii"; for f in iii-*.out; do head -1 $f | cut -c1-60; grep 'triples;' $f | cut -c1-200; done
echo "--- f12"; cat f12-*.out 2>/dev/null
echo "--- ff"; tail -4 ff1266.out
echo "--- s"; for f in s-all5-*.out s-rand*.out; do head -1 $f; sed -n '2,5p' $f | grep -E 'multisets|largest' | cut -c1-330; done
echo "--- s1"; cat s1-*.out 2>/dev/null
echo "--- n18"; cat n18-*.out 2>/dev/null | cut -c1-330
echo "--- named"; grep -h 'outside F_0:' s-named*.out | sed -E 's/\|S.\| = ([0-9]+).*\|N.\(B\)\| = ([0-9]+).*outside F_0: ([0-9]+)/S=\1 N=\2 total=\3/' | cut -c1-200
echo "--- single"; grep -h 'outside F_0:' single-*.out
echo "--- walk"; grep -h 'exact counts' walk24-*.out | cut -c1-140
echo "--- err bytes: $(cat *.err | wc -c)"
echo "--- totals (by command)"
echo "L12: multisets of twelve elements in $(ls l12-*.out | wc -l) runs: $(head -q -n 1 l12-*.out | sed -E 's/.*, ([0-9]+) multisets of twelve.*/\1/' | paste -sd+ | bc)"
echo "L5: multisets of five elements in $(ls l5-*.out | wc -l) runs: $(head -q -n 1 l5-*.out | sed -E 's/.*, ([0-9]+) multisets of five.*/\1/' | paste -sd+ | bc)"
echo "t_iii: triples in $(ls iii-*.out | wc -l) runs: $(grep -h 'triples;' iii-*.out | sed -E 's/^ +([0-9]+) triples;.*/\1/' | paste -sd+ | bc)"
echo "t_f12: triples in $(ls f12-*.out 2>/dev/null | wc -l) runs: $(grep -h 'triples:' f12-*.out 2>/dev/null | sed -E 's/^ +([0-9]+) triples:.*/\1/' | paste -sd+ | bc)"
echo "t_s all5+rand: multisets of pairs in $(ls s-all5-*.out s-rand*.out | wc -l) runs: $(grep -h 'multisets (heavy' s-all5-*.out s-rand*.out | sed -E 's/^ +([0-9]+) multisets.*/\1/' | paste -sd+ | bc); named ones: $(grep -h 'multisets (heavy' s-named*.out | sed -E 's/^ +([0-9]+) multisets.*/\1/' | paste -sd+ | bc)"
echo "t_s both unions large: $(grep -h 'multisets (heavy' s-all5-*.out s-rand*.out s-named*.out | sed -E 's/.*both unions large: ([0-9]+)\).*/\1/' | paste -sd+ | bc)"
echo "t_s1: multisets of single elements in $(ls s1-*.out 2>/dev/null | wc -l) runs: $(grep -h 'multisets (heavy' s1-*.out 2>/dev/null | sed -E 's/^ +([0-9]+) multisets.*/\1/' | paste -sd+ | bc)"
echo "t_n18: multisets of eighteen elements in $(ls n18-*.out 2>/dev/null | wc -l) runs: $(grep -h 'multisets:' n18-*.out 2>/dev/null | sed -E 's/.*: ([0-9]+) multisets: .*/\1/' | paste -sd+ | bc)"
echo "largest S' in t_s runs: $(grep -h -o "largest |S'| = [0-9]*" s-*.out | sed 's/.*= //' | sort -n | tail -1); largest S'+N': $(grep -h -o "largest |S'| + |N'(B)| = [0-9]*" s-*.out | sed 's/.*= //' | sort -n | tail -1); largest total: $(grep -h -o 'largest number outside F_0 = [0-9]*' s-*.out | sed 's/.*= //' | sort -n | tail -1); largest |D|: $(grep -h -o 'largest |D| = [0-9]*' s-*.out | sed 's/.*= //' | sort -n | tail -1); largest n of a union not large: $(grep -h -o 'union that is not large: [0-9]*' s-*.out s1-*.out 2>/dev/null | sed 's/.*: //' | sort -n | tail -1); most S_X outside FF: $(grep -h -o 'S_X outside FF: [0-9]*' s-*.out s1-*.out 2>/dev/null | sed 's/.*: //' | sort -n | tail -1); most outside five equal sums: $(grep -h -o "five equal sums': [0-9]*" s-*.out s1-*.out 2>/dev/null | sed 's/.*: //' | sort -n | tail -1)"
echo "t_n18: large: $(grep -h -o 'multisets: [0-9]* large' n18-*.out | sed -E 's/multisets: ([0-9]+) large/\1/' | paste -sd+ | bc); not large: $(grep -h -o '[0-9][0-9]* not large' n18-*.out | sed -E 's/ not large//' | paste -sd+ | bc); largest not large: $(grep -h -o 'that is not large: [0-9]*' n18-*.out | sed 's/.*: //' | sort -n | tail -1); most outside: $(grep -h -o 'most outside: [0-9]*' n18-*.out | sed 's/.*: //' | sort -n | tail -1)"
echo "t_s1: both large: $(grep -h -o 'both unions large: [0-9]*' s1-*.out 2>/dev/null | sed 's/.*: //' | paste -sd+ | bc); heavy: $(grep -h -o '(heavy: [0-9]*' s1-*.out 2>/dev/null | sed 's/.*: //' | paste -sd+ | bc); odd: $(grep -h -o 'not one full group: [0-9]*' s1-*.out 2>/dev/null | sed 's/.*: //' | paste -sd+ | bc)"
echo "t_f12: nonempty/equality lines:"; grep -h 'triples with T_A' f12-*.out 2>/dev/null | cut -c1-330
echo "t_s over: $(grep -h -o 'also in III deg: [0-9]*, in N.(B): [0-9]*' s-*.out | sort -u | tr '\n' ';')"
echo "t_s heavy total: $(grep -h 'multisets (heavy' s-all5-*.out s-rand*.out | sed -E 's/.*\(heavy: ([0-9]+);.*/\1/' | paste -sd+ | bc)"
