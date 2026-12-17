#!/bin/bash
# controls.sh : every tool of the census search run on graphs whose answer is known, the print-outs kept in planted/controls.out.
#   that CAN be filled:  my three finite networks with four neighbours (23 points in three layers, 29 in four, 110 in five; from the
#                        study on crosses, trees/finite-4-*.json), and cubic graphs of the census of Potocnik, Spiga and Verret that
#                        can be filled in three layers (the Coxeter graph on 28 points and eight more, from groups/thirteen.json);
#   that CANNOT:         rings on 23, 29 and 110 points with jumps 1 and 2 (the theorem forbids them).
# The planted files were written in the census's own format (sparse6) by the library networkx; see planted/.
# A tool must say "packing" of every graph of the first kind that it can handle, and "none" of every ring.
cd ~/cayley-census || exit 1
PY="$HOME/vuza/.venv/bin/python -I"; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; O=planted/controls.out; mkdir -p planted/found-by-controls
{
echo "== the plain test of the eigenvalues (sieve.py)"
for f in packed_23 packed_29 packed_110 ring_23 ring_29 ring_110 both_23; do $PY sieve.py planted/$f.s6 planted/$f.sieve.out | tail -1; done
echo "== the solver (cpsat.py; no centre is fixed for the three networks, whose points are not all alike)"
for t in "packed_23 1 3 60 1 nofix" "packed_29 1 4 60 1 nofix" "packed_110 1 5 60 1 nofix" "cubic_28_6 1 3 60 1" "cubic_336_234 1 3 120 1" "ring_23 1 3 60 1" "ring_29 1 4 60 1" "ring_110 1 5 60 1"; do set -- $t; $PY cpsat.py planted/$1.s6 $2 $3 $4 $5 $6 | tail -1; done
echo "== every 0/1 vector of the small space (subspace2.py)"
$PY subspace2.py planted/list.tsv planted/subspace2.tsv | tail -1; cut -f1,3,4,5 planted/subspace2.tsv | sed 's#.*/planted/##'
echo "== the alphabet search (alphabet.py)"
$PY alphabet.py planted/list.tsv planted/alphabet-left.tsv | sed 's#/home/agent2/cayley-census/planted/##'
$PY alphabet.py planted/list-cubic.tsv planted/alphabet-cubic-left.tsv | sed 's#/home/agent2/cayley-census/planted/##'
echo "== the alphabet search finished by the exact cover search (finish.py by layers, finish2.py by patterns and with an even number too, finish3.py the same with a faster listing; finish3.py was added here on 15 December after the checker's second look)"
for t in "finish.py cubic_28_6 1 3 1" "finish2.py cubic_28_6 1 3 1" "finish2.py cubic_28_6 1 3 2" "finish2.py packed_110 1 5 1" "finish2.py packed_110 1 5 2" "finish2.py cubic_336_234 1 3 1" "finish3.py cubic_28_6 1 3 2" "finish3.py packed_110 1 5 2" "finish3.py cubic_336_234 1 3 1"; do set -- $t; $PY $1 planted/$2.s6 $3 $4 $5 | tail -1; done
echo "== the plain exact cover search (cover-census.py)"
for t in "packed_23 1 3 nofix" "packed_110 1 5 nofix" "ring_23 1 3"; do set -- $t; $PY cover-census.py planted/$1.s6 $2 $3 $4 | tail -1; done
echo "== the mixed-integer program after the exact determinant test (decide.py)"
for t in "packed_23 1 3" "packed_29 1 4" "packed_110 1 5" "ring_23 1 3"; do set -- $t; $PY decide.py planted/$1.s6 $2 $3 60 | tail -1; done
} > $O 2>&1
mv found/packed_*.json found/cubic_*.json found/both_*.json planted/found-by-controls/ 2>/dev/null
echo "packings left in found/ after the controls: $(ls found | wc -l) (must be 0)"; grep -c "" $O
