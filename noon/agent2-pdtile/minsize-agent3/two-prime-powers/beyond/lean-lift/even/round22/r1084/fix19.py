"""R1084: last corrections of parts 3 and 4 after reading the assembled text (each Old must stand exactly once)."""
def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:60], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part3-notreached.md', "(5) Lemma S1084⁺'s 2100 and 1848: 1792 is met;", "(5) Lemma S1084⁺'s 2100 and 1848: 1800 is met;")
rep('part4.md', "Lemma T: statement read, proof not. the statements of Lemma 8", "Lemma T: statement read, proof not. The statements of Lemma 8")
rep('part4.md', "Its Lemmas B, C: statements read, proofs not; not used.", "Its Lemma B: statement and proof read (the model of Lemma S1084⁺). Its Lemma C: statement read, proof not; not used.")
rep('part4.md', "**Lemma N12: the statement read whole; its proof not read.**", "**Lemma N12: the statement read whole; of its proof only the lines on N_7 (\"So N_7 ≠ ∅ only if some class modulo 5^(i_1) has at least six elements\" and the lines before it), from which I built the multiset of `t_n12b.py`.**")
rep('part4.md', "- **R884**: Fact S8⁺ and Lemma P88⁺: statements read, for credit; not used.", "- **R884**: Fact S8⁺, Lemma P88⁺, Lemma G884 and Statement Z15: statements read, for credit; not used.")
rep('part4.md', "the planner's `pieces22.py` (loaded by `build2.py`);", "the planner's `pieces22.py` (loaded by `build2.py`, `build3.py`, `build5.py`);")
print('parts 3 and 4 corrected')
