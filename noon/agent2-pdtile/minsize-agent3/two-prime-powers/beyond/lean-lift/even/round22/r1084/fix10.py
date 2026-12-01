"""R1084: parts 6 and 7 brought up to date with the later tests; placeholders in every part (each Old must stand exactly once)."""
def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:60], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part6.md', "The test of |W(Y)| ≤ 24 is on moduli with 5 or 7 only (on a power of 3, e = 1 and W(Y) is empty by definition).", "The tests of |W(Y)| ≤ 24 are `t_w8.py` (eight elements alone, moduli 3^k·q) and every pair of `t_pairs.py` on a modulus with 5 or 7 (on a power of 3, e = 1 and W(Y) is empty by definition); 24 itself is not met (the table of `t_w8.py` has the largest value).")
rep('part6.md', "S′ is met far below its bound, so Lemma S1084 is tested from far below only.", "of Lemma S1084 the parts are met at 1680 (S_Y, its bound) and 1792 (S_X, of 2380) on built multisets at level 1, |S_ZD| stays far below 136, and the sum 4196 is never approached (in the counts each part is large only where the others are small).")
rep('part7.md', "It lies between 832318 and 836586. The gap is S′ (and the 360 of III° when N′(X) ≠ ∅). I wrote no lemma by weights for S′ (the like of R1064's Lemmas B, C and of R8's Lemma E864 for the structures of 5 and 7): the row is closed without it.", "It lies between {BEST8505} ({B11B} with 11) and 836586. The gap is in S′ + N′(B) (8640 met, 12402 proved) and in the 360 of III° when N′(X) ≠ ∅. I wrote no lemma for the trade of S′ against N′(B) by the structures of 5 and 7 (the like of R1064's Lemma C and of R8's Lemma E864): the row is closed without it.")
s = open('assemble.py').read()
old = "    open('result.md', 'w').write(out)\n"
assert s.count(old) == 1
s = s.replace(old, "    for k, v in rep.items(): out = out.replace(k, v)\n    assert not re.search(r'[{][A-Z_0-9]+[}]', out)\n" + old)
open('assemble.py', 'w').write(s)
print('parts 6, 7 and assemble.py edited')
rep('part5.md', "and I searched only R1064, R8 and T20 for it (by the numbers 210 and 1680 and the words \"sum ±10\").", "and I searched only R1064, R8, R884 and T20 for it (by the number 210 and the words \"sum ±10\").")
print('part 5 edited')
rep('part4.md', "(8.2) to (8.5): the statement of Lemma 8 read as far as these items; (8.6), (8.8), Lemma N and the numbers β(2), …, β(9): as T20 and R1064 quote them; proofs not read.", "the statements of Lemma 8 ((8.2) to (8.9)) and of Lemma N read; the numbers β(2), …, β(9) as T20's proof of Lemma P108 lists them; proofs not read.")
print('part 4 edited')
