import json
N = json.load(open('revnums.json'))


def rep(fn, old, new, count=1):
    s = open(fn).read()
    assert s.count(old) == count, (fn, old[:60], s.count(old))
    open(fn, 'w').write(s.replace(old, new))


f = 'part2-statements.md'
for k, v in N.items():
    rep(f, '@@' + k + '@@', v)
assert '@@' not in open(f).read()
rep('part0-head.md', '(Lemmas A3, A4, Proposition A7 (0), (a))', '(Lemma A3, Proposition A7 (0), (a))')
f = 'part5-8.md'
rep(f, '(NP° is 1.40 to 1.67 times NP\\*)', '(NP° is 1.395 to 1.671 times NP\\* for 26 ≤ m ≤ 200)')
rep(f, '- **What I searched**',
    "- **The referees' own findings** (each is marked where it stands). Referee saa: that Lemmas A1 to A4 and Proposition A7 (a) take no weight of the limit texts (the \"two footings\"); the one-line count of cells at a prime power; the two examples of a signing with two least divisors and the remark on seventy elements; the example for odd m in Lemma A2; the lead on the cells with an odd number of elements. Referee sab: that the inequality of Lemma A5 that is used, and a merging, stand in `kconst/two`; that the tail's number stands in neither of its two texts; the tail from 38; the hand argument of Remark A10 (2); the lead on the size of the tail; Lemma A6 with one place in the place of the count of Lemma C. Referee sac: the two readings of X_5; the count of the search's multiset divisor by divisor; the row without the transfer and where the four rows hold. The coordinator's message asked for the two footings and the second row to be written into the statements. Mine in the revision: the proofs written out (Proposition A7 (0) for every d, the two lines for the tail from 38, the two lines on seventy elements, the argument of Remark A10 (2) in full), the program `sanum2.py` that forms all four rows, and the count `sacount26.py`.\n- **What I searched**")
rep(f, '## 7. What I am least sure of, in the order in which a referee should attack\n',
    "## 7. What I am least sure of, in the order in which a referee should attack\n\n*After the reports.* Each item below but the second was followed by a referee who found no gap: 1, 4 and 5 by referee sab, 3 by referee saa, 7 by referee sac with a program of its own; item 2 was followed in its structure by referee sab and stands, in its words, \"as given, not as tested\". What a new look should attack first is what the revision added, which nobody has read: Theorem B (b) and (c) (one program, mine, for the row NP°; referee sac's program has the same 242720 at 26 by its report); the two lines that move the tail to 38 and with them NP\\*(36); Proposition A7 (0); Remark A10 (1) and (2); the count of test 7 (its use of a tensor product of the vectors modulo the prime powers, and of an elimination to independent coordinates).\n")
rep(f, 'one program, no second one written from the statement;',
    "one program of mine for the text as returned; since the reports there is a second one, referee sac's, written from the statement, which by its report gave the same numbers at every even m from 10 to 200;")
rep(f, '- *Housekeeping:*',
    "- *After the reports, not done:* a second program for the rows of Theorem B (b), (c) beyond what referee sac's report says of its own; the referee's 8192 of Remark A9 (3) (vi) and its sums of Remark A10 (4) formed again; the comment in `salib.py` that names a \"Lemma S2\" (it means Lemma A3; the file is left as the referees read it).\n- *Housekeeping of the revision:* `sanum2.py` (the numbers; `sanum2-24-40.out` is a first short run, `sanum2-10-200.out` the run of record), `mkrev.py` (`np-star.tsv`, `table.md`, `mkrev.out`), `sacount26.py`, `fixrev.py` and `fixrev2.py` (the edits to the parts of this text), `saquotes.py` (the quotations against their files), `asm2.py`; the files as returned are `result.as-returned.md`, `np-star.as-returned.tsv`, `table.as-returned.md`, and the parts before the revision are in `first/`. No two of my programs ran at once in the revision. I read the three reports whole, and of the referees' folders only `referee-saa/twoleast.py` and `twoleast.out` and a listing of that folder.\n- *Housekeeping:*")
print('ok')
