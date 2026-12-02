"""R1464, after the reports: assemble.py puts the new parts in and stops making message.md (the message as returned stays)."""
p = 'assemble.py'; s = open(p).read()
R = [
 ("parts = ['part0.md', 'part1.md', 'part2.md', 'part2b.md', 'p3_a.md', 'p3_b.md', 'part4.md', 'part6.md', 'part7.md']",
  "parts = ['part0.md', 'part1.md', 'part2.md', 'part2b.md', 'add_proofs.md', 'p3_a.md', 'p3_b.md', 'p3_c.md', 'part4.md', 'part6.md', 'part7.md', 'part8.md']"),
 ("subs = {'@@ERRBYTES@@': str(errbytes),", "t5 = int(open('total5.txt').read())\nsubs = {'@@TOTAL5@@': str(t5), '@@TOTAL123@@': str(t12 + t3), '@@ERRBYTES@@': str(errbytes),"),
 ("# the shorter text of the final message: parts 2 and 3 shortened\n", "# after the reports: checks of the sentences added, against the outputs\naf = open('test_row24-after.out').read()\nfor need in ('bad signings 3120748;', '+ 30928 (N\\'(B))', '|N\\'(A\\')| = 2178', 'all of S\\': 8352,', 'W+(A) = 8864, |N\\'(A)| = 512'):\n    if need not in af: warn.append('not in test_row24-after.out: ' + need)\nn3 = open('named3.out').read()\nif '|PP| = 11600, case C1' not in n3 or '|PP| = 11856, case C2b (10,2,2) v_Y > j_10, X_10 = (6,2,2), v_Y < j_6' not in n3: warn.append('named3.out differs from the text')\nfor w in warn: print('WARNING:', w)\nprint('the checked sentences agree with the outputs' if not warn else '%d warnings' % len(warn))\nimport sys\nsys.exit(0)\n"),
]
R.append(("glob.glob('t_pairs24-*.out') for x in", "[g for g in glob.glob('t_pairs24-*.out') if 'fifth form' not in open(g).read()] for x in"))
bad = [(s.count(a), a[:60]) for a, b in R if s.count(a) != 1]
assert not bad, bad
for a, b in R: s = s.replace(a, b)
open(p, 'w').write(s); print('assemble.py patched')
