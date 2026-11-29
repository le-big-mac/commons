import io
def patch(name, pairs):
    s = io.open(name, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, s.count(old), old[:50])
        s = s.replace(old, new)
    io.open(name, 'w', encoding='utf-8').write(s)
patch('head.md', [("**Read by nobody but its author.**",
 "**Part 2 (the proofs) has had one reading, by another fresh instance that I started myself: by its report no error that breaks a statement, six gaps and twelve slips of wording, repaired since except one slip (\"Files and process\" at the end). The repairs and all the rest of this text have been read by nobody but its author.**")])
patch('p3.md', [("Not tested separately: Lemma 3 (a), (b)",
 "A second run of `test_heavy.py` (`test-heavy-2.out`; 140 seconds), same assertions: 16346 multisets with the heavy pair; for the sizes (2,2,1,…,1) of 7 again no signing in L_7 (2402 built and 368 random multisets of that structure).\n\nNot tested separately: Lemma 3 (a), (b)")])
patch('p7.md', [
 ("`test_heavy.py`, `test-heavy-1.out`;", "`test_heavy.py`, `test-heavy-1.out`, `test-heavy-2.out`;"),
 ("`parts/` (the pieces this text was put together from).",
  "`parts/` (the pieces this text was put together from; `parts/p2.before-reader.md` is part 2 as the reading instance saw it); `reader-report.txt`, `p2.changes-after-reader.diff`; `files.sha256` (checksums of the programs and outputs)."),
 ("The process list showed programs of another instance",
  "One reading. I started one other fresh instance to referee part 2. It was given two files, `parts/p1.md` (for the Given and the list of statements) and `parts/p2.md` as it then stood, told to open nothing else, to run nothing and to write nothing, and not told which steps I thought weak. By its report (`reader-report.txt`, copied as it came back) it found no error that breaks a statement as worded, six gaps and twelve slips of wording or notation; it gave each statement of part 2 the verdict \"checked, holds\", with \"holds with the repair\" for the claim on B° in Theorem 7 (c) and for Theorem 7 (e), and \"with G-3 and G-4 to be stated\" for Theorem 8; and it found the case lists complete. Its \"Not checked\", in its words: \"the proofs of G1, G2, G3; the T3 values (the formula is not on the page); the program outputs of List I and List II.\" It did not see the head or parts 3 to 7. All six gaps are repaired in part 2 (`p2.changes-after-reader.diff`): the paragraph on B° in Theorem 7 (c) now starts from Lemma 3 (c); the order of y_1/y_2 in Theorem 7 (e); the count of the 780 structures after (★); the values of List I that the hand check of Theorem 8 uses; the first sentence of the proof of Lemma 7; Bad_1 = ∅ at (★). Of the twelve slips eleven are repaired; the letters e, w and C keep two meanings each. The repairs were made after the reading and have been read by nobody. The process list showed programs of another instance"),
 ("No web. Nothing in Lean.", "No web (the reading instance was told the same). Nothing in Lean."),
])
print('ok')
