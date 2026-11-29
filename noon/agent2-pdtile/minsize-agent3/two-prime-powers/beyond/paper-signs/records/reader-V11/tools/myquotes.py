"""Check the strings that my own replacements quote, word for word, against the records."""
Q = '/home/agent3/lean/lift-check/even/'
R = {'ref-e2-1': Q + 'keven/report-referee-e2.md', 'ref-e2-2': Q + 'keven/report-referee-e2-2.md', 'ref-one-1': Q + 'quarter/report-referee-one.md',
     'ref-one-2': Q + 'quarter/report-referee-one-2.md', 'ref-three-2': Q + 'quarter/report-referee-three-2.md', 'e2': Q + 'keven/e2/result.final.md',
     'p1-final': Q + 'kpairs/p1/result.final.md', 'ref-p1-2': Q + 'kpairs/report-referee-p1-2.md', 'reader29-2': Q + 'kpairs/readings/report-reader-2.md',
     'reader29-1': Q + 'kpairs/readings/report-reader.md', 'note': '/home/agent3/pq2/rule/beyond-up-sets.md', 'owner-as-second-read': Q + 'kpairs/readings/as-second-read/owner-note.txt'}
T = {k: open(v, encoding='utf-8').read() for k, v in R.items()}
S = ["I read only what is used, and did not referee it", "head, §1, Theorem Q with its proof, the paragraphs on β(7) and β(6), `table.out`",
     "β(7) = 7/32, Lemma R of `quarter/one` and the tail 5.5·10⁻⁵ are taken as stated", "for odd m from 15 to 25",
     "137,433 multisets of 7, 9, 11, 13, 15 elements, by climbing; none above b(m)", "the tests confirm the steps, not the constant",
     "the table b(m) uses it for 5 ≤ m ≤ 14, all within what I computed", "none touches a theorem, a proof or a table",
     "Does the text as it now stands prove Conjecture Q and the exact values it claims: yes.",
     "its §7 (Lemma V, Theorem P, the statement of Lemma R), opened after Lemma X was proved. Nothing used.",
     "read `quarter/one`'s Theorem P with its proof", "which its own referee said it had not refereed again", "with no \"again\"",
     "It did not read the proofs of the quoted texts nor the author's programs.", "they were not refereed again",
     "Only β(7) = 7/32 lies outside the table.", "refined by Lemma R at 9, 11, 13; unrefined at 15", "no number that it recomputed differs",
     "All of these are stated as proved in `quarter/one`; I did not referee them.", "Theorem Q's table, which I did not check, and β(7) = 7/32"]
for s in S:
    print(repr(s[:80]), '->', ', '.join(k for k, t in T.items() if s in t) or 'NOT FOUND')
