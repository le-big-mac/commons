"""Role O23.  One-off edit of parts 2 and 3 of the text: the outputs of the test runs are given as a table of the
runs, one run in full and the largest values over all runs (the full outputs are in the files), and two blocks of
tab23.out are replaced by a reference to the file; so that the text stays of a readable length."""
s = open('p2.md').read(); old = '(`tab23.out`, the lines of the cases:)\n\n@@CASES@@'
assert s.count(old) == 1; s = s.replace(old, '(The lines of the cases, with these sums, are in `tab23.out`; `check_numbers.py` asserts them.)'); open('p2.md', 'w').write(s)
s = open('p3.md').read()
old = 'the table of the rows and the lines of the cases, which are in part 2). Three of its lines (the others are in the file):\n\n@@HEAD:tab23.out@@\n\n'
assert s.count(old) == 1; s = s.replace(old, 'the table of the rows, which is in part 2, and the lines of the cases). ')
a = s.index('The first run was made with the first version of the program'); b = s.index('@@RUNS@@') + len('@@RUNS@@')
mid = s[a:b]; i = mid.index('The second version (`test_o23.second-version.py`)'); j = mid.index(' Its runs: `test-o23c-22.out`')
later = mid[i:j].replace(' (a trial of 170 seconds: `test-o23b-trial.out`; the run `test-o23b-21.out`)', '')
new = ('**The three versions of the program.** The first version (`test_o23.first-version.py`) is without the family `d22c` and without the assertions of Lemma N22c, which was written after its runs. ' + later +
       '\n\n**The runs** (each line an output file of this folder; every version asserts all that the versions before it assert; the run `test-o23c-22.out` was made with ALLB = 0.07 and mostly the families of the cases (O2) and (O3), the run `test-o23c-23.out` with the other families):\n\n@@RUNTABLE@@\n\n'
       'The numbers of multisets by kind and the largest values met, over all runs (the full outputs are in the files; each ends with a line "ASSERTED in every multiset", which says in words what the table at the end of this part says clause by clause):\n\n@@COUNTS@@\n\n@@MERGED@@')
s = s[:a] + new + s[b:]
old = 'pairs drawn at random for seven minutes:\n\n@@FILE:cand23-a.out@@'
assert s.count(old) == 1; s = s.replace(old, 'pairs drawn at random for seven minutes (the last lines of the output; every candidate counted has the same count):\n\n@@TAIL:cand23-a.out:4@@')
open('p3.md', 'w').write(s)
# a symbol used without a definition in the proof of Lemma N22c (7)
s = open('p2.md').read(); old = 'with at most ⌊2/2⌋ = 1 and ⌊8/2⌋ = 4 patterns (Lemma N, N12)'
assert s.count(old) == 1; s = s.replace(old, 'with at most ω″(8) := ⌊2/2⌋ = 1 and ω″(10) := ⌊8/2⌋ = 4 patterns (Lemma N, N12)'); open('p2.md', 'w').write(s)
