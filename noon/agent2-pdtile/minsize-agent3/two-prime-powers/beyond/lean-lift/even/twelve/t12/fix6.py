"""wording corrections in part4567.md and part0.md after Remark B' was added and the Z_15 runs were made"""
p = open('part4567.md').read()
a = p.index('- **Mine, as far as I know**'); b = p.index('## 6. What I am least sure of')
new = ('- **Mine, as far as I know** (I searched Q3 and N1 for the words "±5", "sum ±1", "nine equal", "all nine"; the hits\n'
       '  are other uses of these words (the sums ±3, ±5, ±7, ±11 of the four patterns; a sum ±1 beside an empty subclass)\n'
       '  and the sentence of Q3\'s Remark 3.3 named above; I searched nothing else and opened none of the other texts, where\n'
       '  by N1\'s account section 17\'s first text carries the sum of the signs along): Lemma N12; in the row (8,2,2) the\n'
       '  step "at most 2 signings" from the uniqueness in Lemma N; (8.11); Lemma 9; in Lemma 7s the sums ±1 and ±5; Lemma X\n'
       '  for seven and five elements; the assembly of Theorem A (the nineteen numbers); Corollary B and Remark B′.\n\n')
p = p[:a] + new + p[b:]
old = ('- **Not done:** which multisets have 1078 (Corollary B gives necessary conditions only; I expect, without proof or\n'
       '  test, that the class of four modulo 5^(i_1) must be P ∪ P′, as in the example); whether the numbers of the other\n'
       '  rows are attained')
assert old in p
p = p.replace(old, '- **Not done:** which multisets have 1078 (Corollary B and Remark B′ give necessary conditions only; whether they\n'
                   '  are sufficient I did not examine); whether the numbers of the other\n  rows are attained')
old = '7. **The tests of twelve elements:** nothing exhaustive beyond Z_9; uniformly random multisets rarely have the\n   structures that matter; see part 3 for what each run can break.'
assert old in p
p = p.replace(old, '7. **The tests of twelve elements:** exhaustive only on Z_9 and on Z_15 (where III is empty and 7 does not occur);\n   everything with III beyond Z_9, with 7 or 11, or with deeper levels of 5 is tested by random and built multisets\n   only; uniformly random multisets rarely have the structures that matter.')
open('part4567.md', 'w').write(p)
q = open('part0.md').read()
old = '  on Z_45. Every other row is at most 152 ((7,5) and (6,4,2)), so a multiset with 1078 has 3-split (8,2,2) (Corollary B).'
assert old in q
q = q.replace(old, '  on Z_45. Every other row is at most 152 ((7,5) and (6,4,2)), so a multiset with 1078 has 3-split (8,2,2); it also has\n  the structure ((4,2,2,2,2); 0) at 5 with the class of four equal to the union of the two pairs of the 3-split, and\n  its class of eight attains β(8) (Corollary B, Remark B′; necessary conditions, not claimed sufficient).')
old = 'What the tests cannot show: the built family follows\n  my own proof, and nothing is exhaustive for twelve elements beyond Z_9.'
assert old in q
q = q.replace(old, 'What the tests cannot show: the built family follows\n  my own proof, and for twelve elements only Z_9 and Z_15 are exhausted.')
open('part0.md', 'w').write(q); print('ok')
