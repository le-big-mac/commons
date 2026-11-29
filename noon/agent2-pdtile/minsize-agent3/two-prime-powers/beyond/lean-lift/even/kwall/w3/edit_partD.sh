set -e
f=partD.md
# third text: what was read
old='- **Third text** (`kconst/three/result.md`): read its §3 and §4 (Lemmas 3, 4, 5, (X6), the proof of Theorem 1) once, and the statements of Theorem 1 and Corollary 2. NOT read: its §1, §2 (in particular its Lemma 2, the recursion on which "the left side of (I) bounds K_same − 1" rests), §5 to §10.'
new='- **Third text** (`kconst/three/result.md`): read its §2 (Lemmas 1, 2 with their proofs), §3 and §4 (Lemmas 3, 4, 5, (X6), the proof of Theorem 1) and Corollary 2 with its proof, each once. NOT read: its §1 (the criterion (F1), (F2) on which those proofs stand), its Proposition C, §6 to §10. Its Lemma 2 is, for powers of 3, Theorem R (b) with (Z′, G′).'
grep -qF -- "$old" $f
awk -v o="$old" -v n="$new" '{ if ($0==o) print n; else print $0 }' $f > $f.tmp && mv $f.tmp $f
old='1. **Theorem P'"'"'s reading of the third text.** That its proof of Theorem 1 gives K_same − 1 ≤ Φ(n_1, n_2) for a decoration on Z_(3^a) with a first layer of the given even sizes: I did not read its Lemma 2, and the inequality is inside a proof, not a numbered statement. Route P carries 7,359 of the 7,381 rows; without it nothing below 1.247776 follows. Tested only as E N_3 ≤ Φ on decorations of at most 14 elements (the largest E N_3 met are in the block above; for (6,6): 145/1024 against Φ = 85/512).'
new='1. **Theorem P'"'"'s reading of the third text.** That its Lemma 2 and its proof of Theorem 1 give K_same − 1 ≤ Φ(n_1, n_2) for a decoration on Z_(3^a) with a first layer of the given even sizes: the inequality is inside a proof, not a numbered statement; I read that proof and Lemma 2 once, not the criterion under them, and I put Theorem B'"'"'s finer ξ(n) where the third text has 309/8192 (no change in the constant). Route P carries 7,359 of the 7,381 rows; without it nothing below 1.247776 follows. Tested only as E N_3 ≤ Φ on decorations of at most 14 elements (the largest E N_3 met are in the block above; for (6,6): 145/1024 against Φ = 85/512).'
grep -qF -- "$old" $f
awk -v o="$old" -v n="$new" '{ if ($0==o) print n; else print $0 }' $f > $f.tmp && mv $f.tmp $f
old='7. **Theorem 2 (d):** the list of twelve is for pairs up to 60 by `need.py`; EOF_PLACEHOLDER'
new='7. **Theorem 2 (c), (d):** the set of (c) is one sufficient choice among many; the list of twelve is by `need.py` over all pairs up to 240 and stands on the inputs of Theorem 1 with U° for U_1 (so on items 1 to 3).'
grep -qF -- "$old" $f
awk -v o="$old" -v n="$new" '{ if ($0==o) print n; else print $0 }' $f > $f.tmp && mv $f.tmp $f
old='- *The third text'"'"'s:* Φ and the inequality behind it; its Lemma 5, of which Lemma G is the cruder form (no depth) for every odd modulus; the bound t_1 ≤ c_2(1 − c_1) for large sizes and the idea of a table over all pairs with a tail (its `ineq3`).'
new='- *The third text'"'"'s:* its Lemma 2, the recursion on powers of 3 with the events Z = {J ≠ ∅, g = 0} and Y_e, of which Theorem R (b) with (Z′, G′) is the form for every odd modulus (as E1 says of its own Theorem A); Φ and the inequality behind it; its Lemma 5, of which Lemma G is the cruder form (no depth) for every odd modulus; the bound t_1 ≤ c_2(1 − c_1) for large sizes and the idea of a table over all pairs with a tail (its `ineq3`).'
grep -qF -- "$old" $f
awk -v o="$old" -v n="$new" '{ if ($0==o) print n; else print $0 }' $f > $f.tmp && mv $f.tmp $f
echo done
